---
name: blender-use
description: 需要判断现有场景该先修材质还是灯光时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“产品一片灰，先改材质还是灯光？” Route requests to managed or Connector Blender workflows when a user wants Codex to create, modify, review, save, or export a Blender design. 需要判断现有场景该先修材质还是灯光时使用。
---
> [中文示例 · 产品一片灰，先改材质还是灯光？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender Design Router

Use this as the entry point. Route new or Codex-launched sessions to `blender-managed`,
already-open Blender windows to `blender-connector`, design work to
`blender-design-design`, read-only questions to `blender-design-inspect`, visual evidence to
`blender-design-preview`, approved outputs to `blender-design-export`, and failures to
`blender-recover`.

On first use, call `blender_connection_status`. If no guarded Harness session is connected, route to
`blender-design-mcp-setup` and call `blender_getting_started`; do not assume that Blender, the trusted
Add-on, or a session exists merely because this Skill was loaded.

After the implementation brief, load only the required domain Skills:

- scene organization and approved imports → `blender-design-scene-assembly`
- mesh/product work → `blender-design-hard-surface`; curves → `blender-design-curves`
- UV/material work → `blender-design-uv-material`; procedural nodes → `blender-design-procedural-modeling`
- rigs → `blender-design-character-rigging`; animation → `blender-design-character-animation`
- camera work → `blender-design-cinematography`; acceptance measurements → `blender-design-quality-validation`
- sculpt, hair, or simulation → `blender-design-sculpt-surface`, `blender-design-hair`, or `blender-design-simulation`
- rendering/compositing → `blender-design-render-compositing`
- shot-list blocking or timing previews, or a white-model reference video for
  downstream video generation → `blender-previs`
- Grease Pencil, tracking, or VSE → `blender-design-grease-pencil`, `blender-design-tracking`, or `blender-design-sequence-editing`
- `job.*` → `blender-design-background-jobs`; add render-compositing for EXPORT, RENDER_STILL, or RENDER_ANIMATION_FRAMES; add sequence-editing for COMPOSE_VIDEO; add simulation for BAKE_POINT_CACHES

For multi-domain or conditional requests, read the maintained [Skill routing reference](references/skill-routing.md).

Inspect before mutation and carry the returned scene revision. Use one transaction per milestone
and fresh camera/front/side/top evidence. Interactive mode waits for milestone review; automatic
mode evaluates the evidence and commits within the already approved task. Deletion, overwrite,
expert Python and external actions retain action-bound authorization. Automatic fresh-file
exports use the approved root, format scope and committed snapshot.

## Input and delivery contract

When the user asks for an end-to-end automated design, offer or honor one
`auto_with_budget` envelope instead of requesting approval at every milestone:
approved output root, requested deliverables, missing-asset policy, optional
downstream budget, and permission for Blender-designed proxies. Complete all
safe milestones automatically, retain fresh evidence internally, and return a
single final artifact inventory. `interactive` remains available for users who
want stage review; `review_only` makes no mutation or export.

Pass the selected mode into the actual launcher or Connector; a conversational promise is not
an active policy. Check `session.status.executionPolicy` before design. Show work in the
foreground window using the Codex panel and registered view/playback commands. Follow
[foreground control and recovery](references/foreground-policy.md) for command arguments,
takeover handling and limits. Respond to the user in their language, including Chinese.

Before designing, turn the request into an implementation brief: scene purpose, required assets,
object count and constraints, scale, environment, camera plan, animation beats, duration, and
target deliverables. Identify every missing reference asset explicitly.

Before promising a production method, query `capability.list` for its domain and follow
`nextOffset` until complete; use `capability.describe` with `{"id":"<registered command>"}`
to check arguments, prerequisites, availability, and evidence. L0 domains have no callable
implementation. L1 is only a basic interface; L2 adds a workflow; L3 requires real-project,
visual, and delivery validation; L4 adds recovery and compatibility. `unknown` availability
means prerequisites still need inspection, not that they passed. Report tool, Skill, and
real-project coverage separately. Expert Python does not fill a supported-domain claim.
If these catalog commands are absent in an older installed build, inspect the legacy
`session.capabilities` and state the evidence gap rather than inventing commands.

If a required asset is missing, ask the user to provide it by default. Only create a substitute
asset when the user explicitly asks Codex to design it; mark that asset as a Blender-designed
proxy rather than a supplied reference. Never silently invent a supplied reference's identity,
motion, appearance, or exact dimensions.

At completion, return a named artifact inventory with absolute paths, formats, checksums,
validation evidence, scene revision, and known deviations from the brief. If the user already
chose the delivery route, honor it without asking again. Otherwise ask whether to finish locally
or hand the validated artifacts to a separately installed downstream-renderer workflow. Export
alone does not authorize upload, login, quotation, submission or payment.

Downstream AI rendering platforms are outside this plugin's responsibility.

## Delivery routes

After the Blender artifact is ready, choose exactly one explicit route:

- `preview_only`: use `blender-design-preview` or the receipt adapter and stop
  with a verified local file.
- `jimeng_web`: use `blender-to-dreamina` against an already enabled
  official uploader in the foreground Connector session; stop at
  `JimengLinkReady`.
- `downstream_seedance`: hand the validated artifact inventory to the
  separately installed `codex-dreamina-3d` workflow. That workflow owns
  approval, paid submission, query-only recovery, and final download.

If intent is ambiguous, describe these three outcomes and ask the user to
choose. Never silently turn a preview export into a web handoff or a paid
generation.

## 快速开始与能力边界说明

什么时候使用？需要判断现有场景该先修材质还是灯光时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “判断现有场景该先修材质还是灯光，先只读检查。”
- “请对照两个版本，列出材质预览和最终渲染的同机位比较的差异。”
- “出现了‘把缺图造成的偏色误判为灯光问题’，先给修复建议，保留原件。”

- **擅长**　核对材质预览和最终渲染的同机位比较，比较版本差异，复查“把缺图造成的偏色误判为灯光问题”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对材质预览和最终渲染的同机位比较，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把缺图造成的偏色误判为灯光问题”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先查贴图引用，再核对灯光强度。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从材质预览和最终渲染的同机位比较开始。
3. **容易误判什么？**　把缺图造成的偏色误判为灯光问题。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先查贴图引用，再核对灯光强度。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
