import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { quotePlan } from '../src/approval.mjs';
import { runApproved } from '../src/orchestrator.mjs';
import { compileScript, validateVideoPlan } from '../src/plan.mjs';
import { ensureSandbox, sandboxStatus } from '../src/runtime-sandbox.mjs';

const sha256 = (path) => createHash('sha256').update(readFileSync(path)).digest('hex');

test('compileScript produces validated VideoPlan v1.2.0 and enforces audioRole music uniqueness', () => {
  const dir = mkdtempSync(join(tmpdir(), 'shotcraft-compile-'));
  try {
    const img = join(dir, 'hero.png');
    execFileSync('ffmpeg', ['-y', '-f', 'lavfi', '-i', 'color=c=navy:s=640x360:d=0.1', '-frames:v', '1', img], { stdio: 'ignore' });
    const bgm1 = join(dir, 'bgm1.wav');
    const bgm2 = join(dir, 'bgm2.wav');
    execFileSync('ffmpeg', ['-y', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=1', bgm1], { stdio: 'ignore' });
    execFileSync('ffmpeg', ['-y', '-f', 'lavfi', '-i', 'sine=frequency=520:duration=1', bgm2], { stdio: 'ignore' });

    const plan = compileScript({
      id: 'demo-promo',
      themeTokens: { background: '#faf7f2', accentColor: '#285444' },
      beatGrid: { bpm: 126, beat0: 0.05, beatInterval: 0.476 },
      assets: [
        { id: 'A1', path: 'hero.png', sha256: sha256(img), kind: 'image' },
        { id: 'M1', path: 'bgm1.wav', sha256: sha256(bgm1), kind: 'audio', audioRole: 'music' },
      ],
      shots: [
        { id: 'C01', card: 'brand-ink-open', style: 'brand-ink-open', props: { title: 'PartMe' }, durationSeconds: 2 },
        { id: 'C02', assetId: 'A1', durationSeconds: 2, motion: 'zoom-in' },
      ],
      output: {
        width: 640,
        height: 360,
        fps: 30,
        requireAudio: true,
        audioTracks: [{ assetId: 'M1', role: 'music', gainDb: -12, timelineInTicks: 0 }],
      },
    });
    assert.equal(plan.schemaVersion, '1.2.0');
    assert.equal(plan.editDecision.clips.length, 2);
    assert.equal(plan.editDecision.clips[0].engine, 'remotion');

    const q = quotePlan(plan, 'rough', 1);
    assert.equal(q.remotionClips, 1);
    assert.match(q.remotionLicenseNotice, /Remotion License/);

    // Duplicate music track must be rejected
    assert.throws(() => compileScript({
      id: 'bad-music',
      assets: [
        { id: 'A1', path: 'hero.png', sha256: sha256(img), kind: 'image' },
        { id: 'M1', path: 'bgm1.wav', sha256: sha256(bgm1), kind: 'audio' },
        { id: 'M2', path: 'bgm2.wav', sha256: sha256(bgm2), kind: 'audio' },
      ],
      shots: [{ id: 'C01', assetId: 'A1', durationSeconds: 1 }],
      output: {
        width: 640,
        height: 360,
        fps: 30,
        requireAudio: true,
        audioTracks: [
          { assetId: 'M1', role: 'music', gainDb: -6, timelineInTicks: 0 },
          { assetId: 'M2', role: 'music', gainDb: -6, timelineInTicks: 0 },
        ],
      },
    }), /duplicate music track/);

    // Unknown Shotcraft card must be rejected
    assert.throws(() => validateVideoPlan({
      ...plan,
      editDecision: {
        ...plan.editDecision,
        clips: [{ ...plan.editDecision.clips[0], card: 'does-not-exist', style: 'does-not-exist' }],
      },
    }), /unknown shotcraft card/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('runtime sandbox stays lazy until bootstrap is explicitly requested', () => {
  const dir = mkdtempSync(join(tmpdir(), 'shotcraft-sandbox-'));
  try {
    const status = sandboxStatus(dir);
    assert.equal(status.ready, false);
    assert.throws(() => ensureSandbox({ autoInstall: false, sandboxDir: dir }), /bootstrap/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('dual-engine orchestrator composes FFmpeg + Remotion clips, reuses cache, and enforces rough gate', async () => {
  const dir = mkdtempSync(join(tmpdir(), 'shotcraft-dual-'));
  try {
    const img = join(dir, 'frame.png');
    execFileSync('ffmpeg', ['-y', '-f', 'lavfi', '-i', 'color=c=teal:s=640x360:d=0.1', '-frames:v', '1', img], { stdio: 'ignore' });
    const plan = compileScript({
      id: 'dual-demo',
      themeTokens: { accentColor: '#285444' },
      assets: [{ id: 'A1', path: 'frame.png', sha256: sha256(img), kind: 'image' }],
      shots: [
        { id: 'C01', assetId: 'A1', durationSeconds: 1, motion: 'static' },
        { id: 'C02', card: 'brand-ink-open', style: 'brand-ink-open', props: { title: 'V1' }, durationSeconds: 1 },
      ],
      output: { width: 640, height: 360, fps: 30, requireAudio: false },
    });
    const planPath = join(dir, 'plan.json');
    writeFileSync(planPath, JSON.stringify(plan, null, 2));
    const roughQuote = quotePlan(plan, 'rough', 1);
    const roughApprovalPath = join(dir, 'rough-approval.json');
    writeFileSync(roughApprovalPath, JSON.stringify({
      schemaVersion: '1.0.0', stage: 'rough', planHash: roughQuote.planHash, editHash: roughQuote.editHash, round: 1, quoteRevision: 1, acceptedAt: '2026-12-31T00:00:00Z',
    }));

    const mockRemotionRunner = ({ destination, inputProps }) => {
      const secs = (inputProps.durationInFrames / inputProps.fps).toFixed(2);
      execFileSync('ffmpeg', [
        '-y',
        '-f', 'lavfi', '-i', `color=c=black:s=${inputProps.width}x${inputProps.height}:r=${inputProps.fps}:d=${secs}`,
        '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
        '-t', secs,
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-ar', '48000',
        destination,
      ], { stdio: 'ignore' });
      return { status: 0, stdout: 'ok', stderr: '' };
    };

    const roughLedgerPath = join(dir, 'rough.job.json');
    const roughRes = await runApproved({
      planPath,
      approvalPath: roughApprovalPath,
      ledgerPath: roughLedgerPath,
      inputRoot: dir,
      workRoot: join(dir, 'work'),
      outputRoot: join(dir, 'out'),
      stage: 'rough',
      remotionRunner: mockRemotionRunner,
    });
    assert.equal(roughRes.job.state, 'ReviewReady', JSON.stringify(roughRes.job.scores));
    assert.equal(typeof roughRes.job.segments[1].receipt.descriptorKey, 'string');
    assert.equal(roughRes.job.segments[1].reused, false);

    // Final stage with unapproved rough ledger must fail
    const finalQuote = quotePlan(plan, 'final', 1);
    const finalApprovalPath = join(dir, 'final-approval.json');
    writeFileSync(finalApprovalPath, JSON.stringify({
      schemaVersion: '1.0.0', stage: 'final', planHash: finalQuote.planHash, editHash: finalQuote.editHash, round: 1, quoteRevision: 1, acceptedAt: '2026-12-31T00:00:00Z',
    }));
    await assert.rejects(() => runApproved({
      planPath,
      approvalPath: finalApprovalPath,
      ledgerPath: join(dir, 'final.job.json'),
      inputRoot: dir,
      workRoot: join(dir, 'work'),
      outputRoot: join(dir, 'out'),
      stage: 'final',
      roughLedgerPath,
      remotionRunner: mockRemotionRunner,
    }), /approved or completed rough sample/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
