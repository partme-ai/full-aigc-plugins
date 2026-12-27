---
name: dreamina-auto-seedance
description: 需要从分镜安排一轮样片生成时使用即梦设计的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“已有三维预演，上一轮提交后没拿到下载文件，能自动继续吗？” Automatically turn a validated DCC preview into an approved Seedance video through Dreamina Design MCP, with submit-once recovery and verified download. 需要从分镜安排一轮样片生成时使用。
---
> [中文示例 · 已有三维预演，上一轮提交后没拿到下载文件，能自动继续吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露签名下载地址、账号名和私有产品图。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Automatic Seedance Entry

Use when the user explicitly wants the validated Blender preview turned
into a final Seedance video automatically rather than opened in Jimeng Web.

## 能力边界说明

### ✅ 能做

- Validate the local preview receipt and current SHA-256.
- Discover live Dreamina capabilities/account readiness.
- Obtain action-time approval, submit once, query, download and verify.

### ⚠ 需要用户确认

- A paid request must have an exact model, resolution, duration and either an
  authoritative maximum-charge envelope or explicit `auto_exact_request`
  permission when Dreamina exposes no quote API.
- Dreamina authentication or Web compliance prerequisites may require user
  action.

### ❌ 超出范围

- Never send the `.blend` scene; send only the validated preview.
- Never resubmit after timeout or an unknown state.
- Never treat CLI exit zero or `querying` as Completed.

## Workflow

1. Require `PreviewValidated`; independently re-hash the local artifact.
2. Instantiate `McpDesignClient` over the host's MCP tool invoker. It may call
   only `dreamina_cli_status`, `dreamina_account`, `dreamina_submit_video`, and
   `dreamina_query_task`.
3. Build the exact `multimodal2video` request from live capability data.
4. Never invent a quote. If none is available, stop unless the exact request
   has `auto_exact_request` authorization; native paid-action approval still
   occurs inside `dreamina_submit_video`.
5. Call `dreamina_submit_video` once and persist its submit ID before reporting
   `Submitted`.
6. Call `dreamina_query_task` for the same ID until success, failure, or
   `Unknown`; unknown permits query-only recovery.
7. Download into the approved root, verify media metadata, bytes and SHA-256,
   then and only then transition to `Completed`.

The durable handoff must retain the real submit identifier:

```json
{"state":"Submitted","design_submit_id":"<provider-submit-id>","retry_allowed":false}
```

## Privacy

Keep account identity, credentials, approval material and local absolute paths
out of the cross-plugin ledger. Persist non-secret hashes, submit IDs, states,
timestamps and error categories only.

## 快速开始与能力边界说明

什么时候使用？需要从分镜安排一轮样片生成时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “从分镜安排一轮样片生成，先只读检查。”
- “请对照两个版本，列出镜头范围、参考素材和报价的差异。”
- “出现了‘直接对整部作品提交付费生成’，先给修复建议，保留原件。”

- **擅长**　核对镜头范围、参考素材和报价，比较版本差异，复查“直接对整部作品提交付费生成”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对镜头范围、参考素材和报价，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“直接对整部作品提交付费生成”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先列样片批次并等待明确批准。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从镜头范围、参考素材和报价开始。
3. **容易误判什么？**　直接对整部作品提交付费生成。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先列样片批次并等待明确批准。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
