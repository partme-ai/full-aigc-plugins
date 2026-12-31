#!/usr/bin/env node
import { createRequire } from 'node:module';
import path from 'node:path';
import fs from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { findLocalBrowser } from '../src/runtime-sandbox.mjs';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const require = createRequire(import.meta.url);
const runtimeMods = path.join(process.env.HOME, '.partme/shotcraft-runtime/node_modules');
const { bundle } = require(path.join(runtimeMods, '@remotion/bundler'));
const { renderStill, selectComposition, openBrowser } = require(path.join(runtimeMods, '@remotion/renderer'));

const smap = JSON.parse(fs.readFileSync(path.join(ROOT, 'cards/style-map.json'), 'utf8'));
const styleKeys = Object.keys(smap);
const force = process.argv.includes('--force');
const outDir = path.join(ROOT, 'assets/card-previews');
fs.mkdirSync(outDir, { recursive: true });
const tmpDir = '/tmp/shotcraft-preview-frames';
fs.mkdirSync(tmpDir, { recursive: true });

const targets = force ? styleKeys : styleKeys.filter((k) => !fs.existsSync(path.join(outDir, `${k}.jpg`)));
console.log(`Total styles: ${styleKeys.length}, rendering: ${targets.length}`);
if (targets.length === 0) process.exit(0);

const serveUrl = await bundle({
  entryPoint: path.join(ROOT, 'cards/index.ts'),
  publicDir: path.join(ROOT, 'cards/public'),
  webpackOverride: (cfg) => ({
    ...cfg,
    resolve: { ...cfg.resolve, modules: [...(cfg.resolve?.modules ?? ['node_modules']), runtimeMods] },
  }),
});

const browserExecutable = findLocalBrowser();
const browser = await openBrowser('chrome', { browserExecutable });

const ratios = [0.14, 0.38, 0.65, 0.88];
const failures = [];
for (let idx = 0; idx < targets.length; idx++) {
  const styleKey = targets[idx];
  try {
    const comp = await selectComposition({
      serveUrl,
      id: 'ShotcraftClip',
      inputProps: { styleKey, fps: 30, width: 1920, height: 1080 },
      puppeteerInstance: browser,
    });
    const dur = comp.durationInFrames;
    const frames = ratios.map((r) => Math.max(0, Math.min(dur - 1, Math.round((dur - 1) * r))));
    const pngs = [];
    for (let i = 0; i < frames.length; i++) {
      const out = path.join(tmpDir, `${styleKey}-${i}.png`);
      await renderStill({
        composition: comp,
        serveUrl,
        output: out,
        frame: frames[i],
        scale: 0.25,
        inputProps: { styleKey, fps: 30, width: 1920, height: 1080 },
        puppeteerInstance: browser,
      });
      pngs.push(out);
    }
    const dest = path.join(outDir, `${styleKey}.jpg`);
    const ff = spawnSync('ffmpeg', [
      '-y',
      '-i', pngs[0], '-i', pngs[1], '-i', pngs[2], '-i', pngs[3],
      '-filter_complex',
      '[0:v]scale=320:180,pad=326:184:3:2:#26272b[a];[1:v]scale=320:180,pad=326:184:3:2:#26272b[b];[2:v]scale=320:180,pad=326:184:3:2:#26272b[c];[3:v]scale=320:180,pad=326:184:3:2:#26272b[d];[a][b][c][d]hstack=inputs=4',
      '-frames:v', '1', '-q:v', '4', dest,
    ], { encoding: 'utf8' });
    if (ff.status !== 0) throw new Error(ff.stderr);
    for (const p of pngs) fs.rmSync(p, { force: true });
    if ((idx + 1) % 15 === 0 || idx === targets.length - 1) {
      console.log(`Progress: ${idx + 1}/${targets.length} (${styleKey})`);
    }
  } catch (err) {
    failures.push({ styleKey, error: err.message });
    console.error(`FAILED ${styleKey}: ${err.message}`);
  }
}
await browser.close({ silent: true });
console.log('Done. Failures:', failures.length, failures);
if (failures.length > 0) process.exitCode = 1;
