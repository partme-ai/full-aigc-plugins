import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { resolveEditDecision } from './edit-decision.mjs';

export function buildJianyingJobV2({ plan, ledger, inputRoot }) {
  if (!ledger?.artifact) throw new Error('export-jianying requires a completed or review-ready ledger with artifact');
  const edit = resolveEditDecision(plan.editDecision).decision;
  const secondsPerTick = edit.timebase.numerator / edit.timebase.denominator;
  const toUs = (ticks) => Math.round(ticks * secondsPerTick * 1_000_000);
  const assetsById = new Map((plan.assets ?? []).map((a) => [a.id, a]));

  const videoSegments = edit.clips.map((clip) => {
    const segReceipt = ledger.segments?.find((s) => s.id === clip.id)?.receipt;
    const startUs = toUs(clip.timelineInTicks ?? 0);
    const durUs = toUs(clip.sourceOutTicks - clip.sourceInTicks);
    return {
      id: clip.id,
      sourcePath: segReceipt?.path ?? ledger.artifact.path,
      sourceTimerangeUs: [0, durUs],
      targetTimerangeUs: [startUs, durUs],
      ...(clip.card ? { card: clip.card, style: clip.style ?? clip.card } : {}),
    };
  });

  const audioTracks = (plan.output?.audioTracks ?? []).map((track) => {
    const asset = assetsById.get(track.assetId);
    const path = asset ? resolve(inputRoot ?? dirname(ledger.artifact.path), asset.path) : null;
    return {
      assetId: track.assetId,
      role: track.role,
      path,
      gainDb: track.gainDb,
      targetStartUs: toUs(track.timelineInTicks ?? 0),
    };
  });

  const subtitleAsset = plan.output?.subtitleAssetId ? assetsById.get(plan.output.subtitleAssetId) : null;
  const subtitlePath = subtitleAsset ? resolve(inputRoot ?? dirname(ledger.artifact.path), subtitleAsset.path) : null;

  return {
    schemaVersion: 'jianying-job/v2',
    id: `${plan.id}-jianying`,
    canvas: {
      width: plan.output.width,
      height: plan.output.height,
      fps: plan.output.fps,
    },
    plate: {
      path: ledger.artifact.path,
      sha256: ledger.artifact.sha256,
      bytes: ledger.artifact.bytes,
      durationSeconds: ledger.artifact.durationSeconds,
    },
    tracks: {
      video: videoSegments,
      audio: audioTracks,
      ...(subtitlePath && existsSync(subtitlePath) ? { subtitles: [{ path: subtitlePath, format: 'srt' }] } : { subtitles: [] }),
    },
  };
}

export function writeJianyingJobV2({ plan, ledger, inputRoot, outPath }) {
  const job = buildJianyingJobV2({ plan, ledger, inputRoot });
  writeFileSync(outPath, `${JSON.stringify(job, null, 2)}\n`, 'utf8');
  return job;
}
