---
name: blender-seedance-pipeline
description: 需要检查 3D 预演能否交给视频生成阶段时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“已有三维预演，怎么交给视频生成环节？” Drive a Blender preview through the validated Dreamina 3D pipeline. Use when the user has a Blender scene and wants a Seedance 2.5 render from it. 需要检查 3D 预演能否交给视频生成阶段时使用。
metadata:
  type: workflow
  plugin: blender-design
  source_dcc: blender-design
  status: stable
---
> [中文示例 · 已有三维预演，怎么交给视频生成环节？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# blender-seedance-pipeline

## When to use

The user wants a Dreamina 3D render from a Blender scene. Companion
`blender-design` is already installed.

## Workflow

### Automatic run policy

When the user provides one `auto_with_budget` envelope — approved reference
upload, model/resolution/duration preferences, a maximum charge, and
permission for one remote submission — perform the following workflow without
asking at every state transition. Resolve capability, validate the preview,
obtain and compare the quote, submit once only when it is within the cap,
query the recorded identifier, download, and independently verify the final
artifact. Return one final artifact inventory.

Stop and ask only when the quote exceeds the cap, a required reference was
not authorized for upload, a platform-mandated confirmation or web
prerequisite is pending, validation fails, or recovery would require another
paid submission. `interactive` retains the review at each gate; `review_only`
does not upload or submit.

Because Dreamina Design currently exposes no authoritative quote tool,
`auto_with_budget` stops at `QUOTE_UNAVAILABLE`. The user may instead approve
one fully specified `auto_exact_request`; that grants one submission only and
does not bypass the native paid-action approval in Dreamina Design.

1. **Inspect.** Call `inspect_scene(executable=blender-design_adapter,
   scene=<user_scene>)`. Reject if the scene cannot be inspected.
2. **Specify preview.** Collect user-approved camera, frame range, output
   path, and dimensions. Build a `PreviewSpec`.
3. **Export.** Call `request_preview_export(...)` with the user's prompt
   metadata embedded in the request payload. Independent re-hash is
   performed by the orchestrator — never trust the producer's declared
   sha256 alone.
4. **Validate.** Run `validate_artifact(receipt, current_file)` from
   `the dreamina-design plugin scripts/seedance_pipeline/handoff_validator.py`. On any error, transition the job to
   `Failed` with the classified `error_category`.
5. **Resolve readiness.** Use the `dreamina-design` MCP tools to call
   `dreamina_cli_status` and `dreamina_account`. On user action required, stop
   with the returned remediation.
6. **Bind request.** Build `QuoteInputs(prompt, model, resolution, ratio,
   duration)` and the validated preview reference. Record that an authoritative
   quote is unavailable; never synthesize one.
7. **Authorize.** Require `auto_exact_request` (or a future authoritative
   quote within `auto_with_budget`) plus reference-upload and one-submit flags.
8. **Submit.** Let the `dreamina-design` MCP tools call `dreamina_submit_video`; Dreamina
   Design obtains native approval internally. Persist `submit_id` before
   reporting `Submitted`.
9. **Query.** Let the `dreamina-design` MCP tools call `dreamina_query_task` for the stored
   identifier and approved download root. `Unknown` is query-only.
10. **Download + verify.** Re-hash the downloaded artifact and compare to
    the declared hash; reject on mismatch.

## Ledger transitions

Drive the job through `Draft → DccSelected → PreviewSpecified →
PreviewValidated → CapabilityResolved → Quoted → Approved → Submitted →
Querying → Completed | Failed | Unknown` exactly once each.

## Never do

- Never resubmit a job whose `design_submit_id` is already set.
- Never skip the preview validation gate.
- Never send DCC scene data to the design plugin — only the validated
  artifact reference (artifact_id + sha256), the user prompt, and the
  quote inputs.
- Never use `the dreamina-design fixture-only design_handoff.py` for a production route. It is a
  fixture-only compatibility harness for deterministic tests.

## 快速开始与能力边界说明

什么时候使用？需要检查 3D 预演能否交给视频生成阶段时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查 3D 预演能否交给视频生成阶段，先只读检查。”
- “请对照两个版本，列出预演帧序列、动作节奏和镜头时长的差异。”
- “出现了‘参考序列缺帧导致动作错位’，先给修复建议，保留原件。”

- **擅长**　核对预演帧序列、动作节奏和镜头时长，比较版本差异，复查“参考序列缺帧导致动作错位”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对预演帧序列、动作节奏和镜头时长，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“参考序列缺帧导致动作错位”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对照帧率和起止帧，先修正缺帧。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从预演帧序列、动作节奏和镜头时长开始。
3. **容易误判什么？**　参考序列缺帧导致动作错位。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对照帧率和起止帧，先修正缺帧。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
