---
name: blender-tracking
description: 需要查找相机解算误差突增的帧时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“解算从第 42 帧开始突然跳动，先看哪里？” Load approved footage, create normalized Blender tracking markers, solve a foreground camera, set up the scene, and validate reprojection error. 需要查找相机解算误差突增的帧时使用。
---
> [中文示例 · 解算从第 42 帧开始突然跳动，先看哪里？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender motion tracking

Load clips only from approved asset roots. Add named tracks with normalized coordinates and explicit frames. Confirm enough common tracks and meaningful parallax before solving.

Camera solve and scene setup require a foreground CLIP_EDITOR. Accept a solve only after inspecting bundle count and measured reprojection error against the task threshold; operator success alone is insufficient.

Preserve the original footage path and solved `.blend` receipt. Tracking does not imply masking or editing; combine with render-compositing or sequence-editing only when the task requests those outcomes.

## 什么时候使用（When to Use）

批准的实拍素材需要创建跟踪点、求解相机、建立场景并以重投影误差验收时使用。

## 输入与前置条件（Prerequisites）

- 本地批准素材、镜头信息、帧范围、marker 名称/坐标和误差阈值。
- 确认有足够共同 tracks、视差与前台 CLIP_EDITOR。

## 执行流程（Workflow）

Step 1. 从批准根目录加载 clip，记录原始路径和媒体属性。
Step 2. 以归一化坐标和明确帧添加命名 tracks，检查持续可见性。
Step 3. 在 CLIP_EDITOR 前台执行相机求解和场景设置。
Step 4. 检查 bundle 数、覆盖区间、重投影误差和异常 tracks。
Step 5. 保存 solved `.blend`，重开并复核相机与素材绑定。

## 验证与交付证据（Validation）

提供素材哈希、tracks/bundles 数、帧覆盖、平均/最大重投影误差、阈值、相机参数和重开收据。

## Rules 与能力边界（不适用场景）

operator 成功不等于求解合格；跟踪不包含 masking、剪辑或合成，缺少视差时不得伪造稳定求解。

## Gotchas（常见问题与恢复）

- 误差过高：剔除异常 track、确认镜头参数后重新求解。
- 求解不稳定：检查共同 track 数和视差，必要时标记无法验证。
- 素材路径丢失：保留 provenance，等待重新授权路径。

## 快速开始与能力边界说明

什么时候使用？需要查找相机解算误差突增的帧时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “查找相机解算误差突增的帧，先只读检查。”
- “请对照两个版本，列出跟踪点覆盖与逐帧残差的差异。”
- “出现了‘移动前景被当作固定参照’，先给修复建议，保留原件。”

- **擅长**　核对跟踪点覆盖与逐帧残差，比较版本差异，复查“移动前景被当作固定参照”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对跟踪点覆盖与逐帧残差，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“移动前景被当作固定参照”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先按运动归属区分跟踪点。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从跟踪点覆盖与逐帧残差开始。
3. **容易误判什么？**　移动前景被当作固定参照。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先按运动归属区分跟踪点。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
