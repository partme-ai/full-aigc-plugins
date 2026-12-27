---
name: blender-background-jobs
description: 需要确认后台渲染中断后可复用哪些帧时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“要渲染 1 到 120 帧，只有 37 到 40 帧文件为零字节。” Run snapshot-isolated Blender exports, durable animation frame sequences, explicit frame recovery, verified video composition, still renders, and simulation baking without blocking the foreground scene. 需要确认后台渲染中断后可复用哪些帧时使用。
---
> [中文示例 · 要渲染 1 到 120 帧，只有 37 到 40 帧文件为零字节。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender background jobs

Use for `job.*` when an approved output root exists. A submission saves a versioned source snapshot first; the child Blender process may write only inside its job directory. The foreground may continue editing, but the job remains bound to the submitted snapshot.

Route by `kind`: EXPORT and RENDER_STILL also use `blender-render-compositing`; BAKE_POINT_CACHES also uses `blender-simulation`. Use RENDER_ANIMATION_FRAMES for a persistent PNG or multilayer EXR sequence. Use COMPOSE_VIDEO only after its source FrameSequenceReceipt has complete frame hashes; it produces a separate H.264 receipt without rerendering Blender.

Query status until a terminal receipt and keep the job ID, snapshot hash, manifest hash, and artifact receipt together. Cancellation terminates only the child task. `job.recover` may mark a lost task `interrupted` but never restarts it. Resume only after an explicit `job.resume`; verified frames remain untouched while missing or hash-invalid frames are replaced. A background receipt does not approve external upload, publishing, payment, or Video Factory orchestration.

## 什么时候使用（When to Use）

渲染、导出或缓存烘焙会阻塞前台，或者任务要求断点恢复和逐帧校验时使用。快速且必须立即观察结果的操作继续走对应前台技能。

## 输入与前置条件（Prerequisites）

- 已提交的 `sceneRevision + snapshotId`、批准的输出根目录和不可覆盖约束。
- 明确任务类型、帧范围、格式、超时和磁盘预算，并确认子进程可读取依赖素材。

## 执行流程（Workflow）

Step 1. 按产物选择作业类型并保存不可变快照。
Step 2. 提交作业，记录 job ID、快照哈希、清单哈希和输出目录。
Step 3. 轮询至终态；中断后先恢复检查，只有显式 `job.resume` 才继续。
Step 4. 仅替换缺失或哈希错误的帧，最后生成终态收据与产物清单。

## 验证与交付证据（Validation）

核对终态、退出码、快照哈希、帧区间、逐帧哈希、文件大小和媒体探测结果。视频合成还需证明输入序列完整以及时长、帧率、尺寸符合约定。

## Rules 与能力边界（不适用场景）

后台成功不等于画面质量已接受，也不授权上传、发布或付费服务。作业不得写出批准目录，不自动重启未知状态任务。

## Gotchas（常见问题与恢复）

- 子进程消失：标记 `interrupted`，保留日志与已验证帧。
- 单帧损坏：按哈希定位并只重做该帧。
- 磁盘不足或路径越界：立即停止并报告实际路径与空间需求。

## 快速开始与能力边界说明

什么时候使用？需要确认后台渲染中断后可复用哪些帧时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “确认后台渲染中断后可复用哪些帧，先只读检查。”
- “请对照两个版本，列出作业终态、帧范围及逐帧摘要的差异。”
- “出现了‘以进程消失推断任务成功’，先给修复建议，保留原件。”

- **擅长**　核对作业终态、帧范围及逐帧摘要，比较版本差异，复查“以进程消失推断任务成功”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对作业终态、帧范围及逐帧摘要，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“以进程消失推断任务成功”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先检查最后回执并只标记缺失或损坏的帧。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从作业终态、帧范围及逐帧摘要开始。
3. **容易误判什么？**　以进程消失推断任务成功。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　检查最后回执并只标记缺失或损坏的帧。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
