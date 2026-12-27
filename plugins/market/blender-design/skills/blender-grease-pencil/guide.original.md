---
name: blender-grease-pencil
description: 需要检查笔触动画中漏掉的帧时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“第 6 帧的线条到第 9 帧都没变，是漏画了吗？” Create editable Blender Grease Pencil layers, materials, frame drawings, and mixed 2D/3D scenes with structured stroke data. 需要检查笔触动画中漏掉的帧时使用。
---
> [中文示例 · 第 6 帧的线条到第 9 帧都没变，是漏画了吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Grease Pencil

Create named layers and Grease Pencil materials before strokes. Add points in object-local 3D coordinates with explicit radius, opacity, frame and cyclic state. Keep line art, guides and fills on separate layers when they have different editing or animation needs.

Inspect frame/stroke/point counts and material indices, then review the drawing from the delivery camera and at edit-friendly views. Save and reopen to prove the strokes remain editable. The current interface creates stroke frames and materials; advanced modifiers and hand-drawn brush dynamics require a later explicit capability or manual takeover.

## 什么时候使用（When to Use）

需要可编辑的 Grease Pencil 图层、分镜线稿、注释、逐帧绘制或 2D/3D 混合元素时使用。

## 输入与前置条件（Prerequisites）

- 明确坐标空间、图层、帧号、材质、点序列、半径、透明度和闭合状态。
- 区分线稿、辅助线与填充；确认交付相机和时间线范围。

## 执行流程（Workflow）

Step 1. 创建命名对象、图层与材质，并固定对象变换。
Step 2. 按帧写入结构化 stroke 和点，不把屏幕坐标冒充局部 3D 坐标。
Step 3. 检查材质索引、点序和闭合状态，再从编辑视图修正几何。
Step 4. 从交付相机审阅遮挡与线宽，保存重开验证可编辑性。

## 验证与交付证据（Validation）

报告图层、帧、stroke、点和材质索引计数，提供交付相机预览以及保存重开后的同项检查。

## Rules 与能力边界（不适用场景）

不声称支持高级 modifier、手绘笔刷动力学或完整传统动画工具链；缺少能力时交由人工接管。

## Gotchas（常见问题与恢复）

- 笔画不可见：检查帧号、图层可见性、材质和相机裁剪。
- 线条跳跃：复核点顺序与坐标空间。
- 重开丢失：停止交付并保留原始 stroke 数据用于重建。

## 快速开始与能力边界说明

什么时候使用？需要检查笔触动画中漏掉的帧时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查笔触动画中漏掉的帧，先只读检查。”
- “请对照两个版本，列出绘制层、关键帧和显示时段的差异。”
- “出现了‘被隐藏图层误判为丢帧’，先给修复建议，保留原件。”

- **擅长**　核对绘制层、关键帧和显示时段，比较版本差异，复查“被隐藏图层误判为丢帧”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对绘制层、关键帧和显示时段，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“被隐藏图层误判为丢帧”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先检查图层状态和时间范围。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从绘制层、关键帧和显示时段开始。
3. **容易误判什么？**　被隐藏图层误判为丢帧。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　检查图层状态和时间范围。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
