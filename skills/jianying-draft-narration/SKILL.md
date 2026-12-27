---
name: jianying-draft-narration
description: 需要检查旁白停顿是否留足转场时间时使用剪映草稿的此项技能。针对剪映草稿，工作台时间线与草稿文件须分开核对。具体核对场景为“旁白结束到切镜只有 0.2 秒，原计划留半秒。” Condense narration video through measured media analysis, governed ASR reuse, protected speech boundaries, isolated timeline edits, and playback-level acceptance. 需要检查旁白停顿是否留足转场时间时使用。
license: Apache-2.0
---
> [中文示例 · 旁白结束到切镜只有 0.2 秒，原计划留半秒。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 旁白 7 秒，画面只留了 5 秒，能压掉全部停顿吗？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露本机素材路径、草稿标识与口播原声。每个判断附依据，无法证实的内容标为待核，禁止编造。

# JianYing Narration

把长口播转换为可审计的 keep/drop 决策和隔离草稿。切点来自音频事实与语义，不靠手估。

## 什么时候使用

- 用户明确要求本技能标题所对应的剪映能力，并接受通过统一 Rust `jianying` CLI 处理。
- 用户需要可审计的计划、执行或验证证据，而不是仅要一个概念性回答。
- 需求尚不明确时先交给 **`jianying-draft-use`** 路由；不该用本技能处理其他剪辑器、普通视频知识问答或缺少必要素材的猜测性执行。

## 能力边界

- ✅ **能做：** 基于真实路径和探测结果生成确定性计划；在 capability 为 `supported` 时执行本领域操作；输出实际达到的证据等级。
- ⚠️ **需要条件：** 写入必须使用隔离副本；费用、外部服务和原生应用动作必须有精确批准；播放或导出结论必须有对应运行证据。
- ❌ **超出范围：** 不自动安装或升级 CLI，不生成 Python 草稿脚本，不调用外部 headless checkout，不覆盖源草稿，不伪造资源 ID、媒体事实或成功状态。

## Step 1 — 建立事实基线

记录用户目标、绝对路径、宿主平台、目标交付物和允许的副作用；信息不足时先给只读诊断方案，并逐项列出缺少的事实。

## Step 2 — 握手能力

执行 version、doctor 与 capabilities 检查。版本满足不代表 capability 可用；`partial`、`external_dependency` 或缺失状态必须进入降级路径。

## Step 3 — 校验输入

探测媒体、草稿、配置或任务状态；拒绝不存在的路径、越界时间、未知 schema、失配哈希和无法绑定目标的批准。

## Step 4 — 形成确定性计划

把操作、参数、输出路径、风险等级、确认点和期望证据写入计划。多任务按“只读事实 → 可逆写入 → 外部/原生动作”排序。

## Step 5 — 执行或停在门禁前

只执行已支持且已获授权的步骤。输出 ambiguous、超时或部分成功时保留 task ID、审计日志和制品，不自动重试。

## Step 6 — 验证并交付

运行结构校验，再按目标追加冷重开、播放或原生导出证据；报告实际等级、失败字段、可恢复动作和未验证项。

## Rules

- 计划中的素材时长、尺寸、流、哈希和草稿版本必须来自工具输出。
- 批准必须绑定命令、参数、目标、有效期和预算；任一字段改变即重新确认。
- 用户数据仅在本地目标路径和声明的外部 Provider 边界内处理；不得收集、上传或记录无关凭据。
- 当前证据不足时使用 `UNVERIFIED`、`BLOCKED` 或 `AMBIGUOUS`，禁止用推断补齐结果。

## Gotchas

1. **把版本当能力：** 始终检查具体 capability，不能因为 CLI 版本够新就直接执行。
2. **把结构验证当成片验收：** `project verify` 只证明结构层，播放和原生导出需要独立证据。
3. **直接修改源草稿：** 先创建隔离副本并记录输入哈希，任何原地覆盖请求都要停止并改为新输出。
4. **对 ambiguous 自动重试：** 先查询 task、审计与外部制品，只有确认未发生副作用后才能由用户批准重试。
5. **凭记忆填写资源或时间：** 资源 ID 来自目录，时间来自 probe/ASR/项目数据；无法取得时明确阻塞。
6. **笼统索要更多信息：** 先给可执行的只读方案，再明确列出路径、交付等级或授权等缺口。

## 验证清单

- [ ] CLI identity、版本和 capability 已记录。
- [ ] 所有输入路径、媒体事实与哈希可复核。
- [ ] 写入目标与源草稿隔离，确认点精确绑定。
- [ ] 失败和 ambiguous 路径保留 task ID、日志和恢复建议。
- [ ] 最终措辞与实际 evidence level 一致。

## 运行契约

- 触发条件：用户要求口播精剪、删停顿/重拍、生成逐句字幕或复用转写。
- 所需 capability：`media.probe`、`media.asr_whisper_cpp`、`media.asr_ledger`、`timeline.edit`。
- 最低 CLI 版本：`1.6.0`；使用本地转写前还要固定已审查的 whisper.cpp executable/model。
- 默认风险：`external_native_execution`；纯本地分析可降为 read_only。
- 输入事实：源媒体哈希/时长/音频流、已有转写、ASR provider identity、预算、保护词和目标节奏。
- 确认点：付费 ASR/TTS、已有草稿写入、播放或原生执行分别精确确认。
- 成功证据：`playback`；keep-list 或结构验证不能替代试听。
- 禁止行为：不得生成 Python 草稿脚本，不得调用外部 headless checkout，不得手估词级切点、静默重提 ambiguous ASR 或删除不确定的数字/专名。

## 工作流

1. 探测素材并固定内容 SHA-256。
2. 本地转写先用 `media transcribe ... --plan` 固定 executable/model 哈希、内容哈希和请求；
   去掉 `--plan` 后执行，成功记录由账本复用。
3. `media.asr_whisper_cpp` 不为 supported、模型许可证/哈希未审查或只有通用
   `media.asr_provider=partial` 时停止；不得把普通文本生成模型当转写器。
4. 结合静音、重复片段和语义生成 keep/protect 列表；切点落在词间隙。
5. 在隔离副本中执行 timeline trim/move/remove，保持主轨连续。
6. 导入字幕、结构验证、冷重开，并试听切口、齿音、语义与同步。

影视解说工作流先冻结经人工审校的 commentary storyboard，再把旁白制品、字幕 cue 和 B-roll
语义槽位分别对账。故事板建议不能直接生成删除/替换命令，也不能绕过素材版权与剧透确认。

账本和切点规则见 [references/workflow.md](references/workflow.md)。
隔离编辑 Job 见 [examples/minimal-job.json](examples/minimal-job.json)。

## 渐进式资料

- 首次执行先加载 [正常路径](examples/happy-path.md) 取得端到端顺序。
- 遇到失败或状态未知时加载 [失败恢复](examples/failure-recovery.md) 与 [错误恢复表](references/error-recovery.md)。
- 用户要求越权、覆盖或自动重试时加载 [边界拒绝](examples/boundary-refusal.md)。
- 交付前逐项完成 [验证清单](references/validation-checklist.md)，不得只凭计划或文件存在宣称完成。

## 快速开始与能力边界说明

什么时候使用？需要检查旁白停顿是否留足转场时间时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查旁白停顿是否留足转场时间，先只读检查。”
- “请对照两个版本，列出文本分句、音频时长与镜头间隙的差异。”
- “出现了‘逐句拼接压掉自然停顿’，先给修复建议，保留原件。”

- **擅长**　核对文本分句、音频时长与镜头间隙，比较版本差异，复查“逐句拼接压掉自然停顿”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对文本分句、音频时长与镜头间隙，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“逐句拼接压掉自然停顿”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先比较对白尾音与下一个画面的入点。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从文本分句、音频时长与镜头间隙开始。
3. **容易误判什么？**　逐句拼接压掉自然停顿。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　比较对白尾音与下一个画面的入点。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
