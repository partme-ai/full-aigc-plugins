import assert from 'node:assert/strict';
import test from 'node:test';
import { inspectCard, listCards, loadLibrary, loadStyleMap, resolveShotcraftStyle, validateShotcraftProps } from '../src/cards-registry.mjs';
import { main } from '../src/cli.mjs';

test('cards library covers all 124 cards and 150 mapped styles', () => {
  const lib = loadLibrary();
  const styleMap = loadStyleMap();
  assert.equal(lib.cards.length, 124);
  const allStyles = lib.cards.flatMap((c) => c.styles.map((s) => s.key));
  assert.equal(allStyles.length, 150);
  for (const key of allStyles) {
    assert.ok(styleMap[key], `missing style mapping for ${key}`);
  }
});

test('listCards filters by category, energy, and query', () => {
  const all = listCards();
  assert.equal(all.length, 124);
  const openings = listCards({ category: 'opening' });
  assert.equal(openings.length, 11);
  const ink = listCards({ query: 'brand-ink-open' });
  assert.equal(ink.length, 1);
  assert.equal(ink[0].name, 'brand-ink-open');
});

test('inspectCard returns schema, implementation path, and invariants', () => {
  const info = inspectCard('brand-ink-open');
  assert.equal(info.card, 'brand-ink-open');
  assert.equal(info.category, 'opening');
  assert.ok(info.implementation.endsWith('.tsx'));
  assert.ok(info.propsSchema.title);
  assert.ok(info.invariants.length > 0);

  const byStyle = resolveShotcraftStyle('chart-live-moves', 'axis-rescale-shock');
  assert.equal(byStyle.styleKey, 'axis-rescale-shock');
  assert.throws(() => resolveShotcraftStyle('non-existent-card'), /unknown shotcraft card/);
  assert.doesNotThrow(() => validateShotcraftProps({ title: 'Hello', items: ['A', 'B'] }));
  assert.throws(() => validateShotcraftProps([]), /must be an object/);
});

test('CLI cards list and cards inspect return valid JSON', async () => {
  let out = '';
  const io = { stdout: { write: (s) => { out += s; } }, stderr: { write: () => {} } };
  const code1 = await main(['cards', 'list', '--category', 'opening'], io);
  assert.equal(code1, 0);
  assert.equal(JSON.parse(out).count, 11);

  out = '';
  const code2 = await main(['cards', 'inspect', 'brand-ink-open'], io);
  assert.equal(code2, 0);
  assert.equal(JSON.parse(out).card, 'brand-ink-open');
});
