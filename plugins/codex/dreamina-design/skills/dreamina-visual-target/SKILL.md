---
name: dreamina-visual-target
description: 需要整理产品广告的视觉验收目标时使用即梦设计的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“把“更高级”改成可检查的视觉要求。” Obtain the target image for a visual-quality loop when the user has not supplied one — generate it with the approved paid image tool, or baseline-refine from an existing artifact so the target converges instead of diverging. Use when the user asks to "iterate to a target", has no reference image, says "帮我定个目标图", "生成目标图", "对标图", "target image", "goal image", or when a visual loop needs a target but `lock_target` has nothing to lock. Enforces the anti-concept-art discipline (the target is a screenshot-exact rendering to compare against, NOT a stylized interpretation) and fail-closed behavior without paid-generation approval. NEVER generates without the user's explicit approval — target generation is a paid submission. Do not use for judging (that is `dreamina-vision-judge`).
license: Complete terms in LICENSE.txt
---
> [中文示例 · 把“更高级”改成可检查的视觉要求。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 客户说商品图要清爽，怎么让两个人判断一致？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露签名下载地址、账号名和私有产品图。每个判断附依据，无法证实的内容标为待核，禁止编造。

# dreamina-visual-target — 目标素材获取

为视觉质量循环取得**目标素材**。目标是循环的对标锚点：评审按它与候选图比对，
目标的质量直接决定迭代上限。本技能只负责"把一个合格的目标锁定进循环"，
不负责评审（评审是 `dreamina-vision-judge`），也不负责执行生成轮次。

## 三条获取路径

按顺序判断，一次只走一条：

### 路径 A：用户已提供目标

用户给了目标图 → 直接校验后进入 `lock_target`，**不要**再生成。
这是唯一零付费的路径。

### 路径 B：已有产物，缺目标（基线精修）

用户已有一个产物或早期版本，但没给目标：

1. 取得当前产物的截图或文件作为**输入**；
2. 用图像生成（`dreamina_submit_image`，付费）以当前产物为输入生成**改进版**目标；
3. 目标必须保留原产物的主体与构图方向——是**收敛**，不是另一个方向。

跳过基线精修直接生成全新目标，会让目标与现有产物在主体、构图上漂移，
评审的四个维度同时大幅偏离，迭代难度反而更高。

### 路径 C：全新创作，无目标

不存在任何现有产物 → 直接用图像生成（付费）产出全新目标，
不需要先造一个基线。

## 反演绎纪律（必须遵守）

目标是**可逐项对照的成品呈现**，不是风格化诠释：

- ❌ 反例："一张概念艺术风格的奇幻城堡，氛围宏大" —— 这是艺术演绎，
  评审无法用它逐像素或逐区域比对；
- ✅ 正例："该城堡场景在最终引擎内的实拍截图：正面机位、主体居中、
  石材质感清晰、黄昏侧光" —— 构图、光照、材质、细节四个维度都可对照。

生成意图描述中避免把结果推向演绎风格的表述。纪律约束的是**意图类别**
（可对照成品 vs 风格化诠释），不维护禁用词表。

## 目标质量自检（锁定前）

- [ ] 目标与候选处于**同一呈现类别**（都是成品呈现，不是一个概念图对一个成品）
- [ ] 画幅可比（aspect 一致或接近，评审的构图维度才能比对）
- [ ] 逐项可对照：能指着目标的某个区域说出"这里应该是 X"

## 付费门禁（不可绕）

目标生成是一次**付费提交**，与 `dreamina-design-harness` §2 同一门禁：

- 必须先获得用户对该次生成的明确授权；
- 无授权、审批被拒、图像生成能力不可用 → **停下询问**，
  不静默降级为"无目标迭代"，不借用其他通道；
- 不自动重试。

## 来源记录（锁定时）

`lock_target` 的 `source` 字段必须如实记录：

```json
{"kind": "user_supplied"}
{"kind": "generated", "provider": "dreamina", "submit_id": "<真实提交标识>"}
{"kind": "existing_artifact"}
```

生成类目标必须携带真实 `submit_id`，使目标可审计。目标一经锁定不可被静默替换；
换目标 = 显式创建新目标版本。

## 与其他技能的衔接

- 拿到目标后 → `dreamina_visual_loop` 的 `lock_target` 锁定，再走
  `run_first_round` → `dreamina-vision-judge` 评审 → `record_judgement`；
- 评审结论如何交给修复实现 → 见 harness 的 `references/repair-delegation.md`。

## 快速开始与能力边界说明

什么时候使用？需要整理产品广告的视觉验收目标时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “整理产品广告的视觉验收目标，先只读检查。”
- “请对照两个版本，列出主体比例、色板和明确保留项的差异。”
- “出现了‘把参考图中的无关文字也当成目标’，先给修复建议，保留原件。”

- **擅长**　核对主体比例、色板和明确保留项，比较版本差异，复查“把参考图中的无关文字也当成目标”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对主体比例、色板和明确保留项，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把参考图中的无关文字也当成目标”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先拆开必保元素和可变风格。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从主体比例、色板和明确保留项开始。
3. **容易误判什么？**　把参考图中的无关文字也当成目标。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　拆开必保元素和可变风格。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
