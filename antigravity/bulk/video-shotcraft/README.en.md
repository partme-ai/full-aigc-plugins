<div align="center">

<img src="./assets/logo-approved.png" width="92" height="92" alt="video-shotcraft logo">

# Video Shotcraft

**One Prompt → Pre-Validated Editing Script → 124 Motion Recipe Cards + FFmpeg/Remotion Dual-Engine Composition**

*Product promos · AI hybrid films · Talking-head packaging · JianYing draft handoff — deterministic, reviewable, and resumable.*

[![License](https://img.shields.io/badge/License-Apache%202.0-285444)](LICENSE)
[![Cards](https://img.shields.io/badge/Shot%20Cards-124%20%2F%20150%20styles-d3923c)](docs/shot-prompts.md)
[![Engines](https://img.shields.io/badge/Engines-FFmpeg%20%2B%20Remotion-1f6feb)](#dual-engine-architecture)
[![Hosts](https://img.shields.io/badge/Hosts-Codex%20%7C%20ZCode%20%7C%20Claude%20%7C%20Kimi%20%7C%20DSH-0969da)](#install)

[简体中文](README.md) · **English**

[Quick Prompts](#quick-prompts) ·
[124 Shot Cards Cookbook](docs/shot-prompts.md) ·
[Official Promo MP4](assets/promo/video-shotcraft-promo.mp4) ·
[Dual-Engine Architecture](#dual-engine-architecture) ·
[Install](#install)

---

<img src="./assets/readme/promo-preview.gif" width="88%" alt="Video Shotcraft 5-shot official promo preview">

<br>

<sub>▲ Rendered directly by this plugin via <code>compile-script → quote → run</code> (<a href="assets/promo/video-shotcraft-promo.mp4">Watch full MP4</a> · <a href="assets/promo/spec.json">View spec.json</a>)</sub>

<br>

<img src="./assets/readme/shot-strip.png" width="100%" alt="5-shot contact sheet: brand-ink-open, spotlight-hero-card, card-stack, axis-rescale-shock, outro-group-photo-launch">

</div>

---

## Why Video Shotcraft?

- **Pre-Execution Editing Script Gate**: Before any frame renders, your prompt is compiled into a deterministic `VideoPlan v1.2.0` JSON script (`compile-script` + `validate-plan`), locking theme tokens, shot recipes, audio roles (`music` uniqueness), and budget quotes.
- **All 124 Cards / 150 Styles Ready from JSON**: No hand-writing TSX per project. Every card from [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) is indexed (`cards list` / `cards inspect`) and wrapped for zero-TSX JSON-driven rendering, including `ClipCard` for wrapping AI-generated or live MP4s.
- **Dual-Engine + Content-Addressed Caching**: FFmpeg handles fast rough cuts, ASR slicing, and final audio mastering; Remotion renders motion cards via a lazy local sandbox (`~/.partme/shotcraft-runtime`) reusing your local Chrome/Edge. Unchanged shots reuse cached receipts.

---

## Quick Prompts

Copy any prompt from **[📘 124 Cards / 150 Styles Prompt Cookbook](docs/shot-prompts.md)**, or start with:

- *"Use `brand-ink-open`, `spotlight-hero-card`, and `card-stack` to build a 15-second promo for my product."*
- *"Slice this talking-head recording and trigger `chart-live-moves` (`axis-rescale-shock`) at the key metric."*
- *"Wrap these 3 AI clips from `minimax-design` in `quad-split-parallel-scenes` and export a JianYing draft."*

---

## Install & CLI

```bash
codex plugin marketplace add partme-ai/full-aigc-plugins
codex plugin add video-shotcraft@full-aigc-plugins
```

```bash
node bin/video-shotcraft probe
node bin/video-shotcraft bootstrap
node bin/video-shotcraft cards list
node bin/video-shotcraft cards inspect brand-ink-open
node bin/video-shotcraft compile-script spec.json --out plan.json
node bin/video-shotcraft quote plan.json --stage rough
node bin/video-shotcraft run plan.json --stage rough --approval rough-approval.json
node bin/video-shotcraft export-jianying plan.json.job.json plan.json --out jianying-job.json
```

### Verification

```bash
node --test tests/*.test.mjs
python3 -m pytest tests/test_skill_vendor.py
```

---

## License & Notices

- Code and docs: [Apache-2.0](LICENSE). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for `Vincentwei1021/video-shotcraft` (Apache-2.0), `eternityspring/reelbench-skills` (Apache-2.0), and `achimala/dream-loop` (MIT) attributions.
- Remotion rendering engine: subject to the [Remotion License](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md) (free for individuals and teams of ≤3; commercial entities with 4+ employees may require a paid license).
