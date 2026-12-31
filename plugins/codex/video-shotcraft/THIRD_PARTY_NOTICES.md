# Third-party notices

## eternityspring/reelbench-skills

- Source: https://github.com/eternityspring/reelbench-skills
- Revision: `75520c7b32ab5af8b22c5e4f79705efbbc0d8e07`
- License: Apache-2.0
- Usage: the complete `video-shots` and `video-sync` Skill directories are distributed byte-for-byte as active Skills.
- Modifications: none inside either upstream Skill directory.
- License copy: `licenses/reelbench-Apache-2.0.txt`

The upstream `video-shots` documentation credits `eternityspring/shuohao-skills`
as methodological inspiration under Apache-2.0. That attribution remains in the
unmodified upstream README files.

## achimala/dream-loop

- Source: https://github.com/achimala/dream-loop
- License: MIT
- Copyright: (c) 2026 Anshu Chimala
- Usage: the four-dimension visual-review rubric (Composition / Lighting / Materials /
  Details, weights 0-3-3-3-1, total 10) and the associated discipline (actionable gap
  feedback, fresh-context judging, cross-round regression detection, stall-and-escalate
  exit criteria) were adapted into `schemas/semantic_evidence.schema.json`,
  `src/semantic-evidence.mjs`, `skills/video-factory-harness/SKILL.md` §3a/§3b, and the
  OpenSpec changes archived under `openspec/changes/archive/2026-09-21-*`.
- Modifications: rubric text was rewritten for video-frame review rather than 3D-scene
  convergence; no upstream source files are distributed.

## Vincentwei1021/video-shotcraft

- Source: https://github.com/Vincentwei1021/video-shotcraft
- License: Apache-2.0
- Copyright: (c) 2026 Wei Yihao
- Usage: the 124 shot recipe cards (150 motion styles), `assets/lib/` Remotion components (including `ClipCard`, `PageCam`, `DigitRoll`, `FlashCut`, `Caption`), `demos/` reference implementations, `promo-energy-arc` sequence skeleton, and `workbench/` browser editor are adapted into `cards/`, `references/`, and `workbench/`.
- Modifications: extracted into a lightweight JSON-driven `ShotcraftAdapter` and `VideoPlan` v1.2.0 schema without bundling `node_modules` or preview `.mp4` media.
- Note on Remotion: the underlying Remotion rendering engine (`remotion@4.0.484`) is subject to the Remotion License (free for individuals and small teams; commercial entities with 4+ employees may require a paid license: https://github.com/remotion-dev/remotion/blob/main/LICENSE.md).

This is an engineering compliance record, not legal advice.
