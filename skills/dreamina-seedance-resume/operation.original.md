---
name: dreamina-seedance-resume
description: 需要找回掉线前提交的生成任务时使用即梦设计的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“Seedance 收到回执但本地中途退出，如何避免重复计费？” Resume a paused Dreamina 3D job from its ledger state. Use when the user wants to continue an in-flight job without re-paying or re-exporting. 需要找回掉线前提交的生成任务时使用。
metadata:
  type: workflow
  plugin: dreamina-design
  status: stable
---
> [中文示例 · Seedance 收到回执但本地中途退出，如何避免重复计费？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露签名下载地址、账号名和私有产品图。每个判断附依据，无法证实的内容标为待核，禁止编造。

# dreamina-seedance-resume

## When to use

The user references an existing job id and wants to continue without
restarting local export or remote submission. The job ledger is the
single source of truth for what has already happened.

Use `McpDesignClient` for all Dreamina Design operations. Resume may call only
the typed status, account, submit, and query mappings; after a stored
`design_submit_id` exists it may call only the query mapping.

## Workflow

For a persisted `auto_with_budget` job, automatically resume only the safe
next state: capability/quote work before a submission, or query/download work
after its stored submit identifier. Never convert a budget stop, missing web
prerequisite, failed validation, `Unknown`, or failed job into a new paid
submission without a new user instruction.

1. **Load.** `JobLedger.read()` on the user's job file. If the file does
   not exist, stop and ask the user to specify a valid `job_id`.
2. **Map state → next action.**

   | Current state       | Next action                                                                 |
   |---------------------|------------------------------------------------------------------------------|
   | `Draft`             | ask the user to choose a companion DCC                                        |
   | `DccSelected`       | resume from the PreviewSpecified step                                         |
   | `PreviewSpecified`  | re-validate the existing preview receipt; on mismatch re-export              |
   | `PreviewValidated`  | resume capability resolution                                                  |
   | `CapabilityResolved`| resume quote (do not reuse a quote for inputs that have changed)              |
   | `Quoted`            | ask the user to confirm or reject the quote                                   |
   | `Approved`          | check `submit.design_submit_id` — if present, only query, never resubmit      |
   | `Submitted`         | only query the design plugin; never re-export or re-submit                   |
   | `Querying`          | continue polling                                                             |
   | `Completed`         | verify the on-disk artifact hash; if missing, transition to Failed           |
   | `Failed` / `Unknown`| ask the user to authorise a recovery action (re-quote / re-query / restart)  |

3. **Never repeat completed work.**
   - A `Completed` job must never be re-submitted or re-exported.
   - A `Submitted`/`Querying`/`Unknown` job must never be re-exported.
   - Only `Draft`, `DccSelected`, and `PreviewSpecified` may re-invoke the
     DCC adapter, and only if the on-disk artifact hash no longer matches.

Resume from persisted evidence, not a reconstructed identifier:

```json
{"state":"Querying","design_submit_id":"<stored-submit-id>","next_action":"query_only"}
```

## Never do

- Never auto-resubmit a paid action.
- Never silently rewrite history; append to the job ledger instead.
- Never invent a `design_submit_id`; the design plugin is the only source.

## 快速开始与能力边界说明

什么时候使用？需要找回掉线前提交的生成任务时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “找回掉线前提交的生成任务，先只读检查。”
- “请对照两个版本，列出任务标识、原账户空间与终态的差异。”
- “出现了‘因查不到结果而重复扣费’，先给修复建议，保留原件。”

- **擅长**　核对任务标识、原账户空间与终态，比较版本差异，复查“因查不到结果而重复扣费”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对任务标识、原账户空间与终态，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“因查不到结果而重复扣费”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先保留原标识并核查历史记录。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从任务标识、原账户空间与终态开始。
3. **容易误判什么？**　因查不到结果而重复扣费。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　保留原标识并核查历史记录。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
