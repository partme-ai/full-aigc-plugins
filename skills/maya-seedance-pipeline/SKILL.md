---
name: maya-seedance-pipeline
description: 需要为视频生成准备 Maya 预演素材时使用Maya的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“想用 Maya 预演做生成参考，哪个相机的画面能交？” Drive a Maya Playblast through the validated Dreamina 3D pipeline. Use when the user has a Maya scene and wants a Seedance 2.5 render from it. 需要为视频生成准备 Maya 预演素材时使用。
metadata:
  type: workflow
  plugin: maya-design
  source_dcc: maya-design
  status: experimental
---
> [中文示例 · 想用 Maya 预演做生成参考，哪个相机的画面能交？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工作室目录、项目代号与内部资产名。每个判断附依据，无法证实的内容标为待核，禁止编造。

# maya-seedance-pipeline

> **Experimental — runtime gate `NOT_RUN`.** This Skill preserves fixture and
> contract compatibility only. It is not part of the current production
> release because no licensed Maya runtime has passed end-to-end acceptance.

## When to use

The user explicitly requests the experimental Maya path and understands that
its runtime acceptance is `NOT_RUN`. Do not route ordinary production requests
here.

## Workflow

Identical to `blender-seedance-pipeline` (partme-blender-plugin), but:

1. **Source DCC.** `maya-design` — preview mode defaults to `local_video`.
2. **Restore state.** Confirm the Maya adapter reports
   `restoration.status == 'confirmed'`. Reject otherwise.
3. **Camera.** Maya cameras often have `*Shape` suffixes; pass through the
   user-supplied camera name verbatim.

All other steps (validate → capability → quote → approve → submit →
query → download + verify) match the Blender workflow.

## Ledger transitions

Same machine as the Blender workflow: `Draft → DccSelected →
PreviewSpecified → PreviewValidated → CapabilityResolved → Quoted →
Approved → Submitted → Querying → Completed | Failed | Unknown`.

## Never do

- Never reuse a previous Playblast if the user has touched the scene
  since it was generated — invalidate the preview hash and re-export.
- Never send Maya scene data to the design plugin.
- Never auto-approve a quote.

## 快速开始与能力边界说明

什么时候使用？需要为视频生成准备 Maya 预演素材时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “为视频生成准备 Maya 预演素材，先只读检查。”
- “请对照两个版本，列出序列帧率、尺寸和镜头范围的差异。”
- “出现了‘遗漏起始帧导致动作错位’，先给修复建议，保留原件。”

- **擅长**　核对序列帧率、尺寸和镜头范围，比较版本差异，复查“遗漏起始帧导致动作错位”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对序列帧率、尺寸和镜头范围，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“遗漏起始帧导致动作错位”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先比对镜头表和实际预览时长。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从序列帧率、尺寸和镜头范围开始。
3. **容易误判什么？**　遗漏起始帧导致动作错位。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　比对镜头表和实际预览时长。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
