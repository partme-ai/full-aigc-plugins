---
name: image-factory-review
description: 需要对照原图检查包装文字是否准确时使用图像工厂的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“瓶身标了 250 mL，成品里像是 250 m1，怎么复核？” Use when a governed Factory round needs an independent dimensioned critique of its generated images, when convergence across rounds must be shown with named-dimension evidence, or when a single opaque advisory score cannot direct the next rewrite. Writes the machine-readable advisory document that `evaluate` and `optimize` consume; the user-facing verdict stays with `image-factory-judge`. 需要对照原图检查包装文字是否准确时使用。
---
> [中文示例 · 瓶身标了 250 mL，成品里像是 250 m1，怎么复核？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露未公开商品图、文件定位信息与人脸。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Independent dimensioned review

## When to use

Use this skill inside a governed Factory batch, after a round has artifacts and
before the next round is planned. It produces one thing: a dimensioned advisory
document for the round's `evaluate` step. It never generates images, never
spends the allowance, and never delivers a verdict to the user.

Do not use it for direct (Baoyu) generation, for approvals or receipts, or as a
second opinion on a batch that already has the user's decision. For presenting
results and capturing the user's decision, hand off to the
**`image-factory-judge`** skill and its conversation contract.

## Workflow

1. **Review in a separate context.** Take only three inputs: the round's
   artifacts, the requirements the plan declared for each item, and the previous
   round's critique when one exists. Do not read the conversation that produced
   the images, and do not score artifacts you generated yourself in this
   session. The review is only as independent as its inputs.

2. **Score named dimensions, not a mood.** For each item, record bounded
   per-dimension scores, each with a short gap statement that names observable
   evidence ("the mark reads amber, not the declared deep emerald"), together
   with the total score between 0 and 1. Write the advisory file in the object
   form the evaluator accepts:

   ```json
   {
     "item-01": {
       "score": 0.72,
       "reason": "close to the declared layout",
       "dimensions": [
         {"name": "character_identity", "score": 0.9, "evidence": "the left eyebrow scar and round glasses match the identity anchor"},
         {"name": "wardrobe", "score": 0.5, "evidence": "the coat is amber rather than the declared deep emerald"}
       ]
     }
   }
   ```

   A dimension whose statement names no observable evidence is left without
   evidence; the evaluator records it as incomplete, so it is reported but
   never counted as a gap. A missing dimension is honest; an invented one is
   not.

   For a series item, names are closed to `character_identity`, `wardrobe`,
   `prop_continuity`, `style`, `scene_state`, `text_absence`, and
   `aspect_ratio`. OCR, anatomy, identity similarity, and semantic continuity
   remain advisory observations; do not rewrite them as deterministic failures.

3. **Let the score fall.** Compare against the previous critique for
   consistency, but do not match or raise the previous total to appear
   consistent. When this round is worse, record the lower total; the drop is
   kept and reported as a regression. Do not settle for a flattering number.

4. **Stay inside the platform.** Every gap you record must be addressable by a
   different prompt or different reference images. Never record a gap whose fix
   requires a size, quality, background, image count, or model change, and
   never describe a further attempt that would start without an explicit
   instruction for that item.

5. **Stop at the document.** Hand the advisory file to the `evaluate` step of
   **`image-factory-judge`**. The deterministic gates, the human labels, and
   the user conversation stay there. This skill is part of the evidence chain,
   not of the conversation.

## Never do

- Never score artifacts you generated yourself, and never read the generation
  conversation as review input.
- Never present the critique, to the user or in the record, as a verdict. It is
  advisory: it cannot fail a batch and cannot outrank a human rejection.
- Never raise a total to keep continuity with a previous round when the images
  got worse.
- Never record a gap that requires a generation parameter this plugin does not
  control, and never describe an attempt that would occur without an explicit
  per-item instruction.
- Never copy the body of another skill; hand off by name.
- Never promise a visual match beyond what the recorded evidence shows.

## 快速开始与能力边界说明

什么时候使用？需要对照原图检查包装文字是否准确时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “对照原图检查包装文字是否准确，先只读检查。”
- “请对照两个版本，列出文字逐行对照、标记和外形比例的差异。”
- “出现了‘只凭缩略图判断小字’，先给修复建议，保留原件。”

- **擅长**　核对文字逐行对照、标记和外形比例，比较版本差异，复查“只凭缩略图判断小字”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对文字逐行对照、标记和外形比例，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只凭缩略图判断小字”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先放大关键区域并标记无法辨认处。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从文字逐行对照、标记和外形比例开始。
3. **容易误判什么？**　只凭缩略图判断小字。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　放大关键区域并标记无法辨认处。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
