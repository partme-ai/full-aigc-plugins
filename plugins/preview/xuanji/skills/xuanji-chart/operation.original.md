---
name: xuanji-chart
description: 需要核对娱乐图示中的符号与原结果时使用玄机的此项技能。仅供民俗娱乐，不提供专业判断或决策依据。具体核对场景为“两张娱乐盘面的同一日期为什么不同？” 娱乐向命盘可视化成象：把八字/紫微/奇门/塔罗的排盘结果转成命盘图、塔罗牌面图、罗盘仪轨图的成象提示词，经跨插件 handoff 交由 dreamina-canvas 或 comfy-design 生图。当用户想要 命盘图、牌面图、罗盘图、把排盘结果画出来，或成象后需进入质量环时使用。本技能不经手付费请求，仅供娱乐。
---
> [中文示例 · 两张娱乐盘面的同一日期为什么不同？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露真实生辰、地理位置与家庭关系。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 玄机 · 命盘成象（娱乐向）

## 提示词纪律（反概念艺术，硬约束）

成象目标是**图表/牌面级精确图**，不是艺术演绎。提示词必须：

- 写明图式："正俯视的仪表盘式命盘图""平铺正视角的塔罗牌面""俯视的黄铜罗盘仪轨图"。
- 列全要素清单（解象环照此打分）：盘面层数、宫位/牌位数量与排布、符号名称、配色基调、文字位置。
- **禁止**出现：concept art、概念艺术、艺术家演绎、电影感、氛围大图。

## 成象 handoff（二选一，按已安装者）

hand off to the **`dreamina-canvas-generate-image`** skill.
Install: `npx skills add full-aigc-plugins/dreamina-canvas-plugin --skill dreamina-canvas-generate-image`

备选：hand off to the **`comfy-generate-image`** skill.
Install: `npx skills add full-aigc-plugins/comfy-design-plugin --skill comfy-generate-image`

- 玄机不经手任何付费请求：报价、确认、提交、下载全部走宿主插件流程；失败不自动重提交。
- 生成图落盘 `.xuanji/`，然后 hand off to the **`xuanji-loop`** skill. Install: `npx skills add full-aigc-plugins/xuanji-plugin --skill xuanji-loop` 进入质量环。

## 优雅降级（无任何生图插件时）

纯文本照常完成：输出"文字版盘面"（宫位表/牌面描述），并提示可选安装：
`npx skills add full-aigc-plugins/xuanji-plugin --skill xuanji-chart` 已在；请安装 dreamina-canvas（`npx skills add full-aigc-plugins/dreamina-canvas-plugin --skill dreamina-canvas-generate-image`）以启用图像成象。**不得**因此中断解读。

## 边界

排盘数字必须来自对应科技能的脚本输出；成象只做"翻译"，不改任何数字。输出末尾附免责声明：本结果为传统术数的娱乐化演绎，仅供娱乐，不构成任何医疗、法律、投资或其他专业建议。

## Gotchas

1. **提示词里禁出现 concept art**：成象要的是图表/牌面级精确图，概念艺术话术会让整图跑偏。
2. **要素清单必须列全**：层数/宫位/符号/配色缺一项，解象环就在这项上反复扣分。
3. **排盘数字不二次创作**：图上的数字符号必须来自对应科技能的脚本输出。
4. **不经手付费**：报价、确认、重试全在宿主插件（dreamina-canvas/comfy-design），本技能只出提示词。

## When to Use / Boundary

- 什么时候用：用户想把排盘结果变成命盘图/牌面图/罗盘图，或成象后要进质量环。
- 不适用：未安装任何生图插件且用户拒绝安装（走优雅降级，不硬来）；修改排盘数字迁就画面（禁止）。

## Security

本技能不收集、不上传、不发送任何用户数据；无密钥、无凭据、无外部网络请求；抽取与校验全部由本地脚本完成。

## 快速开始与能力边界说明

什么时候使用？需要核对娱乐图示中的符号与原结果时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对娱乐图示中的符号与原结果，先只读检查。”
- “请对照两个版本，列出盘面字段、图示标注与原回执的差异。”
- “出现了‘生成图遗漏或替换关键文字’，先给修复建议，保留原件。”

- **擅长**　核对盘面字段、图示标注与原回执，比较版本差异，复查“生成图遗漏或替换关键文字”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对盘面字段、图示标注与原回执，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“生成图遗漏或替换关键文字”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先按结构化字段逐一核对。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从盘面字段、图示标注与原回执开始。
3. **容易误判什么？**　生成图遗漏或替换关键文字。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　按结构化字段逐一核对。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
