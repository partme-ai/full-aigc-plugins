---
name: blender-retopology
description: 需要核对重拓扑后的关节边流时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“膝盖低模弯到直角就塌，怎么验边流？” Set up, project, transfer data layers for, and validate editable retopology surfaces against source meshes using registered retopo commands. 需要核对重拓扑后的关节边流时使用。
---
> [中文示例 · 膝盖低模弯到直角就塌，怎么验边流？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Editable retopology

Use `retopo.setup_surface` to create a real, editable mesh surface from a source object. The result is ordinary mesh data with no modifier stack dependency — vertex and face data can be edited directly in Blender's standard mesh tools.

Use `retopo.project` to snap retopo vertices onto the source mesh surface via nearest-point projection. The projection writes directly to vertex coordinates; no Shrinkwrap modifier is applied. Use `retopo.transfer_layers` to copy vertex groups and color attributes from source to target by nearest-vertex mapping.

Use `retopo.validate` to check topology quality against `maxDeviation` and `maxPoleValence` thresholds. When thresholds are exceeded, the result enters a 'handover' state with an explicit `handover: true` flag and descriptive issues — this means human editing is required, not that the automatic result is acceptable.

**Honesty about automatic results.** Voxel remesh and Quadriflow produce automatic topology. These are not professional hand-retopology and must not be described or presented as such. Any result from `retopo.setup_surface` + `retopo.project` is a starting point that requires human review and editing for production use.

**Save/reopen preservation.** Mesh data created by retopo commands is standard Blender mesh data. It survives save/reopen cycles including vertex groups, color attributes, and vertex positions. Validate after reopening to confirm data integrity.

## 什么时候使用（When to Use）

高密度源网格需要可编辑低模起点、表面投射、数据层传递与阈值验收时使用。

## 输入与前置条件（Prerequisites）

- 指定源网格、目标面数或密度、最大偏差、最大极点 valence 和需传递的数据层。
- 明确自动结果只是起点，生产角色拓扑仍需人工编辑与审核。

## 执行流程（Workflow）

Step 1. 检查源网格变换、法线与拓扑，创建独立可编辑目标表面。
Step 2. 投射目标顶点到源表面并记录实际偏差。
Step 3. 按最近顶点传递已声明顶点组和颜色属性。
Step 4. 运行阈值验证；超限时设置 handover，而不是伪造通过。
Step 5. 保存重开并复核顶点、面、数据层和位置完整性。

## 验证与交付证据（Validation）

报告源/目标对象、顶点面数、最大/平均偏差、极点统计、传递层、handover 状态和重开结果。

## Rules 与能力边界（不适用场景）

Voxel Remesh 与 Quadriflow 不是专业手工 retopo；投射结果不自动满足变形流线、UV 或生产质量。

## Gotchas（常见问题与恢复）

- 偏差超限：定位区域并交由人工编辑，不反复自动重拓扑碰运气。
- 数据层缺失：核对源层名称与映射范围。
- 重开不一致：停止交付并从保存前快照复查序列。

## 快速开始与能力边界说明

什么时候使用？需要核对重拓扑后的关节边流时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对重拓扑后的关节边流，先只读检查。”
- “请对照两个版本，列出边环走向与弯曲后的表面的差异。”
- “出现了‘只以减少面数评判质量’，先给修复建议，保留原件。”

- **擅长**　核对边环走向与弯曲后的表面，比较版本差异，复查“只以减少面数评判质量”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对边环走向与弯曲后的表面，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只以减少面数评判质量”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先比较关节变形和轮廓误差。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从边环走向与弯曲后的表面开始。
3. **容易误判什么？**　只以减少面数评判质量。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　比较关节变形和轮廓误差。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
