---
name: volcengine-harness
description: '需要判断旁白生成与语音转写任务的先后时使用火山引擎的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“已有采访录音，还要为开头两句话做配音，先做什么？” Volcengine calling spec: the two independent credential families (ARK_API_KEY for Seedream/Seedance/chat; VOLCENGINE_APP_ID+ACCESS_TOKEN for Doubao ASR/TTS), the four deterministic clients, cost gates (discovery free, generation billed), and the submit-once discipline for video tasks. Read this before any Volcengine call. 需要判断旁白生成与语音转写任务的先后时使用。'
---
> [中文示例 · 已有采访录音，还要为开头两句话做配音，先做什么？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 一场活动要先转写采访，再做旁白，能共用同一任务号吗？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露访问令牌、录音中的个人信息及临时资源地址。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 火山引擎调用规范

四个确定性客户端（纯 stdlib，零 SDK 依赖）：`scripts/volcengine_ark.py`（chat /
image / video-*）、`volcengine_asr.py`（豆包大模型录音识别 2.0）、
`volcengine_tts.py`（TTS v3 unidirectional）、`volcengine_config.py`（凭据解析）。

## 1. 双凭据族（独立，不混用）

| 族 | 凭据 | 覆盖 |
|---|---|---|
| 方舟 v3 | `ARK_API_KEY` | chat / Seedream 生图 / Seedance 生视频 |
| 豆包语音 | `VOLCENGINE_APP_ID` + `VOLCENGINE_ACCESS_TOKEN` | ASR / TTS |

解析序：环境变量 → `.env` → `~/.volcengine-design/config.json`；缺失即 fail-fast
并给出补办指引（不要替用户填）。

## 2. 计费门禁

- **发现/查询免费，生成计费**：ASR ≈0.8 元/小时档；Seedream 按张；Seedance 按秒（分分辨率）。
- 视频 `video-submit` 前复述计费项（模型/分辨率/时长）；`task_id` 先持久化再报告。

## 3. 硬规则（来自工作集成与官方文档）

- Seedance `content[]`：`{type:text}` + `{type:image_url, role:first_frame|last_frame|reference_image}`；
  本地图转 data URI；**首尾帧与参考图互斥**（API 400 拒绝混用）。
- 轮询 `GET /contents/generations/tasks/{id}`，status ∈ queued/running/succeeded/failed/cancelled；
  失败/超时/Unknown 上报，**绝不自动二次提交**。
- 语音 Bearer 头是火山特有格式 `Bearer; {token}`（分号+空格），脚本已内置。
- TTS 音色名以官方音色列表为准，不编造；长文本分段调用。

## 4. 纪律

- 每步以客户端 JSON 输出为事实来源；凭据不进日志与产物清单。
- 白模首尾帧（blender 预演产物）直接喂 `--first-frame/--last-frame`（FL2VA 锚定模式）。

## 快速开始与能力边界说明

什么时候使用？需要判断旁白生成与语音转写任务的先后时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “判断旁白生成与语音转写任务的先后，先只读检查。”
- “请对照两个版本，列出语言、输入类型和输出用途的差异。”
- “出现了‘将转写请求误送合成接口’，先给修复建议，保留原件。”

- **擅长**　核对语言、输入类型和输出用途，比较版本差异，复查“将转写请求误送合成接口”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对语言、输入类型和输出用途，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“将转写请求误送合成接口”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先区分输入为音频还是文字。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从语言、输入类型和输出用途开始。
3. **容易误判什么？**　将转写请求误送合成接口。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先区分输入为音频还是文字。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
