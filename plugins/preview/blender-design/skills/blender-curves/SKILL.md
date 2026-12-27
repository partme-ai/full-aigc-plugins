---
name: blender-curves
description: 需要查找挤出曲线的扭转位置时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“线缆过弯时突然翻面，截面没有变。” Build editable Blender paths, profiles, cables, rails, or curve-driven props using registered curve commands. 需要查找挤出曲线的扭转位置时使用。
---
> [中文示例 · 线缆过弯时突然翻面，截面没有变。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Curve modeling

Choose POLY for deliberate straight segments and BEZIER for smooth paths. Supply control points in scene units, choose handle behavior explicitly, then set bevel depth, bevel resolution, and path resolution according to the intended silhouette and preview distance.

Keep curves editable until downstream mesh-only work requires `curve.to_mesh`. After conversion, treat the result as a new mesh topology and run mesh inspection. Verify control-point order, cyclic state, profile thickness, sampling smoothness and endpoint placement. The current interface supports one spline per created curve and a round bevel profile; use a disclosed fallback when custom profiles or multiple splines are required.

## 什么时候使用（When to Use）

需要路径、线缆、轨道、管线或曲线驱动道具，并希望保留控制点和参数化厚度时使用。必须布尔或雕刻时再转网格。

## 输入与前置条件（Prerequisites）

- 明确用途、坐标系、单位、控制点顺序、闭合状态和目标粗细。
- 平滑路径选择 BEZIER 并指定 handle；折线路径选择 POLY。

## 执行流程（Workflow）

Step 1. 检查比例和端点对象，按预期方向组织控制点。
Step 2. 创建 spline，设置 cyclic、handle、resolution 和 bevel 参数。
Step 3. 从近景及交付镜头检查曲率、端点、拐角和粗细。
Step 4. 仅在下游网格操作必需时转换，并将结果登记为新拓扑版本。

## 验证与交付证据（Validation）

报告控制点、spline 类型、闭合状态、分辨率、bevel 参数、端点位置和预览。转网格后补充顶点/边/面、法线与退化几何检查。

## Rules 与能力边界（不适用场景）

当前只验证单 spline 和圆形 bevel；自定义 profile、多 spline 或复杂节点路径需另行能力。不得把网格冒充仍可编辑曲线。

## Gotchas（常见问题与恢复）

- 曲线扭结：检查点顺序、handle 和 tilt，而不是只提高分辨率。
- 粗细异常：核对对象 scale 与每点 radius。
- 转换后需改路径：从保留的源曲线或快照恢复。

## 快速开始与能力边界说明

什么时候使用？需要查找挤出曲线的扭转位置时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “查找挤出曲线的扭转位置，先只读检查。”
- “请对照两个版本，列出控制点、倾斜角与法线方向的差异。”
- “出现了‘相邻截面突然翻转’，先给修复建议，保留原件。”

- **擅长**　核对控制点、倾斜角与法线方向，比较版本差异，复查“相邻截面突然翻转”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对控制点、倾斜角与法线方向，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“相邻截面突然翻转”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先逐段核对控制点方向。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从控制点、倾斜角与法线方向开始。
3. **容易误判什么？**　相邻截面突然翻转。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　逐段核对控制点方向。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
