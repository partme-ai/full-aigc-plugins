---
name: dreamina-opencli-text2video
description: 需要复核网页视频生成提交回执时使用即梦设计的此项技能。用户明确选择网页 OpenCLI 路径时使用，不跨入口重复提交。具体核对场景为“网页提交了视频，切换工作区后看不到进度。”即梦普通会员需要用 opencli 将文字制作成视频时使用。先确认运动描述、工作区和额度，再按视频模式提交并核对历史，不调用原生客户端。
license: Complete terms in LICENSE.txt
---
> [中文示例 · 网页提交了视频，切换工作区后看不到进度。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 网页视频进度到 100%，为什么还不能下载？](references/examples.md)
> **团队示例**　为天猫详情页准备图像与短镜头方案时，先核对输入媒介与预期交付类型。在飞书表格中只填脱敏后的复核结论。
> **问**　网页提示生成中，历史里暂时没有成片，要再点一次吗？　**示例答复**　不要再点。保留当前任务标识，等待状态稳定后在同一空间查视频历史。只有确认未受理才讨论重提。
> [查看检查过程](references/examples.md#完整示范)　若实际任务是图生视频，回查网页首帧模式。
> [对照原始触发条件、命令与完整工作流](operation.original.md)。下方保留操作步骤，参数有疑问时查阅原文。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露签名下载地址、账号名和私有产品图。每个判断附依据，无法证实的内容标为待核，禁止编造。

# dreamina-opencli-text2video — 即梦文生视频（opencli / 普通会员）

面向**无 dreamina CLI** 的普通会员。仅允许 `opencli jimeng` 子命令，**禁止** `dreamina text2video`、`query_result` 及 `dreamina-cli-text2video`。

视频 prompt 由 `dreamina-prompt-text2video` 提供；执行使用 `opencli jimeng generate-video`（`type=video` 工作台 DOM 自动化）。

## opencli 命令

| 子命令 | 用途 |
|--------|------|
| `generate-video <prompt>` | 文生视频（默认 `--wait=120`） |
| `generate-image2video <prompt>` | 图生视频（必填 `--image` 单张参考图） |
| `generate-audio` / `generate-digital-human` / `generate-action-copy` | 配音 / 数字人 / 动作模仿 |
| `history` | `--type=video` 核对作品 |
| `new --type=video` / `workspaces` | 会话管理 |
| `user_credit` | 积分检查 |

无 dreamina 的 `--duration`、`--model_version=seedance*` 等参数。

## 核心流程

```
1. PROMPT  → dreamina-prompt-text2video
2. SESSION → 可选 opencli jimeng new --type=video
3. GEN     → opencli jimeng generate-video "<prompt>" [--workspace ...] [--wait 180]
4. VERIFY  → opencli jimeng history --limit N --type=video
```

## 允许的 opencli 示例

```bash
opencli jimeng generate-video "镜头缓慢推进，橘猫跳下沙发" --wait=180
opencli jimeng new --type=video
opencli jimeng history --limit 10 --type=video --format json
opencli jimeng user_credit
```

## 禁止事项

- 不得使用 dreamina CLI 提交或轮询视频任务。
- 不得用 `generate`（`type=image`）冒充视频生成。

## 与 dreamina-canvas-cli-text2video 的分工

已安装 dreamina-canvas CLI 的用户使用 `dreamina-canvas-cli-text2video`（旧 `dreamina text2video` 于 2026-11 停止维护，勿再路由过去）；本技能读者**不得**改用 dreamina。

## 智能体规范

- 视频耗时长：多次 `history` 属正常，禁止 shell 死循环；由智能体分轮调用 `history`。
- 时长与动作复杂度匹配（见 prompt 技能）；网页侧由用户选择秒数。
- 积分不足、合规拦截在网页提示，opencli 无法 `user_credit` 查询。

## Gotchas · 操作误区

1. `history` 列主要为图生历史接口字段，视频条目以网页实际展示为准；无记录时以用户浏览器状态为准。
2. 普通会员以网页套餐与排队为准，与 dreamina VIP 队列无关。
3. 首尾帧 / 多分镜须网页操作；单图图生视频用 `generate-image2video --image`。

<!-- QUALITY_BASELINE_V1 -->
## When to use（什么时候使用）

当用户需要 **在明确输入、预算和交付约束后执行生成或写入操作** 时加载本技能。先从请求中提取目标、输入、约束、交付格式和验收标准；描述摘要为：Use when the user is a standard member without the dreamina CLI and needs 即梦 text-to-video through opencli jimeng. Covers generate-video (type=video), history, new, workspaces, and account commands. Pair with dreamina-prompt-text2video for motion prompts. Never invoke dreamina or jimeng-cli execution skills.。

## Rules · 执行规则

- 先读后写：先确认当前状态与真实能力，再执行会改变外部状态的动作。
- 权限最小化：只使用完成当前步骤所需的文件、工具、账户与网络范围。
- 证据优先：运行结果、资源 ID、版本、哈希或测试输出缺失时，明确标记为 `NOT_VERIFIED`。
- 幂等优先：保留请求标识与阶段状态；结果不明确时先查询，不进行盲目重试。
- 隐私安全：日志、示例、回执和错误信息不得包含 token、cookie、密钥或个人敏感数据。

## Workflow · 操作流程

### Step 1：澄清意图

确认本技能是否匹配目标；若只是相邻需求，交给更精确的技能。
### Step 2：执行预检

校验输入、模型/工具能力、输出路径、预算上限和审批状态；任一关键条件未知时停止在只读阶段。
### Step 3：形成计划

列出将调用的工具、会改变的对象、成功标准以及失败后的安全退出方式。
### Step 4：执行动作

按一次批准执行并记录请求标识；模糊结果先查询而不是重提；每个外部调用均保留可关联的状态或回执。
### Step 5：验证交付

验证产物存在性、格式、哈希/标识、成本状态和质量门禁，并把事实、推断和未验证项分开陈述。

## Validation checklist · 验收清单

- [ ] 技能触发条件与用户意图一致，没有把相邻任务误路由到本技能。
- [ ] 输入、目标对象、版本和输出位置均已明确，且没有使用猜测值替代必填值。
- [ ] 所有写入、付费、发布或不可逆动作都在用户授权范围内。
- [ ] 结果已用独立检查验证；仅有“命令成功”或“文件存在”不算完整验收。
- [ ] 输出包含实际证据、失败/跳过项、剩余风险和可执行的下一步。

## Gotchas · 复核误区

1. **把计划当结果**：文档或提示词不等于真实执行；必须标明实际运行层级。
2. **错误重试**：超时或响应丢失可能已经产生远端状态，先查询再决定是否重试。
3. **隐式扩大范围**：批量、全量、发布、覆盖和付费不是普通读写的自然延伸。
4. **版本漂移**：引用外部资源时记录版本、tag 或提交；不要把可变分支当发布证据。
5. **证据过期**：缓存、旧截图和历史测试不能证明当前环境；在交付前刷新关键证据。

## 不适用与边界

付费、发布、覆盖、上传或外部写入必须使用当前任务的显式授权；不自动扩大次数和预算。 如果请求需要别的技能，不复制其正文；按技能名称进行交接，并保留当前任务上下文。

## Progressive disclosure · 按需查阅

- 需要确定输入/输出、状态和授权点时，读取 `references/workflow-contract.md`。
- 需要交付前自检时，读取 `references/validation-checklist.md`。
- 遇到超时、部分成功或恢复场景时，读取 `references/error-recovery.md`。
- 首次运行、拒绝越权和失败恢复分别参考 `examples/happy-path.md`、`examples/boundary-refusal.md`、`examples/failure-recovery.md`。

## 快速开始与能力边界说明

什么时候使用？需要复核网页视频生成提交回执时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “复核网页视频生成提交回执，先只读检查。”
- “请对照两个版本，列出提交时间、任务编号与进度的差异。”
- “出现了‘把页面跳转当作生成成功’，先给修复建议，保留原件。”

- **擅长**　核对提交时间、任务编号与进度，比较版本差异，复查“把页面跳转当作生成成功”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对提交时间、任务编号与进度，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把页面跳转当作生成成功”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先到原任务记录核对状态。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从提交时间、任务编号与进度开始。
3. **容易误判什么？**　把页面跳转当作生成成功。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　到原任务记录核对状态。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
