/**
 * Converts volcengine-design bigmodel ASR word-level JSONL entries ({start, end, word})
 * into EditDecision v1.2.0 `speech` + `moments` so Shotcraft cards can anchor directly
 * to spoken keywords.
 */
export function wordsToSpeechMoments(words, { keywords = [], fps = 30 } = {}) {
  if (!Array.isArray(words) || !words.length) throw new Error('words array is empty');
  const toTicks = (ms) => Math.round((Number(ms) / 1000) * fps);
  const speechWords = [];
  let prevEnd = 0;
  for (let i = 0; i < words.length; i++) {
    const w = words[i];
    const startTicks = Math.max(prevEnd, toTicks(w.start));
    const endTicks = Math.max(startTicks + 1, toTicks(w.end));
    prevEnd = endTicks;
    speechWords.push({
      id: `W${i + 1}`,
      text: String(w.word ?? '').slice(0, 64) || ' ',
      startTicks,
      endTicks,
    });
  }

  const moments = [];
  for (const kw of keywords) {
    const id = String(kw.id).toLowerCase().replace(/[^a-z0-9-]/g, '-').slice(0, 40);
    const term = String(kw.match ?? '').toLowerCase();
    const hit = speechWords.find((sw) => sw.text.toLowerCase().includes(term));
    if (hit) {
      moments.push({ id, wordId: hit.id, affinity: kw.affinity ?? 'start' });
    }
  }

  return {
    speech: { language: 'zh-CN', words: speechWords },
    moments,
  };
}

export function buildFreesoundSearchUrl(query, { cc0Only = true } = {}) {
  const filter = cc0Only ? '&f=license:%22Creative%20Commons%200%22' : '';
  return `https://freesound.org/search/?q=${encodeURIComponent(String(query))}${filter}`;
}
