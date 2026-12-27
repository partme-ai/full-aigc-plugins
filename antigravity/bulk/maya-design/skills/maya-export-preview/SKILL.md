---
name: maya-export-preview
description: 需要复核预演导出的帧范围时使用Maya的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“预演从 1001 帧到 1050 帧，按 25 帧每秒能有两秒吗？”
license: Apache-2.0 — see LICENSE
---
> 原始触发说明（完整保留）　Reversible Playblast export from an authorized Autodesk Maya scene, producing a Codex artifact receipt with codec, fps, dimensions, SHA-256, duration, file size, and restoration status. Supports three modes - white_model for a clean clay render, material_preview to keep the scene's own materials and textures, and existing_video to register an already-rendered local clip without touching Maya at all. Every temporary Maya state change (selection, current time, playback range, camera, active panel, displayAppearance, displayTextures, renderer, image format, resolution) is snapshotted and restored in a finally block, even on exception, cancellation, or timeout. Use when the user asks to render a preview, make a Playblast, export a white model, generate a review clip, or hand a local video to the Dreamina pipeline. Never auto-retries a failed render, never installs codecs or packages. For a read-only inventory use maya-inspect; for a failure explanation use maya-diagnose. 需要复核预演导出的帧范围时使用。
> [中文示例 · 预演从 1001 帧到 1050 帧，按 25 帧每秒能有两秒吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 视频速率为 30000/1001，三百帧有十秒整吗？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　给国内动画团队复核样片镜头时，先核对镜头号和场景版本。在飞书表格中只填脱敏后的复核结论。
> **问**　按 25 帧每秒输出第 101 到 150 帧，成片多长？　**示例答复**　预期 50 帧，时长 2 秒。若只有 49 帧，先查是否遗漏末帧，暂不提交下游。
> [查看检查过程](references/examples.md#完整示范)　若需调整镜头动作，先回到原场景修改。

## 只核对本地视频

已有 MP4 且不需要即梦链接时，不必启动 Maya。把下方示例中的文件名替换为已获授权的本地文件。此模式不传相机和场景参数，不需要上传权限。

    {"mode":"existing_video","video_path":"review.mp4","authorize_upload":false}

在插件目录执行 `python3 -B scripts/maya_runner.py export --request request.json`。本地命令直接返回回执，核对帧率、宽高、时长与文件摘要。例：50 帧、每帧 512 个时间单位、每秒 12800 个单位，平均帧率为 25，时长为 2 秒。若文件缺少采样信息，请用完整的非分片 MP4 重试。后文涉及相机和授权链接的步骤仅用于相应的渲染或桥接流程。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工作室目录、项目代号与内部资产名。每个判断附依据，无法证实的内容标为待核，禁止编造。

# maya-export-preview — 即梦 Maya 可恢复预览导出

从已授权的 Maya 场景导出 Playblast 预览，产出 Codex `artifact_receipt`，并在用户明确
授权后通过官方本地桥接返回即梦链接。
**所有临时改动的场景状态都会被快照并在 `finally` 中恢复。**

## When to use / 什么时候使用

- 用户说「渲染预览」「出个白模」「Playblast」「帮我出一版 review 视频」
- 需要把 Maya 镜头渲染成预览并生成即梦链接
- 用户已经有一个本地视频，需要直接生成即梦链接（`existing_video` 模式）
- 需要在出图后确认「场景状态被完整还原了」

## When NOT to use / 不适用场景（不该用本技能）

- 只是想看看场景里有什么（相机 / 帧范围 / 引用）→ 用 `maya-inspect`
- 导出报错了，想知道原因 → 用 `maya-diagnose`
- 想自动登录即梦或执行付费生成 → 本技能只生成链接，账号登录和生成确认由用户完成
- 想修改场景本身 → 本技能只在导出期间临时改动并还原，不做永久修改

## Rules · 执行规则

1. **可恢复优先。** 任何写操作都必须在 `restored_maya_state` 上下文内发生；退出时逐字段比对，漂移即抛 `RESTORE_UNCONFIRMED`。
2. **一次性。** 渲染失败**绝不自动重试**。失败就是失败，把错误如实报给用户，由用户决定是否重新发起。
3. **不安装。** 缺编解码器、缺 Python 包时如实报告，由用户在 Codex 之外自行安装。不要 `pip install`。
4. **复用即梦实现。** Playblast 捕获、材质检测、ffmpeg 转换、本地网桥都复用 `scripts/jimeng_third_party/` 下的即梦官方实现，不重写。
5. **链接与回执分离。** 临时 token 不进入稳定回执；授权调用通过独立 `jimeng_link` 块返回链接。
6. **相对路径。** `media_path` 是相对授权输出根的路径；绝对路径只在被脱敏的诊断里出现。
7. **帧数下限。** 即梦协议要求最少 44 帧（约 1.8 秒），少于该值在配置阶段就会被拒绝。

## Workflow · 操作流程

真正的入口只有一条命令。**不要**自己拼 `mayapy` 命令行、不要从宿主直接调 `maya_bridge` 的函数——它只在 Maya 内部有效。

Step 1 — 确认模式：`white_model` / `material_preview` / `existing_video`，然后写一个 request JSON。

Step 2 — 运行导出（driver 自己负责发现 Maya、argv 传参、超时与终止）：

```bash
# 需要即梦链接时用 jimeng-flow（必须显式授权）
python3 scripts/maya_runner.py jimeng-flow --request <request.json>

# 只要本地产物与回执时用 export
python3 scripts/maya_runner.py export --request <request.json>
```

request JSON 形如：

```json
{"mode": "white_model", "camera": "camera1",
 "start_frame": 1, "end_frame": 120, "frame_rate": 24,
 "scene_id": "<上一步 inspect 的 scene_id>",
 "authorize_upload": true}
```

`existing_video` 模式把 `video_path` 换成已渲染的本地文件，其余字段不变。

Step 3 — 读取 stdout：`{"artifact_receipt": {...}, "jimeng_link": {...}}`。
`artifact_receipt` **不含** token；`jimeng_link` 只在本次进程内有效。
失败时 driver 以非零退出并把 `{"code": ..., "message": ...}` 写到 stderr——**按 code 分支，不要解析自然语言**。

Step 4 — 用 `scripts/media_probe.py::validate_receipt` 复核产物的 SHA-256 与编码参数。

Step 5 — 报告：媒体路径、时长、大小、还原状态，以及（若已授权）即梦链接。
链接有时效（默认 30 分钟），过期后需重新运行一次导出，**不要**尝试延长已有 token。

### 底层调用链（排障时才需要了解）

```
python3 scripts/maya_runner.py jimeng-flow --request <req.json>   ← 你调用的
  └─ maya_runner.discover_maya(...)                               ← 发现 mayapy
  └─ maya_runner.run_request(...)                                 ← argv 启动子进程
       └─ mayapy scripts/maya_request.py <req> <resp>             ← Maya 内部入口
            └─ maya_bridge.run_jimeng_flow(maya.cmds, ...)        ← 授权 + 编排
                 └─ restored_maya_state(...)                      ← 外层快照/校验
                      └─ 即梦 playblast.run_playblast(...)        ← 内层还原
                      └─ 即梦 upload_bridge.start_local_bridge()  ← 本地网桥
```

`scripts/maya_runner.py` 是宿主侧 driver，`scripts/maya_request.py` 是 Maya 内部 runner。
`scripts/maya_bridge.py` 是纯库，直接运行它会以退出码 2 拒绝并提示正确的入口。

## Gotchas · 操作误区

1. `RESTORE_UNCONFIRMED` 意味着场景没回到导出前状态。**立刻报告，不要重试**，也不要假装成功。
2. `PLAYBLAST_FAILED` 可能发生在捕获、转换、校验、发布任一阶段，错误信息里带阶段名；如实转发阶段名。
3. `CAMERA_NOT_FOUND` 是相机名不存在，不是「没有相机」。空相机场景在 `maya-inspect` 阶段就会失败。
4. `existing_video` 模式**完全不碰 Maya**，因此没有 `restored_maya_state`，`restoration_status` 恒为 `restored`。
5. 帧范围短于 44 帧会在配置阶段被拒绝，不会等到渲染完才发现——早失败是特性。
6. 网桥的 token 有 30 分钟 TTL。过期后需要重新发起导出，不要尝试延长已有 token。
7. 不要为了让导出「通过」而放宽帧数或分辨率限制。限制来自即梦协议，不是本地配置。
8. 中文路径与含空格路径都支持；`argv` 数组调用，不做 shell 拼接。
9. `-1` 之类的奇数分辨率会被向下取偶；这是 H.264 的要求，不是 bug。

## Validation · 结果核验

导出完成后自检清单（checklist）：

- [ ] `media_path` 指向的文件确实存在且非空
- [ ] `media_sha256` 是 64 位小写十六进制，且与文件实际摘要一致
- [ ] `media_format` 固定为 `video/mp4`
- [ ] `frame_rate` > 0，`width`/`height` ≥ 1，`duration_seconds` ≥ 0
- [ ] `restoration_status` ∈ {`restored`, `partial`, `unconfirmed`}
- [ ] `scene_id` 与检查阶段产出的 `scene_id` **完全一致**
- [ ] 回执中**不含** `redirect_url` / `resource_info_url`
- [ ] **verify** 退出上下文后场景状态与进入前逐字段相等

## Safety declaration / 安全声明

本技能会按官方实现获取即梦 DCC 配置并生成即梦网页链接；视频由即梦网页通过
`127.0.0.1` 临时桥接读取，不发布为公网文件。技能**不收集账号凭据**、**不安装任何软件**。
它只在用户授权的工程范围内读写本地文件，所有临时场景改动都会还原。
本地网桥的访问 token 仅存在于当前进程内存中，不落盘、不进入回执。

## References · 参考资料

需要更细的执行细节时按需加载：

- [决策指南](references/decisions/decision-guide.md)
- [失败矩阵](references/operations/failure-matrix.md)
- [交付验证清单](references/operations/validation-checklist.md)

<!-- QUALITY_CONTRACT_START -->
## 什么时候使用

✅ 适用：

1. 用户明确要从已授权 Maya 场景导出可验证且可恢复的 Playblast 预览。
2. 已提供或可安全取得必要上下文，需要得到可验证的 `maya-artifact-receipt`。
3. 需要按最小权限、可回滚方式执行，并保留审计证据。

⚠️ 先澄清：

1. 目标环境、授权边界或成功标准缺失时，先给出只读假设方案并列出缺失项。
2. 涉及生产环境变更时，先确认备份、维护窗口和回滚路径。
3. 输入可能含敏感信息时，只引用字段名和脱敏片段，不复制完整凭据。

❌ 不该用：

1. 最终离线渲染、未经确认的上传或自动重试可能重复产生副作用的导出。
2. 用户只要概念解释且没有执行或交付需求。
3. 需要绕过鉴权、证书校验、人工确认或其他安全控制的请求。

## Workflow · 复核步骤

Step 1：确认目标、环境、授权范围和不可变约束；信息不足时先产出带假设的只读版本。

Step 2：盘点现状与依赖，只读取必要数据，不记录令牌、密码、Cookie 或完整个人数据。

Step 3：选择最小影响路径，将高风险动作、外部网络调用和可逆步骤明确标注。

Step 4：生成或执行 `maya-artifact-receipt`，每一步都绑定输入、预期输出与失败条件。

Step 5：校验结构、事实来源和目标状态；禁止根据缺失证据编造成功结论。

Step 6：失败时停止扩大影响，输出已完成步骤、失败证据、恢复点和下一次安全重试条件。

Step 7：交付摘要、验证证据、剩余风险与后续动作；生产变更必须说明回滚是否已验证。

## Rules · 复核规则

- 默认只读；写操作、高危操作和付费调用必须获得与该动作匹配的明确授权。
- 本技能不收集、不存储、不上传用户凭据；日志和报告不得包含完整 token、密码或密钥。
- 不关闭 TLS 校验，不执行来源不明脚本，不使用管道下载后直接执行。
- 只把真实执行结果写成“已完成”；计划、示例和推断必须显式标注。
- 优先幂等操作；无法幂等时先提供预演、备份和回滚点。

## Validation checklist · 验收清单

- [ ] 目标、环境与授权范围均已写明。
- [ ] `视频文件、SHA-256、帧范围、分辨率、模式和场景状态还原证据完整` 已由可复现证据验证。
- [ ] 敏感数据已脱敏，输出中没有完整凭据。
- [ ] 失败与超时路径已覆盖，未出现无限重试。
- [ ] 变更类任务具有备份或回滚说明。
- [ ] 最终结论区分事实、推断和未验证项。

## Gotchas · 复核误区

1. **授权不等于可达**：有权限但网络、证书或白名单不满足时，仍应停止并报告连接证据。
2. **成功码不等于业务成功**：必须检查 `视频文件、SHA-256、帧范围、分辨率、模式和场景状态还原证据完整`，不能只看命令退出码或 HTTP 200。
3. **重试不等于恢复**：对鉴权失败、参数错误和安全拒绝不得盲目重试。
4. **示例不等于现状**：模板值与占位符不能写成真实环境数据。
5. **输出不等于交付**：还需完成结构校验、风险说明和可重复验证。
6. **跨环境不可照搬**：操作系统、版本、区域和宿主能力不同时必须重新确认参数。

## 渐进式资料

- 做路径选择前读取 `references/decisions/decision-guide.md`。
- 遇到异常、超时或部分成功时读取 `references/operations/failure-matrix.md`。
- 完成交付前读取 `references/operations/validation-checklist.md`。
- 需要可复制输入时，按顺序参考 `examples/basic.md`、`examples/failure.md`、`examples/advanced.md`。
<!-- QUALITY_CONTRACT_END -->

## 快速开始与能力边界说明

什么时候使用？需要复核预演导出的帧范围时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “复核预演导出的帧范围，先只读检查。”
- “请对照两个版本，列出相机、帧率和首尾画面的差异。”
- “出现了‘只导出当前播放范围的一部分’，先给修复建议，保留原件。”

- **擅长**　核对相机、帧率和首尾画面，比较版本差异，复查“只导出当前播放范围的一部分”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对相机、帧率和首尾画面，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只导出当前播放范围的一部分”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先比较请求范围与实际帧数。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从相机、帧率和首尾画面开始。
3. **容易误判什么？**　只导出当前播放范围的一部分。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　比较请求范围与实际帧数。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
