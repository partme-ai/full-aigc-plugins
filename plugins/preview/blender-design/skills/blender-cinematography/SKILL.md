---
name: blender-cinematography
description: 需要复核镜头运动是否越过轴线时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“两人对谈切到反打后，两人突然都朝右看。” Design and validate Blender cameras, lenses, subject aiming, path motion, focus, framing, and controlled handheld response. 需要复核镜头运动是否越过轴线时使用。
---
> [中文示例 · 两人对谈切到反打后，两人突然都朝右看。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender cinematography

Use for camera creation, lens choice, composition, path following, focus and handheld motion. Obtain the subject list, intended shot size, frame range and movement beats before changing the camera.

Create or select one delivery camera, aim it at an explicit point or object, then add path and handheld behavior only when required. Handheld noise must remain parameterized and visually subordinate to readable subject motion.

Run `validation.camera_visibility` over the specified frames and inspect camera plus orthographic previews. Report missed objects and frame ranges rather than claiming that a constraint or keyframe guarantees good composition. Camera work does not authorize rendering, export or downstream generation.

## 什么时候使用（When to Use）

任务涉及镜头创建、焦段、构图、运镜、景深、跟焦或可控手持效果时使用。只需审阅截图时使用 `blender-preview`。

## 输入与前置条件（Prerequisites）

- 明确主体、镜头尺寸、画幅、分辨率、帧率、区间和运动节拍。
- 指定不可遮挡对象、允许裁切范围、焦点对象和相机移动限制。

## 执行流程（Workflow）

Step 1. 检查现有相机、主体包围盒和时间线，选定唯一交付相机。
Step 2. 先确定焦段、位置和瞄准点，再配置路径、景深和手持参数。
Step 3. 在关键帧和区间采样点检查可见性、屏幕占比、地平线与运动连续性。
Step 4. 捕获相机与正交视图，记录失败帧和调整理由。

## 验证与交付证据（Validation）

提供相机名、焦段、画幅、关键帧、约束、焦点距离，以及 `validation.camera_visibility` 的对象和失败帧；视觉验收覆盖首中末及运动极值帧。

## Rules 与能力边界（不适用场景）

不授权渲染、导出或外部生成。可见性检查不能证明审美构图，约束成功也不能证明镜头没有遮挡或晕动风险。

## Gotchas（常见问题与恢复）

- 主体出框：定位失败帧后调整路径或焦段。
- 路径翻转：检查 forward/up 轴和曲线方向。
- 景深漂移：核对焦点对象、单位比例和无意动画通道。

## 快速开始与能力边界说明

什么时候使用？需要复核镜头运动是否越过轴线时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “复核镜头运动是否越过轴线，先只读检查。”
- “请对照两个版本，列出相机轨迹和主角视线的差异。”
- “出现了‘过轴导致人物方向突变’，先给修复建议，保留原件。”

- **擅长**　核对相机轨迹和主角视线，比较版本差异，复查“过轴导致人物方向突变”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对相机轨迹和主角视线，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“过轴导致人物方向突变”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先标记过轴位置并比对前后构图。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从相机轨迹和主角视线开始。
3. **容易误判什么？**　过轴导致人物方向突变。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　标记过轴位置并比对前后构图。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
