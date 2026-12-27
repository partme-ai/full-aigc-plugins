---
name: blender-sculpt-surface
description: 需要比较雕刻细节在低分辨率层的保留情况时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“高层级雕刻有细纹，回到低层级就不见了。” Create and refine Blender surface detail with topology-bound masks, displacement, foreground sculpt strokes, voxel remesh, Multires, and cleanup modifiers. 需要比较雕刻细节在低分辨率层的保留情况时使用。
---
> [中文示例 · 高层级雕刻有细纹，回到低层级就不见了。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Sculpt and surface detail

Use topology-bound selections for masks and deterministic displacement. `sculpt.brush_stroke` requires a foreground VIEW_3D and an active compatible sculpt brush; use it for reproducible strokes, then inspect the actual vertex change.

Record that voxel remesh invalidates old element selections. Keep Multires levels bounded and editable. Decimate/Shrinkwrap cleanup may prepare a proxy but is not production character retopology.

For artistic refinement beyond structured strokes, pause for user takeover, then re-inspect and start a new transaction before continuing. Report topology changes, modifier state and known loss of detail.

## 什么时候使用（When to Use）

需要拓扑绑定遮罩、确定性位移、结构化雕刻笔触、Voxel Remesh、Multires 或表面清理时使用。

## 输入与前置条件（Prerequisites）

- 指定目标对象、拓扑版本、选择/遮罩、笔刷、强度、对称、细节尺度和允许的拓扑变化。
- 前台 sculpt stroke 必须有 VIEW_3D 与兼容活动笔刷。

## 执行流程（Workflow）

Step 1. 检查对象 scale、拓扑和活动模式，绑定选择到当前拓扑版本。
Step 2. 先执行可重复位移或结构化 stroke，并测量实际顶点变化。
Step 3. 仅在批准后进行 voxel remesh 或 Multires，随后废弃旧元素选择。
Step 4. 检查轮廓、细节损失、modifier 状态和后续 retopo 需求。
Step 5. 艺术性自由雕刻时暂停给用户接管，恢复后重新检查并新建事务。

## 验证与交付证据（Validation）

报告前后顶点统计、拓扑版本、stroke 参数、实际位移、remesh/Multires 状态、预览和已知细节损失。

## Rules 与能力边界（不适用场景）

清理 modifier 只能准备代理，不等于生产级角色 retopo；用户接管后不得回滚覆盖人工编辑。

## Gotchas（常见问题与恢复）

- 选择失效：拓扑改变后重新查询，不复用旧索引。
- 细节丢失：从事务快照恢复并调整 voxel size 或层级。
- Stroke 无变化：检查模式、活动笔刷、遮罩和可见几何。

## 快速开始与能力边界说明

什么时候使用？需要比较雕刻细节在低分辨率层的保留情况时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “比较雕刻细节在低分辨率层的保留情况，先只读检查。”
- “请对照两个版本，列出细分级别和同光源细节图的差异。”
- “出现了‘平滑操作抹掉特征线’，先给修复建议，保留原件。”

- **擅长**　核对细分级别和同光源细节图，比较版本差异，复查“平滑操作抹掉特征线”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对细分级别和同光源细节图，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“平滑操作抹掉特征线”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对照高低级别与原始轮廓。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从细分级别和同光源细节图开始。
3. **容易误判什么？**　平滑操作抹掉特征线。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对照高低级别与原始轮廓。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
