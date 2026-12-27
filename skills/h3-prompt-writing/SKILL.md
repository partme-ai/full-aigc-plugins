---
name: h3-prompt-writing
description: 需要核对多模态提示中的引用标签时使用MiniMax的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“H3 首尾帧都是同一只杯子，怎么描述中间动作？”适用于编写 MiniMax H3 的视频提示词。确认文字、单图、首尾帧、末帧或全参考模式，列出实际存在的素材及每项用途。
compatibility: Portable to any agent that can read local files — no external API calls, MiniMax Hub tools, or proprietary runtime required. The agents/openai.yaml file only adds optional ChatGPT/Codex UI metadata; it does not restrict the skill to OpenAI agents.
---
> [中文示例 · H3 首尾帧都是同一只杯子，怎么描述中间动作？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 已有开头和结尾两帧，只需要写中间动作，怎么描述？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露请求头、声纹素材与临时下载链接。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 编写 MiniMax H3 的视频提示词

操作前必须阅读[完整操作说明、参数与原始示例](operation.original.md)。其中的路径均相对本技能，按原流程核对模式、授权和停止条件。仅咨询时可直接给判断依据。

## 操作顺序

1. **准备**　确认文字、单图、首尾帧、末帧或全参考模式，列出实际存在的素材及每项用途。
2. **处理**　基础模式读取 references/base-en.txt，全参考模式读取 references/ref-en.txt。按对应结构组织主体、动作、声音与参考关系，不混用格式。
3. **交付**　交付模式、参考顺序和可复制文本，复查声音要求与镜头节奏。仅编写描述时不运行生成命令。

## 快速开始与能力边界说明

什么时候使用？需要核对多模态提示中的引用标签时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对多模态提示中的引用标签，先只读检查。”
- “请对照两个版本，列出素材标签、关键帧和声音提示的差异。”
- “出现了‘同一标签指向多份素材’，先给修复建议，保留原件。”

- **擅长**　核对素材标签、关键帧和声音提示，比较版本差异，复查“同一标签指向多份素材”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对素材标签、关键帧和声音提示，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“同一标签指向多份素材”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先建立唯一引用表再检查提示词。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从素材标签、关键帧和声音提示开始。
3. **容易误判什么？**　同一标签指向多份素材。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　建立唯一引用表再检查提示词。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
