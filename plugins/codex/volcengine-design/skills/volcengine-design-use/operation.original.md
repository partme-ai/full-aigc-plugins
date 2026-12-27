---
name: volcengine-design-use
description: '需要判断当前素材适用哪种生成入口时使用火山引擎的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“给的是一段会议录音，目标是整理文字，选语音合成吗？” Router for Volcengine (火山引擎) creation workflows: Doubao ASR transcription with millisecond word timestamps, TTS narration, Seedream image generation, and Seedance video generation (first/last-frame and reference modes). Use when the user wants transcription, narration, image or video generation through Volcengine, or names 豆包/火山引擎/Seedance/Seedream.'
license: Apache-2.0
---
> [中文示例 · 给的是一段会议录音，目标是整理文字，选语音合成吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露访问令牌、录音中的个人信息及临时资源地址。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Volcengine Design — Router

Deterministic clients live in `scripts/`. Every paid call runs only after the
step-0 preflight in this skill passes (credentials present, endpoint reachable).

| Need | Client | Skill |
|---|---|---|
| 口播转写 / 词级毫秒时间戳 | `scripts/volcengine_asr.py` | `volcengine-asr-transcribe` |
| 解说配音 | `scripts/volcengine_tts.py` | `volcengine-tts-narration` |
| 生图（Seedream） | `scripts/volcengine_ark.py image` | `volcengine-image-generation` |
| 生视频（Seedance，首尾帧/参考图） | `scripts/volcengine_ark.py video-*` | `volcengine-video-generation` |

## Credential families (two, independent)

1. **ARK_API_KEY** — 方舟 v3（chat/images/video）。console.volcengine.com/ark → API Key 管理。
2. **VOLCENGINE_APP_ID + VOLCENGINE_ACCESS_TOKEN** — 豆包语音（ASR/TTS）。console.volcengine.com/speech/app。

Env, project `.env`, or `~/.volcengine-design/config.json`. Missing values fail
fast with the exact remediation; never prompt mid-call.

## Cost discipline

- ASR/TTS 按时长计费（ASR ≈0.8 元/小时档）；Seedream/Seedance 按张/按秒计费。
- 提交前复述计费项；视频任务提交后先持久化 task_id 再报告（一次提交原则）。

<!-- QUALITY_CONTRACT_START -->
## 什么时候使用

✅ 适用：

1. 用户明确要在火山引擎创作能力之间路由并编排图像、视频与音频任务。
2. 已提供或可安全取得必要上下文，需要得到可验证的 `volcengine-task-plan`。
3. 需要按最小权限、可回滚方式执行，并保留审计证据。

⚠️ 先澄清：

1. 目标环境、授权边界或成功标准缺失时，先给出只读假设方案并列出缺失项。
2. 涉及生产环境变更时，先确认备份、维护窗口和回滚路径。
3. 输入可能含敏感信息时，只引用字段名和脱敏片段，不复制完整凭据。

❌ 不该用：

1. 在未确认成本与授权时自动提交付费生成任务。
2. 用户只要概念解释且没有执行或交付需求。
3. 需要绕过鉴权、证书校验、人工确认或其他安全控制的请求。

## Workflow

Step 1：确认目标、环境、授权范围和不可变约束；信息不足时先产出带假设的只读版本。

Step 2：盘点现状与依赖，只读取必要数据，不记录令牌、密码、Cookie 或完整个人数据。

Step 3：选择最小影响路径，将高风险动作、外部网络调用和可逆步骤明确标注。

Step 4：生成或执行 `volcengine-task-plan`，每一步都绑定输入、预期输出与失败条件。

Step 5：校验结构、事实来源和目标状态；禁止根据缺失证据编造成功结论。

Step 6：失败时停止扩大影响，输出已完成步骤、失败证据、恢复点和下一次安全重试条件。

Step 7：交付摘要、验证证据、剩余风险与后续动作；生产变更必须说明回滚是否已验证。

## Rules

- 默认只读；写操作、高危操作和付费调用必须获得与该动作匹配的明确授权。
- 本技能不收集、不存储、不上传用户凭据；日志和报告不得包含完整 token、密码或密钥。
- 不关闭 TLS 校验，不执行来源不明脚本，不使用管道下载后直接执行。
- 只把真实执行结果写成“已完成”；计划、示例和推断必须显式标注。
- 优先幂等操作；无法幂等时先提供预演、备份和回滚点。

## Validation checklist

- [ ] 目标、环境与授权范围均已写明。
- [ ] `能力选择、凭据域、成本风险、任务标识和验收标准完整` 已由可复现证据验证。
- [ ] 敏感数据已脱敏，输出中没有完整凭据。
- [ ] 失败与超时路径已覆盖，未出现无限重试。
- [ ] 变更类任务具有备份或回滚说明。
- [ ] 最终结论区分事实、推断和未验证项。

## Gotchas

1. **授权不等于可达**：有权限但网络、证书或白名单不满足时，仍应停止并报告连接证据。
2. **成功码不等于业务成功**：必须检查 `能力选择、凭据域、成本风险、任务标识和验收标准完整`，不能只看命令退出码或 HTTP 200。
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

什么时候使用？需要判断当前素材适用哪种生成入口时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “判断当前素材适用哪种生成入口，先只读检查。”
- “请对照两个版本，列出输入类型、所需输出与授权范围的差异。”
- “出现了‘把参考视频当成转写请求’，先给修复建议，保留原件。”

- **擅长**　核对输入类型、所需输出与授权范围，比较版本差异，复查“把参考视频当成转写请求”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对输入类型、所需输出与授权范围，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把参考视频当成转写请求”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对目标产物和可用模型。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从输入类型、所需输出与授权范围开始。
3. **容易误判什么？**　把参考视频当成转写请求。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先核对目标产物和可用模型。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
