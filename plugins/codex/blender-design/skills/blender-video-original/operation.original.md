---
name: blender-video-original
description: 需要为原创短片核查镜头衔接时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“原创短片上镜开门用右手，下镜突然换左手。” Turn a prose video concept into a timed, editable Blender white-model scene with articulated action, camera motion, preview evidence, and an optional authorized model-video handoff. Use for original concepts without a required reference-video reconstruction. 需要为原创短片核查镜头衔接时使用。
---
> [中文示例 · 原创短片上镜开门用右手，下镜突然换左手。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender original white-model video

Convert prose into an executable shot contract, then build and validate an editable Blender white
model before spending time or money on final styling. A mood image may guide appearance; if a video
must be followed for action or camera timing, use `blender-video-recreate` instead.

## 什么时候使用（When to Use）

Use for an original short, one-take action, product beat, scene concept, or story moment that needs
3D blocking, articulated motion, camera timing, and a white-model preview. Do not use for editing
existing clips or for rebuilding a supplied reference video's observable movement.

## 输入与前置条件（Prerequisites）

- A concept, required subjects/actions, output root, and explicit must-preserve/forbidden elements.
- Duration, FPS, dimensions, aspect ratio, and shot structure when specified. If absent, select
  reversible defaults and label them in `shot-plan.md`; defaults are not user requirements.
- A Blender control route capable of scene inspection and mutation. Missing tools do not authorize
  installation or a substitute provider.
- Read [shot-planning.md](references/shot-planning.md) before mutation and
  [white-model-production.md](references/white-model-production.md) before animation.
- Read [generation-handoff.md](references/generation-handoff.md) only when downstream generation is
  in scope.

## 执行流程（Workflow）

Step 1. Create `shot-plan.md` with stable shot ids, integer frame intervals, role ids, environment
anchors, action beats, contact/trigger events, camera intent, ending state, and documented defaults.
Cause must precede effect; allocate preparation, action, follow-through, and settling time.

Step 2. Build scale, floor, environment masses, articulated characters, persistent props, and the
delivery camera. Hand off domain work by installed Skill name:

- `blender-scene-assembly` for scene structure;
- `blender-character-rigging` and `blender-character-animation` for bodies and props;
- `blender-cinematography` for framing and motion;
- `blender-quality-validation` for measurable acceptance;
- `blender-render-compositing` and `blender-sequence-editing` for approved output.

Install a missing dependency with
`npx skills add full-aigc-skills/blender-skills --skill <skill-name>`; do not assume sibling files
exist after a granular install.

Step 3. Animate in dependency order: root motion and balance, planted feet, opposing limbs,
interaction contacts, prop constraints/free flight, gaze, secondary motion, then camera response.
Keep one persistent object for a prop across grip, release, flight, catch, and recovery.

Step 4. Render a cheap full-duration preview and inspect the intervals listed in
[acceptance-checklist.md](references/acceptance-checklist.md). Repair bounded defects without
rebuilding unrelated approved work. Technical validation and visual review are both required.

Step 5. Save the editable `.blend`, white-model preview, `shot-plan.md`, prompt package, and
acceptance record. Stop here when the user asks only for a white model.

Step 6. If authorized model-video generation is requested, discover the actual provider
capability, bind upload consent and budget, submit at most the authorized request, persist its task
id, and validate its result independently from the white model.

## 验证与交付证据（Validation）

Record assumptions, scene revision/snapshot, project FPS and exact frame range, role/object map,
action intervals, measured gait/contact/floor/camera results, inspected playback ranges, preview
and `.blend` hashes, encoding properties, and remaining risks. Status each layer separately as
`PASS`, `FAIL`, or `UNVERIFIED`; use [examples/validation.md](examples/validation.md).

## Rules 与能力边界（不适用场景）

- Do not silently add characters, shots, props, or narrative events that contradict the concept.
- Do not use a sliding rigid placeholder when articulated action is an acceptance target.
- Do not treat a successful render, keyframe count, or tool response as proof of good motion.
- Do not upload, publish, install, charge, or overwrite without the authority required for that
  action.
- Windows foreground Blender and real paid-provider behavior remain `UNVERIFIED` until exercised;
  local macOS evidence cannot be generalized to them.

## Gotchas（常见问题与恢复）

- Too many beats for the duration: simplify or lengthen the plan before animation; do not compress
  contacts until they become unreadable.
- Same-side gait or sliding: correct phase, root speed, step length, and foot-lock intervals.
- Trigger occurs early: drive the effect from the verified contact frame, not an approximate beat.
- Camera interpolation overshoots: inspect adjacent frames and adjust handles/path timing.
- Encoded video is valid but performance is not: keep encoding PASS and motion FAIL/UNVERIFIED.
- Two bounded repairs fail: preserve the best version, report the exact interval, and follow
  [examples/recovery.md](examples/recovery.md).

## 快速开始与能力边界说明

什么时候使用？需要为原创短片核查镜头衔接时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “为原创短片核查镜头衔接，先只读检查。”
- “请对照两个版本，列出分镜时长、人物动作和镜头轴线的差异。”
- “出现了‘相邻镜头动作阶段不连贯’，先给修复建议，保留原件。”

- **擅长**　核对分镜时长、人物动作和镜头轴线，比较版本差异，复查“相邻镜头动作阶段不连贯”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对分镜时长、人物动作和镜头轴线，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“相邻镜头动作阶段不连贯”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对上一个出点与下一个入点。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从分镜时长、人物动作和镜头轴线开始。
3. **容易误判什么？**　相邻镜头动作阶段不连贯。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　核对上一个出点与下一个入点。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
