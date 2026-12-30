---
name: blender-design
description: 需要为展台检查建模比例和预览机位时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“做一个可继续编辑的香水瓶，先交哪版？” Turn a user's idea into a Blender scene through milestone-based modeling, materials, lighting, camera, and animation commands. 需要为展台检查建模比例和预览机位时使用。
---
> [中文示例 · 做一个可继续编辑的香水瓶，先交哪版？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender Design Workflow

For each specialist decision, use `blender_skill_guide` with one relevant topic from the
plugin's `config/upstream-skill-routing.json`. Apply the advice within registered capabilities.
Treat example scripts as reference only. For guidance without scene access, follow
`blender-use` from this plugin (install via `codex plugin add blender-design@full-aigc-plugins`).

Inspect, then create an implementation brief before mutation: requested assets, supplied
references, missing references, scene constraints, camera route, animation beats, duration, and
required exports. If a required reference is missing, ask the user for it by default. Create a
Blender-designed proxy only when the user explicitly requests design of the missing asset, and
record its assumptions and deviations in the delivery receipt.

For an `auto_with_budget` request, execute the approved brief through every safe milestone
without asking after each preview. Capture the same previews and validation evidence, but present
them together with the final artifact inventory. Stop only for a forbidden missing asset, path
escape, deletion/overwrite, expert Python or failed validation requiring recovery. Remote budget
enforcement is owned by the downstream plugin.

Translate the approved brief into named components, then complete Scene Structure, Modeling,
Materials, Lighting and Camera, Animation, and Final Preview milestones. Use one transaction per
milestone and `expectedSceneRevision` on every mutation.

Delegate each milestone to the precise domain Skill advertised by `capability.describe`; do not
keep advanced animation, cinematography, quality validation, background jobs, or simulation under
this general workflow. Multi-domain recipes may load multiple Skills declared by the capability.

Prefer registered commands over expert Python. Read `session.status` and show the actual scene
in the foreground before work. Update `session.set_progress` with an honest stage and optional
progress fraction; report actual objects changed, not a synthetic completion percentage.
Default cadence is plan-first autonomy. Before mutating the scene, present an overall plan
(structure, milestone order, deliverable formats, output location) and get ONE confirmation;
unless the user opts into interactive review, then run milestones end to end in
auto_with_budget mode: after each milestone generate fresh previews, assess them against the
approved brief, and commit without another prompt. Only irreversible operations (delete,
overwrite, expert Python, path escape, budget exceeded) interrupt for approval.
On failure recover the transaction only if the user has not taken over. Command success alone is not
design acceptance. Before final export, verify all brief constraints that are observable in the
scene and preview: object count and uniqueness, animation beat order, frame range, camera route,
and required deliverable formats. Return the artifact inventory and explicitly ask whether the
user wants to finish locally or hand off only when that choice was not already made.
Downstream AI rendering is outside this Skill.

Follow the foreground control and recovery rules in `blender-use`.
On `SESSION_PAUSED`, stop design commands. Only a user resume permits continuation; then inspect
again and begin a new transaction. Never roll back the pre-takeover transaction over user edits.

## 快速开始与能力边界说明

什么时候使用？需要为展台检查建模比例和预览机位时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “为展台检查建模比例和预览机位，先只读检查。”
- “请对照两个版本，列出场景单位、物体尺寸与相机视野的差异。”
- “出现了‘把屏幕比例当实际尺寸’，先给修复建议，保留原件。”

- **擅长**　核对场景单位、物体尺寸与相机视野，比较版本差异，复查“把屏幕比例当实际尺寸”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对场景单位、物体尺寸与相机视野，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把屏幕比例当实际尺寸”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先读回包围盒并标注单位。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从场景单位、物体尺寸与相机视野开始。
3. **容易误判什么？**　把屏幕比例当实际尺寸。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　读回包围盒并标注单位。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
