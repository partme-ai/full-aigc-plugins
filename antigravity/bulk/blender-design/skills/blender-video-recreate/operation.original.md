---
name: blender-video-recreate
description: 需要分析参考视频的镜头运动时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“如何判断参考镜头是推轨还是变焦？” Reconstruct a readable reference video's observable shots, articulated action, contacts, and camera motion as an editable Blender white-model video, then optionally prepare or run an authorized model-video handoff. Use for reference-video recreation, not prose-only original previs or simple video editing. 需要分析参考视频的镜头运动时使用。
---
> [中文示例 · 如何判断参考镜头是推轨还是变焦？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender reference-video recreation

Recreate what can be observed: timing, framing, screen-space motion, contacts, camera path,
and action continuity. Do not pass the source video through a style filter and call that a 3D
reconstruction. Monocular footage does not uniquely determine depth or hidden geometry; label
estimates and optimize them for the approved camera views.

## 什么时候使用（When to Use）

Use when the user supplies a readable video or bounded clip and wants its action, staging, or
camera movement rebuilt as an editable Blender white model. Do not use for a prose-only concept,
look development on an existing approved animation, or VSE-only editing.

## 输入与前置条件（Prerequisites）

- A locally readable or explicitly authorized reference video, target time range, desired changes,
  output root, and acceptance priorities.
- A Blender control route capable of scene inspection and mutation. If unavailable, report the
  missing route; installing or enabling one is a separate action.
- A declared frame rate and delivery size. Preserve source timing by default; do not silently
  retime it to convenient frame counts.
- Read [reference-analysis.md](references/reference-analysis.md) before inferring the shot table.
  Read [white-model-production.md](references/white-model-production.md) before scene mutation.
- Read [generation-handoff.md](references/generation-handoff.md) only when downstream model-video
  generation is in scope.

## 执行流程（Workflow）

Step 1. Probe the actual media and extract representative frames around shot boundaries, action
beats, contacts, occlusions, and camera-direction changes. If the media cannot be decoded, stop
instead of reconstructing from its title or description.

Step 2. Produce `shot-plan.md` with source timestamps and exact project frames. Record per shot:
composition, subject scale and screen position, environment anchors, articulated action beats,
prop state, contact order, camera intent, observed facts, and estimates.

Step 3. Establish scale, floor, stable subject ids, one object for each continuous prop, and an
editable articulated proxy or rig. For domain work, hand off by installed skill name:

- `blender-scene-assembly` for objects and collections;
- `blender-character-rigging` and `blender-character-animation` for articulated performance;
- `blender-cinematography` for lens, framing, path, and handheld response;
- `blender-quality-validation` for contacts, floor penetration, gait, prop handoff, and visibility.

Install missing domain skills with
`npx skills add full-aigc-skills/blender-skills --skill <skill-name>`; never depend on sibling
relative paths.

Step 4. Block coarse action and camera first, then refine contacts and transitions. Recreate the
source action order and cumulative imbalance rather than resetting the character after every hit
or beat. Keep effects, textures, sound, and final styling out of white-model acceptance unless the
user explicitly includes them.

Step 5. Render a cheap complete preview. Compare source and reconstruction at representative
frames and motion intervals using [acceptance-checklist.md](references/acceptance-checklist.md).
Correct bounded timing, composition, sliding, same-side gait, penetration, prop discontinuity, or
camera loss; do not use aesthetic differences to excuse geometric or temporal errors.

Step 6. Save the editable `.blend`, white-model video, `shot-plan.md`, `comparison.md`, and
acceptance record. If authorized generation is requested, prepare `prompts.md`, choose an actually
available provider route, and keep its result acceptance separate from Blender acceptance.

## 验证与交付证据（Validation）

Return an evidence packet containing source hash and probed properties, target segment, project
FPS/frame range, Blender scene and preview paths, inspected intervals, representative frame pairs,
measured validation results, unresolved estimates, and artifact hashes. Use `PASS`, `FAIL`, or
`UNVERIFIED` per layer: media analysis, Blender structure, motion/contact, camera/composition,
encoding, and optional generated video. A successful encode is not motion approval.

Use [examples/validation.md](examples/validation.md) for the minimum result shape.

## Rules 与能力边界（不适用场景）

- Do not claim exact 3D recovery from one view or invent unreadable action.
- Do not replace articulated characters with sliding single primitives when limb motion or contact
  order is part of acceptance.
- Do not overwrite the only source or approved `.blend`; save a new version or transaction.
- Do not upload reference media, incur a charge, or submit a remote task without the required
  authorization and budget envelope.
- Windows foreground Blender and real paid-provider behavior remain `UNVERIFIED` until tested in
  that environment; portable instructions are not runtime proof.

## Gotchas（常见问题与恢复）

- Ambiguous depth: match screen-space landmarks and parallax, then document the chosen depth.
- Foot sliding or same-side gait: fix root speed, planted-foot intervals, and opposing limb phase.
- Prop teleport at release/catch: retain one prop and verify world transforms before/after the
  constraint switch.
- Camera looks smooth but misses contact: validate visibility at the exact impact frames.
- Remote timeout: query the stored task id; never resubmit merely because the client timed out.
- Repeated defect after two bounded repair rounds: preserve the best version and report the exact
  interval and remaining deviation instead of looping indefinitely. See
  [examples/recovery.md](examples/recovery.md).

## 快速开始与能力边界说明

什么时候使用？需要分析参考视频的镜头运动时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “分析参考视频的镜头运动，先只读检查。”
- “请对照两个版本，列出时间码、透视变化和相机轨迹的差异。”
- “出现了‘把焦距变化误当平移’，先给修复建议，保留原件。”

- **擅长**　核对时间码、透视变化和相机轨迹，比较版本差异，复查“把焦距变化误当平移”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对时间码、透视变化和相机轨迹，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把焦距变化误当平移”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对比前景和背景视差。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从时间码、透视变化和相机轨迹开始。
3. **容易误判什么？**　把焦距变化误当平移。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对比前景和背景视差。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
