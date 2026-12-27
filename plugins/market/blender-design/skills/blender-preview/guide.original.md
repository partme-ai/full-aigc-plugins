---
name: blender-preview
description: 需要复核预览是否来自当前相机时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“看起来还是昨天那张预览，怎么确认新机位生效？” Capture fresh camera, front, side, and top Blender previews for milestone review or visual diagnosis. 需要复核预览是否来自当前相机时使用。
---
> [中文示例 · 看起来还是昨天那张预览，怎么确认新机位生效？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender Milestone Preview

Call `preview.capture` for the current revision and snapshot. Require camera/front/side/top PNGs;
animation also needs first/middle/last frames. Verify file existence and SHA-256 before display.

Never reuse images from an older revision. Describe visible strengths and defects, and bind user
approval to the exact `sceneRevision + snapshotId`.

## 什么时候使用（When to Use）

每个建模、材质、灯光、镜头或动画里程碑需要视觉审阅，或需要定位构图与几何缺陷时使用。

## 输入与前置条件（Prerequisites）

- 当前 `sceneRevision + snapshotId`、交付相机和批准的预览输出目录。
- 明确所需视角、分辨率、帧号和审阅重点；动画至少包含首中末帧。

## 执行流程（Workflow）

Step 1. 核对修订与快照仍是当前状态。
Step 2. 捕获相机、前、侧、顶视图，动画补充关键帧。
Step 3. 校验文件存在、大小和 SHA-256，再按视角展示。
Step 4. 描述可见优点、缺陷和遮挡，将确认绑定到该修订与快照。

## 验证与交付证据（Validation）

提供每张 PNG 的视角、帧号、修订、快照、路径、尺寸和哈希；不得复用旧修订图片。

## Rules 与能力边界（不适用场景）

预览是视觉证据而非最终渲染、几何测量或格式交付；不根据单视角断言所有面均正确。

## Gotchas（常见问题与恢复）

- 图片为空或全黑：检查相机裁剪、灯光和对象可见性后重捕获。
- 修订已变化：废弃旧图并生成新预览。
- 视角遮挡：补充局部或正交视图，不用文字猜测隐藏结构。

## 快速开始与能力边界说明

什么时候使用？需要复核预览是否来自当前相机时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “复核预览是否来自当前相机，先只读检查。”
- “请对照两个版本，列出相机名称、预览帧和分辨率的差异。”
- “出现了‘误将透视视口当成最终机位’，先给修复建议，保留原件。”

- **擅长**　核对相机名称、预览帧和分辨率，比较版本差异，复查“误将透视视口当成最终机位”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对相机名称、预览帧和分辨率，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“误将透视视口当成最终机位”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对活动相机与画幅边界。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从相机名称、预览帧和分辨率开始。
3. **容易误判什么？**　误将透视视口当成最终机位。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　核对活动相机与画幅边界。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
