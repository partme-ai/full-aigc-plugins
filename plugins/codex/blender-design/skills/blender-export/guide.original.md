---
name: blender-export
description: 需要核对导出模型的轴向和比例时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“导出后模型横倒了，尺寸还大了一百倍。” Export an approved Blender snapshot to verified model, image, video, EXR, USD, or Alembic artifacts using compatible receipt contracts. 需要核对导出模型的轴向和比例时使用。
---
> [中文示例 · 导出后模型横倒了，尺寸还大了一百倍。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender Export

Export only from the approved `sceneRevision + snapshotId` and under an approved output root.
Existing files require action-bound overwrite authorization.

In `auto_with_budget`, `export.file` may write a new file in an allowed format under the
session's approved root, using the current committed snapshot, without another user prompt.
`review_only` rejects export even with a claim. Following user takeover, inspect again and create
a new transaction/snapshot; old approvals must not be reused.

Call `export.file`; verify existence, non-zero size, SHA-256, format, and receipt schema. Model
formats require isolated re-import validation; images and MP4 require media probing. Distinguish
local export success from any downstream rendering system.

Use `export.extended` for EXR, USD/USDC and Alembic and preserve its receiptVersion 2.0.0 instead
of rewriting it as the legacy receipt. For a long EXPORT or RENDER_STILL, use
`blender-background-jobs`; `export.file` itself remains synchronous. Do not promise that
pause interrupts an already-running synchronous export.

## 什么时候使用（When to Use）

批准的 Blender 快照需要生成模型、图片、视频、EXR、USD 或 Alembic 本地产物时使用。场景仍在修改或仅需预览时不要导出。

## 输入与前置条件（Prerequisites）

- 精确的 `sceneRevision + snapshotId`、格式、文件名、输出根目录和覆盖授权。
- 确认格式能力、依赖打包策略、坐标/单位要求及下游兼容目标。

## 执行流程（Workflow）

Step 1. 检查快照仍是批准版本，解析并校验规范化输出路径。
Step 2. 按格式选择同步导出、扩展导出或后台作业，禁止静默降级格式。
Step 3. 写入临时目标后完成格式校验，再原子交付到最终路径。
Step 4. 对模型隔离重导入，对媒体做探测，对 `.blend` 做独立目录重开。
Step 5. 生成含 SHA-256、大小、格式、快照和验证结果的收据。

## 验证与交付证据（Validation）

至少证明文件存在且非空、哈希、格式签名和对应重开/重导入/媒体探测通过。扩展格式保留 receiptVersion 2.0.0。

## Rules 与能力边界（不适用场景）

本地导出不等于发布或下游平台兼容；不覆盖未授权文件，不复用接管前批准，不声称同步导出可被暂停。

## Gotchas（常见问题与恢复）

- 文件已存在：停止并请求该动作的覆盖授权。
- 重导入失败：保留源快照和日志，不能仅凭文件非空判定成功。
- 依赖丢失：检查打包与相对路径，重新验证独立目录打开。

## 快速开始与能力边界说明

什么时候使用？需要核对导出模型的轴向和比例时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对导出模型的轴向和比例，先只读检查。”
- “请对照两个版本，列出场景单位、变换与重导入尺寸的差异。”
- “出现了‘接收软件中模型缩小百倍’，先给修复建议，保留原件。”

- **擅长**　核对场景单位、变换与重导入尺寸，比较版本差异，复查“接收软件中模型缩小百倍”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对场景单位、变换与重导入尺寸，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“接收软件中模型缩小百倍”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对照单位与导出比例并重开样本。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从场景单位、变换与重导入尺寸开始。
3. **容易误判什么？**　接收软件中模型缩小百倍。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对照单位与导出比例并重开样本。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
