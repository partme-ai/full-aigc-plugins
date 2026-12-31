import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { validateSchemaInstance } from './schema-lite.mjs';
import { resolveEditDecision } from './edit-decision.mjs';
import { resolveShotcraftStyle, validateShotcraftProps } from './cards-registry.mjs';

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));
const readSchema = (name) => JSON.parse(readFileSync(join(ROOT, 'schemas', `${name}.schema.json`), 'utf8'));
const VIDEO_PLAN_SCHEMA = readSchema('video_plan');
const EDIT_DECISION_SCHEMA = readSchema('edit_decision');

const ordered = (value) => {
  if (Array.isArray(value)) return value.map(ordered);
  if (value && typeof value === 'object') return Object.fromEntries(Object.keys(value).sort().map((key) => [key, ordered(value[key])]));
  return value;
};

export function canonicalHash(value) {
  return createHash('sha256').update(JSON.stringify(ordered(value))).digest('hex');
}

export function validateVideoPlan(plan) {
  if (plan.mode !== 'local_composition') throw new Error('only local_composition is available');
  const issues = [
    ...validateSchemaInstance(VIDEO_PLAN_SCHEMA, plan),
    ...validateSchemaInstance(EDIT_DECISION_SCHEMA, plan.editDecision, '$.editDecision'),
  ];
  if (issues.length) throw new Error(`${issues[0].path}: ${issues[0].message}`);
  if (plan.editDecision) resolveEditDecision(plan.editDecision);
  if (!Number.isInteger(plan.round) || plan.round < 1) throw new Error('invalid round');
  if (!plan.editDecision || !Array.isArray(plan.assets) || !plan.assets.length) throw new Error('plan requires editDecision and assets');
  const { width, height, fps } = plan.output ?? {};
  if (![width, height].every((x) => Number.isInteger(x) && x > 0 && x % 2 === 0)) throw new Error('output dimensions must be positive even integers');
  if (!Number.isFinite(fps) || fps <= 0 || fps > 120) throw new Error('invalid output fps');
  const assets = new Map(plan.assets.map((asset) => [asset.id, asset]));
  if (assets.size !== plan.assets.length) throw new Error('duplicate asset id');
  if (plan.output.audioAssetId && plan.output.audioTracks?.length) throw new Error('use audioAssetId or audioTracks, not both');
  for (const [field, kind] of [['audioAssetId', 'audio'], ['subtitleAssetId', 'subtitle'], ['watermarkAssetId', 'image']]) {
    const id = plan.output?.[field];
    if (id && assets.get(id)?.kind !== kind) throw new Error(`${field} must reference a ${kind} asset`);
  }
  const musicTracks = [];
  for (const track of plan.output?.audioTracks ?? []) {
    if (assets.get(track.assetId)?.kind !== 'audio') throw new Error(`audio track ${track.assetId} must reference an audio asset`);
    if (track.role === 'music') musicTracks.push(track.assetId);
  }
  if (musicTracks.length > 1) throw new Error('duplicate music track: only one primary music track is allowed');

  const musicAssets = plan.assets.filter((a) => a.audioRole === 'music').map((a) => a.id);
  if (musicAssets.length > 1) throw new Error('audioRole conflict: only one asset may have audioRole "music"');
  if (musicAssets.length === 1 && musicTracks.length === 1 && musicAssets[0] !== musicTracks[0]) {
    throw new Error('audioRole conflict: cannot layer multiple music sources');
  }

  for (const clip of plan.editDecision?.clips ?? []) {
    if (clip.engine === 'remotion' || clip.card) {
      resolveShotcraftStyle(clip.card, clip.style);
      validateShotcraftProps(clip.props);
      const refAsset = clip.assetId ?? clip.props?.assetId;
      if (refAsset && !assets.has(refAsset)) {
        throw new Error(`shotcraftClip ${clip.id} references unknown asset "${refAsset}"`);
      }
    } else if (clip.assetId && !assets.has(clip.assetId)) {
      throw new Error(`clip ${clip.id} references unknown asset "${clip.assetId}"`);
    }
  }
  return plan;
}

/**
 * Compile a high-level prompt/storyboard specification into a validated VideoPlan v1.2.0
 * editing script before any rendering begins.
 */
export function compileScript(spec) {
  if (!spec || typeof spec !== 'object') throw new Error('script spec must be an object');
  const fps = Number(spec.output?.fps ?? 30);
  const shots = Array.isArray(spec.shots) ? spec.shots : [];
  if (!shots.length) throw new Error('script spec requires at least one shot');

  let cursorTicks = 0;
  const clips = shots.map((shot, idx) => {
    const id = shot.id ?? `C${String(idx + 1).padStart(2, '0')}`;
    const durationTicks = shot.durationTicks ?? Math.max(1, Math.round(Number(shot.durationSeconds ?? 5) * fps));
    const transition = shot.transition ?? 'cut';
    const gainDb = Number(shot.gainDb ?? 0);
    const clip = shot.card
      ? (() => {
        const resolved = resolveShotcraftStyle(shot.card, shot.style);
        return {
          id,
          engine: 'remotion',
          card: resolved.card.name,
          style: resolved.styleKey,
          props: shot.props ?? {},
          ...(shot.assetId ? { assetId: shot.assetId } : {}),
          sourceInTicks: 0,
          sourceOutTicks: durationTicks,
          ...(shot.anchor ? { anchor: shot.anchor } : { timelineInTicks: cursorTicks }),
          track: 0,
          transition,
          gainDb,
        };
      })()
      : {
        id,
        assetId: shot.assetId,
        sourceInTicks: shot.sourceInTicks ?? 0,
        sourceOutTicks: shot.sourceOutTicks ?? durationTicks,
        ...(shot.anchor ? { anchor: shot.anchor } : { timelineInTicks: cursorTicks }),
        track: 0,
        transition,
        motion: shot.motion ?? 'static',
        gainDb,
      };
    cursorTicks += durationTicks;
    return clip;
  });

  const plan = {
    schemaVersion: '1.2.0',
    id: spec.id ?? 'shotcraft-plan',
    mode: 'local_composition',
    round: spec.round ?? 1,
    ...(spec.themeTokens ? { themeTokens: spec.themeTokens } : {}),
    ...(spec.beatGrid ? { beatGrid: spec.beatGrid } : {}),
    assets: spec.assets ?? [],
    editDecision: {
      schemaVersion: '1.2.0',
      id: `${spec.id ?? 'shotcraft'}-edit`,
      revision: 1,
      timebase: { numerator: 1, denominator: fps },
      ...(spec.speech ? { speech: spec.speech } : {}),
      ...(spec.moments ? { moments: spec.moments } : {}),
      ...(spec.selections ? { selections: spec.selections } : {}),
      clips,
    },
    output: {
      aspect: spec.output?.aspect ?? '16:9',
      width: spec.output?.width ?? 1920,
      height: spec.output?.height ?? 1080,
      fps,
      requireAudio: Boolean(spec.output?.requireAudio ?? false),
      ...(spec.output?.audioAssetId ? { audioAssetId: spec.output.audioAssetId } : {}),
      ...(spec.output?.audioTracks ? { audioTracks: spec.output.audioTracks } : {}),
      ...(spec.output?.subtitleAssetId ? { subtitleAssetId: spec.output.subtitleAssetId } : {}),
      ...(spec.output?.watermarkAssetId ? { watermarkAssetId: spec.output.watermarkAssetId } : {}),
      ...(spec.output?.title ? { title: spec.output.title } : {}),
    },
  };

  return validateVideoPlan(plan);
}
