---
name: dreamina-design-use
description: 需要区分提示词创作与生成请求时使用即梦设计的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“只写三条产品短片提示词，暂时不用生成。” 当用户只说“做张图/做条视频/配个音”这类未指定入口的即梦创作请求时使用：在九个 Canvas CLI 入口、Prompt 创作技能与视频项目技能之间分诊并交接阶段；只做路由，不复制命令规范。端到端画布编排与生命周期报告用 dreamina-canvas-use。
license: Complete terms in LICENSE
---
> [中文示例 · 只写三条产品短片提示词，暂时不用生成。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 能把店铺图改成夜景再做推镜吗？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　为天猫详情页准备图像与短镜头方案时，先核对输入媒介与预期交付类型。在飞书表格中只填脱敏后的复核结论。
> **问**　要把已有海报里的气球改成星星，再做一段动画。　**示例答复**　先做局部图像编辑，锁住海报文字和版式。星星样式通过后再用新图做首帧，只给星星加轻微闪烁。
> [查看检查过程](references/examples.md#完整示范)　只要两段提示词时不调用生成服务。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露签名下载地址、账号名和私有产品图。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 即梦任务路由

## When to use · 适用情况
识别用户需要的产物和已有输入，选择最短操作链。使用 Canvas 作为新任务默认路径；明确要求旧版 dreamina CLI 时才交给冻结的 dreamina-cli 技能。

## Workflow · 操作流程
| 意图 | 唯一执行入口 |
|---|---|
| 安装、升级、PATH | dreamina-canvas-cli-setup |
| 登录、账户、刷新、退出 | dreamina-canvas-cli-auth |
| 文生图 | dreamina-canvas-cli-text2image |
| 图生图、放大 | dreamina-canvas-cli-image2image |
| 文生视频 | dreamina-canvas-cli-text2video |
| 单图、首尾帧、多模态视频 | dreamina-canvas-cli-ref2video |
| 语音旁白 | dreamina-canvas-cli-text2voice |
| 背景音乐 | dreamina-canvas-cli-text2audio |
| 画布、素材、时间轴、报价、查询、下载 | dreamina-canvas-cli |
| 个人/团队空间、导演台、节点删除/位置、工作流模板 | dreamina-canvas-cli（先核对当前版本与 schema） |
| 样片转正、视频超清、补帧 | dreamina-canvas-cli-ref2video |
| 图片抠图 | dreamina-canvas-cli-image2image |
| 参考视频到完整成片 | dreamina-video-production |

### Step 1：记录用户意图、输入、交付要求与已存在的身份。
### Step 2：只补齐缺失的安装/登录/素材条件，不重新执行已完成步骤。
### Step 3：将操作交给上表入口，按技能名称加载其规范。纯提示词需求交给对应 dreamina-prompt-*。
### Step 4：分别报告草稿、报价、已批准、已提交、终态和已验证文件；评估需要时交给 dreamina-video-evaluator。

## Rules · 执行规则
- 跨技能只按名称交接。安装缺失入口：`npx skills add full-aigc-skills/dreamina-skills --skill <skill-name>`。
- 不执行私有插件 Python API，不承担第二套参数和计费规则。
- 不将普通会员或本地登录状态等同于生成权限。

## Validation checklist · 验收清单
- [ ] 选择与输入和模式对应的唯一任务入口。
- [ ] 已有 submitId 走恢复，不重新生成。
- [ ] 最终结果包含产物验收和未完成阶段。

## Gotchas · 操作误区
- 单图参考属于 ref2video，不能臆造 i2v 模式。
- 视频制作依赖专门的项目工具，工具不可用时报告缺口。
- 编排不代替用户批准预算。

## Progressive disclosure（按需读取）

- 需要在九个 Canvas CLI 入口与 Prompt/视频项目技能之间分诊时，读取 [工作流契约](references/workflow-contract.md)。
- 遇到超时、已有 submitId 或恢复场景时，读取 [错误与恢复](references/error-recovery.md)。
- 交接前自检（唯一入口、无重复提交、含验收证据）时，读取 [验证清单](references/validation-checklist.md)。

## 不适用与边界

不适用于调用未安装的私有插件实现。Canvas 生成交给九个 CLI 入口；Prompt 创作与完整视频项目分别使用对应专业技能。

## 快速开始与能力边界说明

什么时候使用？需要区分提示词创作与生成请求时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “区分提示词创作与生成请求，先只读检查。”
- “请对照两个版本，列出用户交付目标和已有素材的差异。”
- “出现了‘只要文案却触发计费’，先给修复建议，保留原件。”

- **擅长**　核对用户交付目标和已有素材，比较版本差异，复查“只要文案却触发计费”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对用户交付目标和已有素材，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只要文案却触发计费”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先给提示词，生成另行确认。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从用户交付目标和已有素材开始。
3. **容易误判什么？**　只要文案却触发计费。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先给提示词，生成另行确认。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
