---
name: jianying-draft-schema
description: 需要校验剪辑任务描述中的时间字段时使用剪映草稿的此项技能。针对剪映草稿，工作台时间线与草稿文件须分开核对。具体核对场景为“同一张任务表里时长有 2 秒和 2000 毫秒，算冲突吗？” Design and validate jianying-job/v2 or compatible plan documents using the Rust domain model, schema gates, microsecond timing, and evidence-aware output contracts. 需要校验剪辑任务描述中的时间字段时使用。
license: Apache-2.0
---
> [中文示例 · 同一张任务表里时长有 2 秒和 2000 毫秒，算冲突吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 同一任务中开始填 1500，时长填 2，怎样检查单位？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露本机素材路径、草稿标识与口播原声。每个判断附依据，无法证实的内容标为待核，禁止编造。

# JianYing Draft

用于构造或审查结构化 Job/Plan，不负责绕过 CLI 直接写草稿协议。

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

- 触发条件：用户需要 Job/Plan Schema、领域对象、时间线结构、v1 兼容或版本诊断。
- 所需 capability：`schema.job_v2`、`schema.plan_v1_compat`。
- 最低 CLI 版本：`1.6.0`；提交前仍需 capability 握手。
- 默认风险：`read_only`；仅生成计划时不产生草稿副作用。
- 输入事实：目标操作、新建或已有草稿、画布/FPS、素材探测结果、轨道与片段时间关系、期望证据。
- 确认点：计划编译无需确认；执行计划时由具体写入或外部操作绑定确认。
- 成功证据：`plan`；Schema 验证通过不等于草稿结构或真实剪映验证通过。
- 禁止行为：不得生成 Python 草稿脚本，不得调用外部 headless checkout，不得直接拼写未经 Schema 验证的私有 wire 字段。

## 核心规则

- 根 schema 为 `jianying-job/v2`，operation 为 create/edit/inspect/verify/publish/export/batch。
- 时间使用整数微秒；帧敏感位置同时遵守项目 FrameRate 量化结果。
- 新项目使用 `project.type = new`；已有草稿使用 `existing`，写入时必须提供隔离输出。
- 素材先 `media probe --json`，不要用设计时长替代实测事实。
- v1 输入只能放入 `compatibility` 信封，由 CLI 转换并返回字段级诊断。
- 未知 schema、破坏性版本或缺失 capability 必须结构化失败。

字段模型、操作选择和验证层级见 [references/workflow.md](references/workflow.md)。
可执行最小例见 [examples/minimal-job.json](examples/minimal-job.json)。

## 渐进式资料

- 首次执行先加载 [正常路径](examples/happy-path.md) 取得端到端顺序。
- 遇到失败或状态未知时加载 [失败恢复](examples/failure-recovery.md) 与 [错误恢复表](references/error-recovery.md)。
- 用户要求越权、覆盖或自动重试时加载 [边界拒绝](examples/boundary-refusal.md)。
- 交付前逐项完成 [验证清单](references/validation-checklist.md)，不得只凭计划或文件存在宣称完成。

## 快速开始与能力边界说明

什么时候使用？需要校验剪辑任务描述中的时间字段时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “校验剪辑任务描述中的时间字段，先只读检查。”
- “请对照两个版本，列出契约版本、字段类型和单位的差异。”
- “出现了‘微秒与毫秒混用’，先给修复建议，保留原件。”

- **擅长**　核对契约版本、字段类型和单位，比较版本差异，复查“微秒与毫秒混用”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对契约版本、字段类型和单位，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“微秒与毫秒混用”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对实际 schema 和片段总时长。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从契约版本、字段类型和单位开始。
3. **容易误判什么？**　微秒与毫秒混用。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　核对实际 schema 和片段总时长。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
