import { existsSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));
const LIBRARY_PATH = join(ROOT, 'cards', 'library.json');
const STYLE_MAP_PATH = join(ROOT, 'cards', 'style-map.json');

let cachedLibrary = null;
let cachedStyleMap = null;

export function loadLibrary() {
  if (!cachedLibrary) cachedLibrary = JSON.parse(readFileSync(LIBRARY_PATH, 'utf8'));
  return cachedLibrary;
}

export function loadStyleMap() {
  if (!cachedStyleMap) cachedStyleMap = JSON.parse(readFileSync(STYLE_MAP_PATH, 'utf8'));
  return cachedStyleMap;
}

const DEFAULT_PROPS_SCHEMA = {
  assetId: { type: 'string', description: 'Optional registered asset ID (image or video for ClipCard/PageCam)' },
  title: { type: 'string', description: 'Primary headline or wordmark text override' },
  subtitle: { type: 'string', description: 'Secondary kicker, caption, or sub-headline' },
  accentColor: { type: 'string', description: 'Hex/OKLCH accent color override' },
  backgroundColor: { type: 'string', description: 'Background color override' },
  items: { type: 'array', description: 'Optional list of labels/data items for list/chart/card-stack recipes' },
  loopVideo: { type: 'boolean', description: 'Enable ClipCard seamless crossfade loop for video assets' },
  loopDurationInFrames: { type: 'integer', description: 'Playable source frames when loopVideo is true' },
  caption: { type: 'string', description: 'Optional bottom caption bar for ClipCard' },
  customTsx: { type: 'string', description: 'Optional relative path to custom TSX component (Tier C escape hatch)' },
};

export function listCards({ category, energy, query } = {}) {
  const lib = loadLibrary();
  const q = query ? String(query).toLowerCase() : '';
  return lib.cards
    .filter((c) => !category || c.category === category)
    .filter((c) => !energy || String(c.energy ?? '').includes(energy))
    .filter((c) => {
      if (!q) return true;
      const hay = `${c.name} ${c.summary} ${c.use} ${c.styles.map((s) => `${s.key} ${s.description ?? ''}`).join(' ')}`.toLowerCase();
      return hay.includes(q);
    })
    .map((c) => ({
      name: c.name,
      category: c.category,
      energy: c.energy,
      duration: c.duration,
      use: c.use,
      styles: c.styles.map((s) => s.key),
    }));
}

export function resolveShotcraftStyle(cardName, styleKey) {
  const lib = loadLibrary();
  const styleMap = loadStyleMap();
  const targetKey = styleKey || cardName;
  const card = lib.cards.find((c) => c.name === cardName || c.styles.some((s) => s.key === targetKey));
  if (!card) {
    throw new Error(`unknown shotcraft card "${cardName}"`);
  }
  const resolvedStyle = styleKey
    ? card.styles.find((s) => s.key === styleKey)?.key
    : card.styles[0]?.key;
  if (!resolvedStyle || !styleMap[resolvedStyle]) {
    throw new Error(`unknown style "${styleKey}" for shotcraft card "${card.name}"`);
  }
  return { card, styleKey: resolvedStyle, entry: styleMap[resolvedStyle] };
}

function parseCardSections(mdPath) {
  if (!existsSync(mdPath)) return { params: [], invariants: [] };
  const text = readFileSync(mdPath, 'utf8');
  const extractSection = (heading) => {
    const m = new RegExp(`## ${heading}\\s*\\n([\\s\\S]*?)(?=\\n## |$)`).exec(text);
    return m ? m[1].trim().split('\n').filter((l) => l.trim()) : [];
  };
  return {
    params: extractSection('参数表'),
    invariants: extractSection('已知坑'),
  };
}

export function inspectCard(cardOrStyle) {
  const { card, styleKey, entry } = resolveShotcraftStyle(cardOrStyle, undefined);
  const mdPath = join(ROOT, 'cards', 'shots', card.category, `${card.name}.md`);
  const { params, invariants } = parseCardSections(mdPath);
  return {
    card: card.name,
    category: card.category,
    summary: card.summary,
    use: card.use,
    duration: card.duration,
    energy: card.energy,
    intention: card.intention,
    styles: card.styles.map((s) => ({ key: s.key, label: s.label, description: s.description })),
    defaultStyle: styleKey,
    implementation: `cards/demos/${entry.rel}`,
    propsSchema: DEFAULT_PROPS_SCHEMA,
    parameterNotes: params,
    invariants,
  };
}

export function validateShotcraftProps(props = {}) {
  if (props === null || typeof props !== 'object' || Array.isArray(props)) {
    throw new Error('shotcraftClip.props must be an object');
  }
  if (props.accentColor !== undefined && typeof props.accentColor !== 'string') {
    throw new Error('shotcraftClip.props.accentColor must be a string');
  }
  if (props.items !== undefined && !Array.isArray(props.items)) {
    throw new Error('shotcraftClip.props.items must be an array');
  }
  return true;
}
