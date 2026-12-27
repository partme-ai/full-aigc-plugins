---
name: blender-inspect
description: 需要列出当前场景的隐藏依赖时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“模型没有贴图却在我电脑上显示正常，怎么查？” Inspect an active Blender scene read-only before Codex designs, modifies, previews, or exports it. 例如需要列出当前场景的隐藏依赖时，核对集合层级、可见性和外部资源，排查“只统计视口可见对象”。
---
> [中文示例 · 模型没有贴图却在我电脑上显示正常，怎么查？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender Scene Inspection

Send `scene.inspect` to the active Harness session. Report object names and types, collections,
active camera, frame range, materials, lights, missing assets, warnings, and `sceneRevision`.

Do not use mutating operators during inspection. If Blender changed outside Codex, re-inspect
instead of guessing and use the new revision for subsequent commands.

## 什么时候使用（When to Use）

任何设计、修改、预览、恢复或导出开始前，以及检测到外部修改、修订冲突或未知场景状态时使用。

## 输入与前置条件（Prerequisites）

- 可发现且已授权的 Harness 会话；检查行为必须只读。
- 明确本次关注范围，例如对象、集合、相机、材质、帧范围或缺失素材。

## 执行流程（Workflow）

Step 1. 读取会话状态和当前 `sceneRevision`。
Step 2. 调用 `scene.inspect`，收集对象、集合、相机、材质、灯光、时间线和警告。
Step 3. 对任务相关对象做聚焦检查，不执行任何修复或选择变更。
Step 4. 输出事实、未知项和建议的下一领域技能，并绑定本次修订号。

## 验证与交付证据（Validation）

保留检查时间、会话 ID、场景修订、对象统计、活动相机、帧区间、缺失素材和警告。后续命令必须引用同一或更新后的修订号。

## Rules 与能力边界（不适用场景）

检查不修改场景、不推断隐藏意图，也不把对象存在等同于质量通过。发现问题只报告，除非用户另行授权修复。

## Gotchas（常见问题与恢复）

- 修订号变化：丢弃旧假设并重新检查。
- 会话不可达：转到 `blender-mcp-setup`，不得伪造清单。
- 输出过大：按任务对象聚焦，但保留全局警告和修订证据。

## 快速开始与能力边界说明

什么时候使用？需要列出当前场景的隐藏依赖时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “列出当前场景的隐藏依赖，先只读检查。”
- “请对照两个版本，列出集合层级、可见性和外部资源的差异。”
- “出现了‘只统计视口可见对象’，先给修复建议，保留原件。”

- **擅长**　核对集合层级、可见性和外部资源，比较版本差异，复查“只统计视口可见对象”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对集合层级、可见性和外部资源，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只统计视口可见对象”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先分别检查渲染和视口开关。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从集合层级、可见性和外部资源开始。
3. **容易误判什么？**　只统计视口可见对象。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　分别检查渲染和视口开关。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
