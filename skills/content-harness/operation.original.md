---
name: content-harness
description: 需要将同一篇采访改写成两个渠道版本时使用内容工厂的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“选题已确认，引用数据还没找到来源，可以开始排版吗？” Content Factory's single plugin-local orchestration skill. Use for content production, editing, formatting, detection, delivery, or local Zhuque API Key setup. Resolve the requested task mode first, preserve supplied context, route only the stages needed for that mode, and leave canonical state/approval/delivery authority to the Runtime Kernel. 需要将同一篇采访改写成两个渠道版本时使用。
---
> [中文示例 · 选题已确认，引用数据还没找到来源，可以开始排版吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露联系人、真实评论人及后台统计截图。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Content Harness

Content Harness is the only plugin-local Skill. Vendor synchronization MUST NOT overwrite this directory.

## Responsibilities

1. Identify the requested run mode: `full`, `edit`, `format`, `detect`, `repurpose`, or `deliver`.
2. Preserve topic, sources, channel, locale, audience, goal, content revision and account references already supplied.
3. Resolve HostContext, SourceContext and ChannelIntent independently, then select a versioned ChannelProfile and ContentRecipe before channel-specific authoring. See [platform routing](references/platform-routing.md).
4. Produce a `ContentBrief` plus a bounded stage DAG using the runtime dispatcher.
5. Report genuinely missing inputs. Never invent facts, accounts, sources, preferences, approval, detection results or delivery state.
6. Hand candidate outputs to Runtime Kernel validation. A Skill cannot promote its own output to canonical state.

## Mode routes

| Mode | Required stages |
|---|---|
| full | brief → research → outline → write → fact-check → edit → visual-plan → format → review |
| edit | edit → fact-check → review |
| format | format → review |
| detect | detect → review |
| repurpose | repurpose → fact-check → format → review |
| deliver | delivery-preflight → approval → deliver → delivery-verify |

A simple request MUST NOT be inflated into the full pipeline. In particular, `format` does not authorize research, rewriting, paid detection or remote delivery.

## Missing-input policy

- `full`: require at least a topic or source reference.
- `edit`, `format`, `detect`, `repurpose`: require a content revision/reference.
- `deliver`: require content, channel and destination account.
- Missing inputs are returned in `missingInputs`; `assumptions` remains empty unless the user explicitly approved an assumption.

## Zhuque credential setup

When the user asks to configure the Zhuque API Key, open the bundled local setup page through `content_factory_zhuque_setup` if the MCP tool is available. In a source checkout, `npm run zhuque:setup` is the CLI fallback. Ask the user to enter the key in that page; never request, repeat, or place the key in chat, article files, or command arguments. `content_factory_zhuque_status` or `npm run zhuque:status` reports configuration presence only. A saved key does not prove API authentication or content detection; keep the normal consent, exact-revision, and real-response gates for `detect` mode.

## Authority boundary

The harness may choose methods and request stages, but the Runtime Kernel owns:
- immutable revisions and conflicts;
- claims and fact guards;
- budgets and credentials;
- AI content detection platform validity;
- trusted approval;
- delivery intent, recovery and readback verification.

Generated visual production is delegated to Image Factory. Channel/profile-aware strategy selection is added by CF-043–CF-050 without creating additional plugin-local Skills.

## 快速开始与能力边界说明

什么时候使用？需要将同一篇采访改写成两个渠道版本时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “将同一篇采访改写成两个渠道版本，先只读检查。”
- “请对照两个版本，列出原稿版本、渠道规范和事实依据的差异。”
- “出现了‘把发布账号误当作目标渠道’，先给修复建议，保留原件。”

- **擅长**　核对原稿版本、渠道规范和事实依据，比较版本差异，复查“把发布账号误当作目标渠道”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对原稿版本、渠道规范和事实依据，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把发布账号误当作目标渠道”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先分别绑定渠道、账号和待审稿。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从原稿版本、渠道规范和事实依据开始。
3. **容易误判什么？**　把发布账号误当作目标渠道。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　分别绑定渠道、账号和待审稿。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。


## 中文任务分流

先分清用户需要的是定位材料、选题计划、文案、编辑还是发布准备。只有请求实际写作时才生成候选稿，交付清单不表示已发布。
通用缺项案例只演示如何解释问题，不可把演示假设写入业务字段。缺失字段进入 `missingInputs`。除非用户明确同意，`assumptions` 保持为空。
