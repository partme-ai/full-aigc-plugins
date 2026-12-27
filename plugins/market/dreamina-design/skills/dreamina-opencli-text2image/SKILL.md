---
name: dreamina-opencli-text2image
description: 需要排查页面模型与请求模型不一致时使用即梦设计的此项技能。用户明确选择网页 OpenCLI 路径时使用，不跨入口重复提交。具体核对场景为“网页上一次出了四张图，我只想下载第三张。”普通会员没有可用的即梦客户端，需要通过浏览器桥接和 opencli 从文字生成图片时使用。确认工作区、订阅与额度，提交后核对生成历史。只写提示词时不生成。
license: Complete terms in LICENSE.txt
---
> [中文示例 · 网页上一次出了四张图，我只想下载第三张。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 网页文生图按了提交后页面刷新，历史里有同一句描述两次？](references/examples.md)
> **团队示例**　为天猫详情页准备图像与短镜头方案时，先核对输入媒介与预期交付类型。在飞书表格中只填脱敏后的复核结论。
> **问**　网页显示两个空间，我只想在个人空间做一张试图。　**示例答复**　目标限定为个人空间的一张静图。空间未切对就停在检查步骤，确认后按任务记录核对实际数量。
> [查看检查过程](references/examples.md#完整示范)　团队空间任务需要重新明确素材可见范围。
> [对照原始触发条件、命令与完整工作流](operation.original.md)。下方保留操作步骤，参数有疑问时查阅原文。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露签名下载地址、账号名和私有产品图。每个判断附依据，无法证实的内容标为待核，禁止编造。

# dreamina-opencli-text2image — 即梦文生图（opencli / 普通会员）

面向**未开通 dreamina CLI / 高级会员**、仅能用**即梦网页普通会员**能力的用户。本技能**只允许**调用 `opencli jimeng` 子命令，**禁止**调用 `dreamina` 或 `dreamina-cli-*` 执行类技能。

提示词由 `dreamina-prompt-text2image` 产出；本技能只负责 opencli 执行与会话管理。

## opencli jimeng 命令清单

| 子命令 | 作用 | 关键参数 / 输出 |
|--------|------|-----------------|
| `generate <prompt>` | 文生图 | `--model`、`--wait`、`--workspace`；列 `status`、`media_type`、`media_count`、`media_urls` |
| `generate-image2image <prompt>` | 图生图 | 必填 `--images`（逗号分隔路径，最多 10 张） |
| `history` | 最近作品 | `--limit`、`--workspace`、`--type`；列 `history_id`、`media_type`、`media_url` 等 |
| `new` | 新建 workspace | `--type`；列 `workspace_id`、`workspace_url`、`type` |
| `workspaces` | 工作区列表 | 列 `workspace_id`、`name`、`is_pinned`、`updated_at` |
| `user_credit` | 积分余额 | 列 `balance`、`vip_credit`、`gift_credit`、`purchase_credit` |
| `user_subscription` | 会员信息 | 列 `cur_vip_level`、`subscribe_type`、`end_time` 等 |
| `user_assets` | 资产库各 Tab | `--tab`、`--wait`；列 `tab`、`item_count`、`request_url` |

通用选项（各子命令）：`-f/--format`（table、plain、json 等）、`-v/--verbose`。策略：Cookie + Browser，域名 `jimeng.jianying.com`。

## 前置条件

1. 已安装 `opencli`，且 `opencli jimeng -h` 可列出上述四条子命令。
2. Chrome 已登录即梦，并安装 Browser Bridge（与 opencli 文档一致）。
3. 执行前用 `opencli jimeng history --limit 1` 或浏览器打开即梦，确认未掉线。

## 核心流程

```
1. PROMPT → dreamina-prompt-text2image 定稿并获用户确认
2. GEN    → opencli jimeng generate "<prompt>" [--model ...] [--wait ...]
3. CHECK  → 解析 status；timeout 时加大 --wait 或 history 对照
4. ORG    → 可选 new / workspaces 管理会话
```

## generate 用法

```bash
opencli jimeng generate "一只在星空下的猫"
opencli jimeng generate "赛博朋克城市夜景" --model high_aes_general_v50 --wait 60
opencli jimeng generate "水墨山水" --format json
```

| 参数 | 说明 |
|------|------|
| `prompt` | 位置参数，必填 |
| `--model` | 默认 `high_aes_general_v50`；可选 `high_aes_general_v42`（4.6）、`high_aes_general_v40`（4.0） |
| `--wait` | 等待出图秒数，默认 `40` |

`status` 为 `success` 时从 `media_urls` 取链接；`timeout` 时增加 `--wait` 或查 `history`；`failed` 时提示检查登录、积分（`user_credit`）或网页合规弹窗。

## 辅助命令

```bash
opencli jimeng history --limit 10
opencli jimeng new
opencli jimeng workspaces
```

## 与 dreamina-canvas-cli-text2image 的分工

| 用户条件 | 使用技能 |
|----------|----------|
| 仅有普通会员 / 无 dreamina CLI | **本技能**（仅 opencli） |
| 已安装 dreamina-canvas CLI | `dreamina-canvas-cli-text2image`（旧 `dreamina text2image` 于 2026-11 停止维护，勿再路由过去） |

## 智能体规范

- 不得建议安装 `dreamina` 或执行 `dreamina text2image`。
- 不得用 shell `while true` 死循环；等待由 `generate --wait` 在浏览器内完成。
- 不得在本技能内改写 prompt。

## Gotchas · 操作误区

1. `generate` 固定打开 `type=image` 文生图页；不含图生图、视频参数。
2. `--model` 以 `opencli jimeng generate -h` 为准；若网页未切换模型，以页面实际选项为准。
3. 中文 prompt 通常效果更好。
4. `history` 的 `status` 为 `completed` / `pending`，与 `generate` 的 `success` / `timeout` 字段不同，勿混用。

<!-- QUALITY_BASELINE_V1 -->
## When to use（什么时候使用）

当用户需要 **在明确输入、预算和交付约束后执行生成或写入操作** 时加载本技能。先从请求中提取目标、输入、约束、交付格式和验收标准；描述摘要为：Use when the user cannot use the dreamina CLI (standard non-VIP member) and must automate 即梦 text-to-image through opencli Browser Bridge on jimeng.jianying.com. Covers generate, history, new, workspaces, user_credit, user_assets, user_subscription. Does not use the dreamina CLI. Pair with dreamina-prompt-text2image for prompts.。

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

什么时候使用？需要排查页面模型与请求模型不一致时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “排查页面模型与请求模型不一致，先只读检查。”
- “请对照两个版本，列出模型选择、画幅和提示词的差异。”
- “出现了‘历史偏好覆盖本轮参数’，先给修复建议，保留原件。”

- **擅长**　核对模型选择、画幅和提示词，比较版本差异，复查“历史偏好覆盖本轮参数”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对模型选择、画幅和提示词，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“历史偏好覆盖本轮参数”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先以提交前页面状态逐项核对。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从模型选择、画幅和提示词开始。
3. **容易误判什么？**　历史偏好覆盖本轮参数。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　以提交前页面状态逐项核对。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
