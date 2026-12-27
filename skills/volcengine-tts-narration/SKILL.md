---
name: volcengine-tts-narration
description: '需要检查中文旁白的数字读音时使用火山引擎的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“型号 A10 和数量 10 在旁白里要用不同读法。” Generate narration audio with Doubao TTS v3: speaker selection, long-text chunking, deterministic download. Use when a video needs 解说配音/旁白 or any text-to-speech.'
license: Apache-2.0
---
> [中文示例 · 型号 A10 和数量 10 在旁白里要用不同读法。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · “2026 年”和订单尾号“2026”要怎么试读？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露访问令牌、录音中的个人信息及临时资源地址。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Doubao TTS — Narration

Client: `scripts/volcengine_tts.py` (v3 unidirectional, resource 10029).

## Workflow

1. Preflight credentials (same family as ASR).
2. `python3 scripts/volcengine_tts.py --text "<解说词>" --speaker zh_female_cancan_mars_bigtts --format mp3 --output narration.mp3`
3. Long text: chunk by sentence (~300 chars per call) and concatenate, or let the
   caller split by `volcengine-asr-transcribe` utterance boundaries for 翻配.
4. Verify: file exists, bytes > 0; report speaker/format/sample_rate.

## Speaker discipline

- 音色名以官方音色列表为准，不编造；默认 `zh_female_cancan_mars_bigtts`。
- 男声推荐 `zh_male_chunhou_mars_bigtts`；具体音色让用户选或按文案风格指定。

<!-- QUALITY_CONTRACT_START -->
## 什么时候使用

✅ 适用：

1. 用户明确要使用豆包语音合成生成可审计的旁白音频。
2. 已提供或可安全取得必要上下文，需要得到可验证的 `tts-narration-result`。
3. 需要按最小权限、可回滚方式执行，并保留审计证据。

⚠️ 先澄清：

1. 目标环境、授权边界或成功标准缺失时，先给出只读假设方案并列出缺失项。
2. 涉及生产环境变更时，先确认备份、维护窗口和回滚路径。
3. 输入可能含敏感信息时，只引用字段名和脱敏片段，不复制完整凭据。

❌ 不该用：

1. 未经同意克隆真实人物声音或冒充身份。
2. 用户只要概念解释且没有执行或交付需求。
3. 需要绕过鉴权、证书校验、人工确认或其他安全控制的请求。

## Workflow

Step 1：确认目标、环境、授权范围和不可变约束；信息不足时先产出带假设的只读版本。

Step 2：盘点现状与依赖，只读取必要数据，不记录令牌、密码、Cookie 或完整个人数据。

Step 3：选择最小影响路径，将高风险动作、外部网络调用和可逆步骤明确标注。

Step 4：生成或执行 `tts-narration-result`，每一步都绑定输入、预期输出与失败条件。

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
- [ ] `文本、音色授权、音频格式、时长和文件完整性验证通过` 已由可复现证据验证。
- [ ] 敏感数据已脱敏，输出中没有完整凭据。
- [ ] 失败与超时路径已覆盖，未出现无限重试。
- [ ] 变更类任务具有备份或回滚说明。
- [ ] 最终结论区分事实、推断和未验证项。

## Gotchas

1. **授权不等于可达**：有权限但网络、证书或白名单不满足时，仍应停止并报告连接证据。
2. **成功码不等于业务成功**：必须检查 `文本、音色授权、音频格式、时长和文件完整性验证通过`，不能只看命令退出码或 HTTP 200。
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

什么时候使用？需要检查中文旁白的数字读音时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查中文旁白的数字读音，先只读检查。”
- “请对照两个版本，列出台词、计量单位与发音位置的差异。”
- “出现了‘年份和数量使用同一读法’，先给修复建议，保留原件。”

- **擅长**　核对台词、计量单位与发音位置，比较版本差异，复查“年份和数量使用同一读法”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对台词、计量单位与发音位置，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“年份和数量使用同一读法”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先逐句标注语境和建议读法。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从台词、计量单位与发音位置开始。
3. **容易误判什么？**　年份和数量使用同一读法。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　逐句标注语境和建议读法。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
