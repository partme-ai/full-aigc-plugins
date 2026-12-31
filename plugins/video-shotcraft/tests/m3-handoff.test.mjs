import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { buildJianyingJobV2, writeJianyingJobV2 } from '../src/jianying-handoff.mjs';
import { compileScript } from '../src/plan.mjs';
import { buildFreesoundSearchUrl, wordsToSpeechMoments } from '../src/sfx-adapter.mjs';
import { buildWorkbenchConfig, writeWorkbenchManifest } from '../src/workbench-manifest.mjs';

test('workbench-manifest generates synchronized shots and audio tracks from VideoPlan', () => {
  const dir = mkdtempSync(join(tmpdir(), 'shotcraft-wb-'));
  try {
    const plan = compileScript({
      id: 'wb-test',
      themeTokens: { background: '#111111', accentColor: '#ffaa00' },
      assets: [{ id: 'A1', path: 'hero.png', sha256: 'a'.repeat(64), kind: 'image' }],
      shots: [
        { id: 'C01', card: 'brand-ink-open', style: 'brand-ink-open', props: { title: 'Demo' }, durationSeconds: 2 },
        { id: 'C02', assetId: 'A1', durationSeconds: 3 },
      ],
      output: { width: 1920, height: 1080, fps: 30, requireAudio: false },
    });
    const res = writeWorkbenchManifest(dir, plan);
    assert.equal(res.config.total, 150);
    assert.equal(res.config.shots.length, 2);
    assert.equal(res.config.shots[0].cardId, 'brand-ink-open');
    assert.match(readFileSync(res.path, 'utf8'), /export const WORKBENCH/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('jianying-handoff emits valid jianying-job/v2 JSON without python dependencies', () => {
  const dir = mkdtempSync(join(tmpdir(), 'shotcraft-jy-'));
  try {
    const plan = compileScript({
      id: 'jy-test',
      assets: [
        { id: 'A1', path: 'clip.mp4', sha256: 'b'.repeat(64), kind: 'video' },
        { id: 'M1', path: 'bgm.mp3', sha256: 'c'.repeat(64), kind: 'audio', audioRole: 'music' },
      ],
      shots: [{ id: 'C01', card: 'brand-ink-open', durationSeconds: 2 }],
      output: {
        width: 1920,
        height: 1080,
        fps: 30,
        requireAudio: true,
        audioTracks: [{ assetId: 'M1', role: 'music', gainDb: -10, timelineInTicks: 0 }],
      },
    });
    const ledger = {
      artifact: { path: join(dir, 'plate.mp4'), sha256: 'd'.repeat(64), bytes: 1024, durationSeconds: 2 },
      segments: [{ id: 'C01', receipt: { path: join(dir, 'seg1.mp4') } }],
    };
    const outPath = join(dir, 'jianying-job.json');
    const job = writeJianyingJobV2({ plan, ledger, inputRoot: dir, outPath });
    assert.equal(job.schemaVersion, 'jianying-job/v2');
    assert.equal(job.tracks.video.length, 1);
    assert.equal(job.tracks.audio[0].role, 'music');
    assert.equal(JSON.parse(readFileSync(outPath, 'utf8')).id, 'jy-test-jianying');
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('sfx-adapter maps volcengine ASR words to EditDecision speech & moments', () => {
  const words = [
    { start: 0, end: 400, word: '欢迎' },
    { start: 400, end: 900, word: '使用' },
    { start: 900, end: 1500, word: '剪辑' },
  ];
  const { speech, moments } = wordsToSpeechMoments(words, {
    keywords: [{ id: 'key-feature', match: '剪辑', affinity: 'start' }],
    fps: 30,
  });
  assert.equal(speech.words.length, 3);
  assert.equal(moments[0].id, 'key-feature');
  assert.equal(moments[0].wordId, 'W3');
  assert.match(buildFreesoundSearchUrl('whoosh'), /freesound\.org/);
});
