---
name: blender-harness
description: 需要核对建模到渲染各阶段结果时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“材质已通过，构图还在改，怎样安排下一轮？” Launch a managed Blender harness session and dispatch structured JSON commands through harness_cli.py. Covers session bootstrap, the closed request envelope (protocolVersion/sessionId/requestId/transactionId/command/arguments/expectedSceneRevision), receipt verification, error codes, capability maturity levels and background jobs. Use this skill for ANY task that needs to create, modify, inspect or export Blender content. 需要核对建模到渲染各阶段结果时使用。
---
> [中文示例 · 材质已通过，构图还在改，怎样安排下一轮？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 场景过审后又换了单位，缓存和成片还能用吗？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender Harness 调用规范

本技能定义驱动 Blender 的**唯一执行通道**（WorkBuddy 团队与单插件用户通用）。它是平台无关的：启动器 + JSON 命令行客户端 + 运行在 Blender 内的结构化命令注册表。所有命令契约、回执 schema 与验收阈值以本插件随附的 `blender-production` 技能参考文档为准。

## 1. 定位插件目录

本技能位于 `<插件根>/skills/blender-harness/SKILL.md`。插件根目录（含 `scripts/`、`schemas/`、`config/`）即执行入口所在：

```
<插件根>/scripts/launch_harness.py     # 启动托管会话
<插件根>/scripts/harness_cli.py        # 向会话派发命令
```

在 shell 中用 `pwd`/`ls` 确认实际路径后再执行；不要凭记忆猜路径。

## 2. 启动会话（每个生产任务一次）

```bash
mkdir -p <输出根目录>            # 所有产物必须落在该授权目录内
python3 <插件根>/scripts/launch_harness.py \
    --session-id <唯一会话ID> \
    --output-root <输出根目录的绝对路径> \
    --execution-mode auto_with_budget
```

- Blender 可执行文件自动发现（PATH 或 `/Applications/Blender.app/Contents/MacOS/Blender`）；装在别处时传 `--blender <路径>`。
- 启动成功后打印 descriptor（含 `address`、`token`、`descriptorPath`）。**记下 descriptorPath**——后续所有命令都要用它。
- 会话结束后按 descriptor 里的说明关闭；不要留孤儿 Blender 进程。

## 3. 派发命令

把请求写成 JSON 文件再发送（闭合契约，多余字段直接报 `INVALID_REQUEST`）：

```json
{
  "protocolVersion": "codex-blender/v1",
  "sessionId": "<与会话一致>",
  "requestId": "<本次请求唯一ID>",
  "transactionId": "<事务ID>",
  "command": "mesh.inspect",
  "arguments": {}
}
```

```bash
python3 <插件根>/scripts/harness_cli.py \
    --descriptor <descriptorPath> --request <请求.json>
```

### 修改类命令必须走事务（读命令不需要）

凭空编造 `transactionId` 会得到 `TRANSACTION_NOT_FOUND`。正确序列：

1. **`transaction.begin`**（`arguments` 必须为空对象）→ 返回 `snapshotId` 与当前 `sceneRevision`。
2. **修改命令**（如 `object.create_mesh`）：带同一 `transactionId`，并带 `expectedSceneRevision` = begin 返回的 revision；每次成功修改后 revision 递增，下一条命令要跟上。
3. **`transaction.commit`**（`arguments` 为空对象）→ 提交事务，快照进入已批准状态。
4. **`export.file`**：`arguments.snapshotId` 必须**逐字等于** commit 批准的 snapshotId，否则报 `MILESTONE_NOT_APPROVED`。

规则：

- `requestId` 每次唯一；读命令（`*.inspect`、`capability.*`、查询类）不需要事务，也不需要 revision。
- 响应是 JSON：`status` 为 `succeeded` 时核对 `result` 与 `changedObjects`；`failed` 时读 `error.code` 与 `error.message`。

## 4. 常用错误码

| 错误码 | 含义 | 下一步 |
| --- | --- | --- |
| `INVALID_ARGUMENT` | 参数闭合校验失败 | 对照技能参考里的参数表修正，不要换 undocumented 参数 |
| `TRANSACTION_NOT_FOUND` | 事务不存在（未 begin 或已 commit/rollback） | 先 `transaction.begin` 再发修改命令 |
| `STALE_SCENE_REVISION` | expectedSceneRevision 过期（可重试） | 用响应里的当前 revision 重发 |
| `MILESTONE_NOT_APPROVED` | 导出的 snapshotId 未在当前 revision 提交 | 走完整事务：begin → 修改 → commit → export |
| `OUTPUT_NOT_AUTHORIZED` | 目标路径不在授权输出根内 | 改用会话的 output-root 下的路径 |
| `DISK_RESERVE_EXCEEDED` | 磁盘保留策略超限 | 清理空间或换盘；不要绕过 |
| `ROTATION_MODE_MISMATCH` | 姿态通道与骨骼 rotation_mode 不符 | 换匹配通道或先设 rotation_mode |
| `MEDIA_INVALID` | 产物媒体探测不过（编码/帧率） | 按报错的实际值修正输出设置 |
| `CAPABILITY_UNAVAILABLE` | 命令在当前运行模式不可用 | `capability.describe` 查前置条件 |
| `AUTHORIZATION_REQUIRED` | 门禁命令缺授权声明 | 走 `session.authorize`；用户拒绝就如实上报 |

## 5. 能力目录与成熟度

开工前先查，不要假设：

```json
{"command": "capability.list", "arguments": {"domain": "mesh"}}
{"command": "capability.describe", "arguments": {"id": "export.file"}}
```

成熟度分层：**L1** 可查询（产物不可交付）、**L3** 可生产（有 runtime/visual/delivery 证据）、**L4** 可恢复生产。交付任务只允许 L3+ 命令产出。

## 6. 后台任务（长渲染/烘焙）

```json
{"command": "job.submit", "arguments": {"jobId": "render_001", "kind": "RENDER_ANIMATION_FRAMES", "parameters": {...}}}
{"command": "job.status",  "arguments": {"jobId": "render_001"}}
{"command": "job.list",    "arguments": {"state": "running"}}
```

最大并发 2；第三个任务 FIFO 排队；磁盘保留 `max(卷容量20%, 20GB)`，超限时**不落快照、不启进程**。取消用 `job.cancel`。

## 7. 纪律

1. 回执是唯一事实——"应该成功了"不算数。
2. 每个验收断言都要能失败；测量值（计数/误差/哈希/探测）必须进汇报。
3. 门禁（gated/foreground）被拒就如实上报，不重试绕过。
4. 产物路径永远在授权输出根内；导出走 `export.*` 命令而不是直接写 Blender 设置。

## 快速开始与能力边界说明

什么时候使用？需要核对建模到渲染各阶段结果时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对建模到渲染各阶段结果，先只读检查。”
- “请对照两个版本，列出工程版本、变更对象和预览帧的差异。”
- “出现了‘渲染了旧活动相机’，先给修复建议，保留原件。”

- **擅长**　核对工程版本、变更对象和预览帧，比较版本差异，复查“渲染了旧活动相机”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对工程版本、变更对象和预览帧，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“渲染了旧活动相机”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对照相机标识与渲染设置。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从工程版本、变更对象和预览帧开始。
3. **容易误判什么？**　渲染了旧活动相机。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对照相机标识与渲染设置。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
