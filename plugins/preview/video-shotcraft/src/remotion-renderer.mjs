import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { segmentKey } from './ffmpeg-compiler.mjs';
import { collectMedia, verifyReceipt } from './media-collector.mjs';
import { ensureSandbox, findLocalBrowser } from './runtime-sandbox.mjs';
import { resolveShotcraftStyle } from './cards-registry.mjs';

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));

function defaultRemotionRunner({ entryPoint, compId, destination, propsPath, publicDir, timeoutMs, browserExecutable, sandboxDir }) {
  const remotionBin = join(sandboxDir, 'node_modules', '.bin', process.platform === 'win32' ? 'remotion.cmd' : 'remotion');
  const configPath = join(ROOT, 'cards', 'remotion.config.ts');
  const args = [
    'render',
    entryPoint,
    compId,
    destination,
    `--config=${configPath}`,
    `--props=${propsPath}`,
    `--public-dir=${publicDir}`,
    '--codec=h264',
    '--pixel-format=yuv420p',
    '--audio-codec=aac',
    ...(browserExecutable ? [`--browser-executable=${browserExecutable}`] : []),
  ];
  return spawnSync(remotionBin, args, {
    cwd: ROOT,
    encoding: 'utf8',
    timeout: timeoutMs,
    env: {
      ...process.env,
      NODE_PATH: join(sandboxDir, 'node_modules'),
      SHOTCRAFT_RUNTIME_MODULES: join(sandboxDir, 'node_modules'),
    },
  });
}

export async function renderShotcraftSegment({
  clip,
  themeTokens,
  assets = {},
  profile,
  destination,
  descriptorKey,
  fps = 30,
  timeoutMs = 180000,
  runner,
  sandboxDir,
}) {
  const resolved = resolveShotcraftStyle(clip.card, clip.style);
  mkdirSync(dirname(destination), { recursive: true });
  const receiptPath = `${destination}.receipt.json`;
  if (existsSync(destination) && existsSync(receiptPath)) {
    try {
      const stored = JSON.parse(readFileSync(receiptPath, 'utf8'));
      const expectedBinding = segmentKey({ descriptorKey, sha256: stored.sha256, bytes: stored.bytes });
      if (stored.path === destination && stored.descriptorKey === descriptorKey && stored.bindingKey === expectedBinding && (await verifyReceipt(stored)).ok && stored.decodeOk && stored.hashVerified) {
        const decoded = await collectMedia(destination);
        if (decoded.sha256 === stored.sha256 && decoded.bytes === stored.bytes && decoded.decodeOk) {
          return { path: destination, attempts: 0, reused: true, receipt: stored };
        }
      }
    } catch {
      // Invalid caches are regenerated once by the explicit run, never retried automatically.
    }
  }

  const temp = `${destination}.${process.pid}.tmp.mp4`;
  const propsPath = `${destination}.${process.pid}.props.json`;
  const refAssetId = clip.assetId ?? clip.props?.assetId;
  const asset = refAssetId ? assets[refAssetId] : null;

  const durationInFrames = Math.max(1, Number(clip.sourceOutTicks) - Number(clip.sourceInTicks));
  const inputProps = {
    styleKey: resolved.styleKey,
    ...(clip.props ?? {}),
    ...(themeTokens ? { themeTokens } : {}),
    ...(asset ? { mediaPath: asset.path, mediaKind: asset.kind } : {}),
    fps: profile?.fps ?? fps,
    width: profile?.width ?? 1920,
    height: profile?.height ?? 1080,
    durationInFrames,
  };
  writeFileSync(propsPath, `${JSON.stringify(inputProps, null, 2)}\n`);

  let result;
  if (runner) {
    result = runner({
      entryPoint: join(ROOT, 'cards', 'index.ts'),
      compId: 'ShotcraftClip',
      destination: temp,
      propsPath,
      inputProps,
      timeoutMs,
    });
  } else {
    const sandbox = ensureSandbox({ autoInstall: false, sandboxDir });
    const browserExecutable = sandbox.browserExecutable ?? findLocalBrowser();
    result = defaultRemotionRunner({
      entryPoint: join(ROOT, 'cards', 'index.ts'),
      compId: 'ShotcraftClip',
      destination: temp,
      propsPath,
      publicDir: join(ROOT, 'cards', 'public'),
      timeoutMs,
      browserExecutable,
      sandboxDir: sandbox.sandboxDir,
    });
  }

  if (result.status !== 0) {
    throw new Error(`remotion render failed for ${clip.id} (${resolved.styleKey}): ${result.stderr || result.stdout || 'exit ' + result.status}`);
  }
  const normalized = `${destination}.${process.pid}.norm.mp4`;
  const targetFps = String(profile?.fps ?? fps);
  const normRes = spawnSync('ffmpeg', [
    '-y', '-i', temp,
    '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
    '-map', '0:v:0', '-map', '0:a:0?',
    '-r', targetFps,
    '-vf', `fps=${targetFps},scale=in_range=full:out_range=limited,format=yuv420p`,
    '-color_range', 'tv',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast',
    '-c:a', 'aac', '-ar', '48000', '-shortest',
    normalized,
  ], { encoding: 'utf8', timeout: timeoutMs });
  if (normRes.status !== 0) {
    throw new Error(`ffmpeg normalization failed for ${clip.id}: ${normRes.stderr}`);
  }
  const tempReceipt = await collectMedia(normalized, { provenanceOk: true, timelineOk: true });
  if (!tempReceipt.decodeOk || !tempReceipt.hashVerified) throw new Error('remotion segment verification failed');
  renameSync(normalized, destination);
  const collected = await collectMedia(destination, { provenanceOk: tempReceipt.provenanceOk, timelineOk: tempReceipt.timelineOk });
  const receipt = {
    ...collected,
    descriptorKey,
    bindingKey: segmentKey({ descriptorKey, sha256: collected.sha256, bytes: collected.bytes }),
  };
  const receiptTemp = `${receiptPath}.tmp-${process.pid}`;
  writeFileSync(receiptTemp, `${JSON.stringify(receipt, null, 2)}\n`, { mode: 0o600 });
  renameSync(receiptTemp, receiptPath);
  return { path: destination, attempts: 1, reused: false, receipt };
}
