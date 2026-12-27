---
name: blender-sequence-editing
description: 需要检查序列编辑器中空白区间时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“片段 A 占第 1 到 48 帧，B 从第 51 帧开始，中间黑几帧？” Assemble editable Blender VSE timelines from images, image sequences, scenes, movies, text, and sound, including timing, speed, transitions, audio fades, compositor modifiers, and verified local output. 需要检查序列编辑器中空白区间时使用。
---
> [中文示例 · 片段 A 占第 1 到 48 帧，B 从第 51 帧开始，中间黑几帧？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender sequence editing

Use approved local media and explicit frame, channel, resolution and FPS requirements. Choose IMAGE_SEQUENCE for numbered rendered frames, SCENE for an editable Blender scene, and TEXT for local titles or captions. Place strips on deliberate channels, trim with final frame bounds, and overlap clips only for an intended transition.

Use CROSS, GAMMA_CROSS or WIPE only on overlapping visual strips. SOUND_CROSSFADE is implemented as opposing volume keyframes because Blender 5.2 does not expose it as an Effect Strip. Set speed through a SPEED strip and use a compositor modifier only with an existing CompositorNodeTree group.

Before export, inspect strip names, types, channels and frame ranges. For long or restartable output, render a durable frame sequence and submit COMPOSE_VIDEO. Probe the resulting MP4 for dimensions, frame rate, duration and required audio stream, then reopen the `.blend` to verify editability.

This Skill edits a supplied timeline; it does not create story structure, authorize external publishing or replace a dedicated audio-mixing workflow.

## 什么时候使用（When to Use）

已有素材需要在 Blender VSE 中完成可编辑编排、裁切、速度、转场、标题、音频淡化或本地输出时使用。

## 输入与前置条件（Prerequisites）

- 批准的本地媒体、FPS、分辨率、帧范围、频道规划、时码和音频要求。
- 素材序列必须可枚举；重叠仅用于明确转场，输出目录需授权。

## 执行流程（Workflow）

Step 1. 探测媒体属性并建立时间线基准，不混用不明 FPS。
Step 2. 按类型创建 strip，设置开始/结束帧和频道，避免无意覆盖。
Step 3. 配置 speed、视觉转场、文本和音频关键帧；检查实际重叠区间。
Step 4. 检查 strip 清单与时间线，再生成持久帧序列或提交视频合成作业。
Step 5. 探测输出并重开 `.blend` 验证可编辑性。

## 验证与交付证据（Validation）

提供 strip 名称、类型、频道、帧范围、速度/转场参数、音频流以及输出尺寸、FPS、时长和重开结果。

## Rules 与能力边界（不适用场景）

只编辑已提供时间线，不创作故事结构、不授权外部发布，也不替代专业混音或版权审核。

## Gotchas（常见问题与恢复）

- 音画不同步：核对源 FPS、采样率和裁切边界。
- 转场无效：确认视觉 strip 真正重叠且类型受支持。
- 输出缺音轨：检查 SOUND strip、音量关键帧与媒体探测结果。

## 快速开始与能力边界说明

什么时候使用？需要检查序列编辑器中空白区间时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查序列编辑器中空白区间，先只读检查。”
- “请对照两个版本，列出条带通道、静音状态和时间范围的差异。”
- “出现了‘上层空条带遮住下方素材’，先给修复建议，保留原件。”

- **擅长**　核对条带通道、静音状态和时间范围，比较版本差异，复查“上层空条带遮住下方素材”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对条带通道、静音状态和时间范围，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“上层空条带遮住下方素材”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先逐通道核查实际覆盖。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从条带通道、静音状态和时间范围开始。
3. **容易误判什么？**　上层空条带遮住下方素材。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　逐通道核查实际覆盖。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
