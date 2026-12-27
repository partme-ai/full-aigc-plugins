---
name: blender-character-animation
description: 需要核对步行动画的脚底接触时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“脚在第 8 到 12 帧应该踩稳，鞋底却往后滑。” Animate a registered Blender character rig and a single interactive prop with editable timing, IK controls, constraints, and continuity checks. 需要核对步行动画的脚底接触时使用。
---
> [中文示例 · 脚在第 8 到 12 帧应该踩稳，鞋底却往后滑。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Character and prop animation

Work from named action beats and frame intervals. Pose controls or bones, key only intended channels, and retain editable constraints. For grip/release/catch, use one prop object: keep grip influence at one before release, zero through a visible free-flight interval, and restore it only after the prop reaches the catch pose.

Inspect the release distance and duration, catch position/rotation discontinuity, planted foot drift, limb-length preservation and floor proxies. A passing numeric check is necessary but not sufficient: also review silhouette, balance, contact readability and camera composition.

Use `blender-quality-validation` for measurements and `blender-cinematography` when
the task includes camera paths, focus or handheld behavior. Keep those acceptance decisions
separate from pose authoring.

When timing changes, move the release/apex/catch parameters or keyframes without rebuilding unrelated animation. Do not add skin detail, effects, sound or downstream rendering to a white-model task unless separately requested and supported.

## 什么时候使用（When to Use）

为已登记角色骨架制作姿态、动作节拍、IK/FK 控制或单个道具交互时使用。缺少可验证骨架或权重时先交给 `blender-character-rigging`。

## 输入与前置条件（Prerequisites）

- 明确 Action、帧率、帧区间、动作节拍、接触点和交付相机。
- 指定可动画控制器、道具约束及允许修改的通道，并保存初始姿态。

## 执行流程（Workflow）

Step 1. 把动作拆成准备、主要动作、缓冲与结束姿态并分配帧区间。
Step 2. 先建立重心、脚底接触和轮廓，再处理手臂、视线与次级动作。
Step 3. 仅给目标通道插帧；抓取、释放和接住使用同一道具及约束影响值。
Step 4. 检查关键姿态与完整播放，在不重建无关动画的前提下调整节拍。

## 验证与交付证据（Validation）

提交关键帧、约束曲线、脚底漂移、肢体长度、道具交接连续性及首中末预览。数值通过后仍需检查轮廓、平衡与接触可读性。

## Rules 与能力边界（不适用场景）

不创建新骨架，不承担权重修复、毛发布料模拟、声音或最终渲染；没有表演意图时不自行添加复杂次级动作。

## Gotchas（常见问题与恢复）

- IK 翻转：检查 pole、链长和旋转轴，不用多余关键帧掩盖。
- 脚底滑动：锁定接触区间并复测世界坐标。
- 道具跳变：比较切换前后世界矩阵并修正约束反矩阵。

## 快速开始与能力边界说明

什么时候使用？需要核对步行动画的脚底接触时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对步行动画的脚底接触，先只读检查。”
- “请对照两个版本，列出脚掌落地帧和骨盆位移的差异。”
- “出现了‘脚掌固定期仍向前滑动’，先给修复建议，保留原件。”

- **擅长**　核对脚掌落地帧和骨盆位移，比较版本差异，复查“脚掌固定期仍向前滑动”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对脚掌落地帧和骨盆位移，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“脚掌固定期仍向前滑动”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先逐帧比较脚掌的世界坐标。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从脚掌落地帧和骨盆位移开始。
3. **容易误判什么？**　脚掌固定期仍向前滑动。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　逐帧比较脚掌的世界坐标。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
