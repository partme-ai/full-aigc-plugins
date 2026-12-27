---
name: blender-previs
description: 需要预演三机位对话的轴线关系时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“一条 5 秒、每秒 24 帧的镜头预演怎么安排？” Use when turning a story or shot list into a color-coded white-model previs video in Blender, producing placeholder blocking, exact cut timing, and a machine-readable geometry-to-role map for downstream Seedance video generation. 需要预演三机位对话的轴线关系时使用。
---
> [中文示例 · 一条 5 秒、每秒 24 帧的镜头预演怎么安排？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender white-model previs

Previs answers three questions cheaply and deterministically: where the camera is,
when the cut happens, and where every subject stands and moves. Iterate those here,
in Blender, for free — never burn paid video-generation attempts on framing or timing
guesses. This Skill produces a previs package, not a final-quality film: placeholders
have no costume, texture, or limb articulation by design.

## When to use

- The user provides a story, script, or shot list and wants a blocking/timing preview.
- A downstream video request (Seedance/Dreamina) needs a camera-and-timing reference
  video instead of text-only prompting.
- An existing previs shot is rejected and must be re-blocked without touching the others.

Do not use this Skill for lookdev, final renders, or character performance. Route those
to `blender-design-render-compositing` and `blender-design-character-animation`.

## Workflow

1. **Read status first.** Call `blender_connection_status`. With no guarded Harness
   session connected, route to `blender-design-mcp-setup`; never assume Blender exists
   because this Skill was loaded.
2. **Fix the shot table.** Accept a structured shot table conforming to
   [previs-shot-table.schema.json](references/previs-shot-table.schema.json), or derive
   one from prose and get the derivation confirmed before building anything. Every shot
   needs a stable id, integer frame range at the project fps, shot size, camera intent,
   and per-subject position or motion beats. Frame arithmetic is the contract: the shot
   durations must sum to the project total exactly.
3. **Cast the placeholder scene.** One primitive per role, cast from the default
   convention table below unless the user overrides it. Colors must stay visually
   distinguishable from each other and from the environment; one role never shares a
   color with another. Name every placeholder `previs_role_<roleId>` and record the
   full mapping as [previs-map.schema.json](references/previs-map.schema.json) content.
   Add a ground plane and one neutral scale reference.
4. **Block, do not perform.** Keyframe only object location and orientation, with
   **linear interpolation on every fcurve**: default bezier AUTO handles let a
   neighboring key cliff (an explosion pop, a cut-boundary teleport) bend unrelated
   segments and drag a tracked subject off-center. Limb articulation, facial
   performance, and physics are intentionally absent; say so in the deliverable
   instead of approximating them.
5. **Camera per shot.** Follow `blender-design-cinematography` for placement, lens
   intent, and moves. A search/POV shot aims at what the character is looking for —
   key the tracking target onto the subject being found, not at empty space. Cuts
   are hard frame-range boundaries from the shot table; add a transition only when
   the table explicitly requests one.
6. **Render cheap, per shot.** Render each shot as its own frame-range job
   (`job.submit` with `RENDER_ANIMATION_FRAMES`, Workbench or low-sample EEVEE) so a
   rejected shot re-renders alone. Via `blender-design-background-jobs`.
7. **Stitch with exact cut frames.** Assemble the per-shot clips in the sequencer
   (`COMPOSE_VIDEO`, via `blender-design-sequence-editing`) and verify the composited
   duration equals the shot-table total in integer frames.
8. **Deliver the previs package:** the previs video, the shot table, the geometry-to-role
   map, and the downstream handoff prompt drafted from
   [seedance-handoff-prompt.md](references/seedance-handoff-prompt.md) — that prompt is
   what `codex-dreamina-3d-from-blender` or `dreamina-video-production` consumes to turn
   this previs into a real shot.
9. **Iterate in place.** A rejected shot keeps its id; re-block and re-render only that
   shot, restitch, and reissue the package. Never renumber shots: downstream references
   and approvals hang off the ids.

## Default color convention

Override as a set, per project, in the geometry-to-role map; never ad hoc per shot.

| Role class | Primitive | Color |
| --- | --- | --- |
| Protagonist | Cube | Light cyan `#7FD4C1` |
| Antagonists / pursuers | Cubes, one each | Dark gray `#4A4A4A` |
| Hero prop (rocket, weapon, macguffin) | Cylinder | Red `#D9483B` |
| Ground vehicle | Box | White `#F2F2F2` |
| Rail or large vehicle | Long box | Teal `#2E8B8B` |
| Environment landmark | Keep real blocking mass, untextured | Neutral gray |

## Never do

- Never claim the previs represents limb motion, performance, or final visuals.
- Never let two roles share one color, or change a role's color mid-project.
- Never move a cut or retime a shot without updating the shot table first.
- Never submit a paid video-generation request from this Skill; producing the handoff
  prompt is where it ends.
- Never treat a rendered previs as approval to skip the user's shot-table review.

## 快速开始与能力边界说明

什么时候使用？需要预演三机位对话的轴线关系时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “预演三机位对话的轴线关系，先只读检查。”
- “请对照两个版本，列出俯视站位图和机位顺序的差异。”
- “出现了‘反打镜头出现视线跳变’，先给修复建议，保留原件。”

- **擅长**　核对俯视站位图和机位顺序，比较版本差异，复查“反打镜头出现视线跳变”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对俯视站位图和机位顺序，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“反打镜头出现视线跳变”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先逐镜标注左右关系与遮挡。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从俯视站位图和机位顺序开始。
3. **容易误判什么？**　反打镜头出现视线跳变。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　逐镜标注左右关系与遮挡。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
