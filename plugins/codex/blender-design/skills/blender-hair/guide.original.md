---
name: blender-hair
description: 需要检查发丝根部是否穿透头皮时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“转头后刘海冒进头皮，正面看不出来。” Create and inspect native Blender Hair Curves from explicit surface-local strand points, radii, and bound source surfaces. 需要检查发丝根部是否穿透头皮时使用。
---
> [中文示例 · 转头后刘海冒进头皮，正面看不出来。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender Hair Curves

Use only native `CURVES` hair objects; do not describe ordinary Curve splines as hair. Require a named mesh surface and strand point arrays in that surface's local coordinate space.

Create the strands with explicit radius, then inspect strand count, point count and surface binding. Review root placement and silhouette from the intended camera before delivery.

The current interface covers authored guide strands, not grooming brushes, interpolation node assets or production hair shading. Use manual takeover or a separately registered capability when those are required.

## 什么时候使用（When to Use）

需要基于网格表面的原生 Hair Curves 引导束，并要求根部绑定和可编辑 strand 数据时使用。

## 输入与前置条件（Prerequisites）

- 指定表面网格、局部坐标 strand 点、半径、数量和期望轮廓。
- 确认对象确为原生 `CURVES` hair，而非普通 Curve spline。

## 执行流程（Workflow）

Step 1. 检查表面对象、变换和局部坐标系。
Step 2. 按根到梢顺序创建 strand 点，设置半径并绑定表面。
Step 3. 检查根部位置、点数、strand 数和异常长度。
Step 4. 从编辑视图及交付相机审阅轮廓，保存重开验证绑定。

## 验证与交付证据（Validation）

提供对象类型、源表面、strand/点计数、根部距离、半径范围和相机预览；重开后复核相同数据。

## Rules 与能力边界（不适用场景）

不覆盖 grooming brush、插值节点资产、动力学或生产级毛发着色，不把普通曲线描述为 Hair Curves。

## Gotchas（常见问题与恢复）

- 根部漂浮：核对局部坐标与表面变换。
- 毛束方向反转：调整点序而非旋转整个对象掩盖。
- 轮廓稀疏：先确认需求是否需要插值能力，不擅自复制大量引导束。

## 快速开始与能力边界说明

什么时候使用？需要检查发丝根部是否穿透头皮时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查发丝根部是否穿透头皮，先只读检查。”
- “请对照两个版本，列出发根位置、表面绑定与梳理方向的差异。”
- “出现了‘重新拓扑后绑定错位’，先给修复建议，保留原件。”

- **擅长**　核对发根位置、表面绑定与梳理方向，比较版本差异，复查“重新拓扑后绑定错位”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对发根位置、表面绑定与梳理方向，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“重新拓扑后绑定错位”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对照原网格和当前表面关联。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从发根位置、表面绑定与梳理方向开始。
3. **容易误判什么？**　重新拓扑后绑定错位。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对照原网格和当前表面关联。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
