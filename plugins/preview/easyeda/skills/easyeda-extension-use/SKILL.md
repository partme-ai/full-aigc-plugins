---
name: easyeda-extension-use
description: 需要使用已安装的 EasyEDA MCP 扩展，只读检查当前工程和原理图器件时使用嘉立创 EDA的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“装了扩展却找不到导出按钮。” 通过嘉立创 EDA 内置 MCP 调用 EasyEDA MCP 的 .eext 领域接口，发现能力、只读检查工程，并按授权设计、布线和导出。
license: Apache-2.0
metadata:
  source-kind: extension-derived
---
> [中文示例 · 装了扩展却找不到导出按钮。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 扩展按钮在原理图可用，切到 PCB 就灰了？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　给国内板厂准备打样前的工程审阅意见时，先核对工程修订与活动图页。在飞书表格中只填脱敏后的复核结论。
> **问**　插件菜单出现了，但当前文档选项是空的。　**示例答复**　先切到一张已保存的受支持图页，重开面板核对页名。仍为空就保留版本与脱敏日志，暂停写入。
> [查看检查过程](references/examples.md#完整示范)　若要新增一种文档支持，转扩展开发。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程编号、供应商价格与内部网络名。每个判断附依据，无法证实的内容标为待核，禁止编造。

# easyeda-extension-use · 使用已安装的 EasyEDA MCP 扩展，只读检查当前工程和原理图器件

通过嘉立创 EDA 内置 MCP 调用 EasyEDA MCP 的 .eext 领域接口，发现能力、只读检查工程，并按授权设计、布线和导出。


## 快速开始

什么时候使用？当目标涉及目标会话及已安装的 easyeda-mcp 扩展，且需要核对“已确认内部扩展 UUID、版本、启用状态与接口目录”时，按下方流程处理。
个人设计者可直接说明目标，团队评审可指定版本、报告格式及只读范围。

- “使用已安装的 EasyEDA MCP 扩展，只读检查当前工程和原理图器件。”
- “扩展能看到菜单，为什么查询接口仍返回权限不足？”
- “只检查只读、工程修改或输出文件的授权范围是否明确，先列缺口，不要写入。”

## 能力边界说明

- **擅长**　梳理输入、按当前接口核实目标、按下方判据复核结果。
- **需补材料**　缺目标会话及已安装的 easyeda-mcp 扩展时先给假设清单。只读、工程修改或输出文件的授权范围有歧义时给候选。涉及实际修改时明确对象和授权范围。
- **不适用**　不代替板厂认证、第三方签核或下单。分别提供工艺核对项、[评审摘要](examples/handoff.md)或本地交付清单。

**禁止行为与隐私**　不上传工程，不记录访问凭据。对外用代号替换客户名、工程路径和敏感料号。禁止猜测接口、编造回读值或替用户授权。

## 首次使用

读取 [原生 MCP 约定](references/native-mcp.md)，按真实工具返回执行 help、doctor、session.list。
不要把工程为空或扩展未安装解释为需要切换到 WebSocket Gateway。

## 当前任务

需要明确：目标会话及已安装的 easyeda-mcp 扩展；目标工程和活动文档的真实 UUID；只读、工程修改或输出文件的授权范围。

### Step 1　先确认 functions 中 easyeda-mcp 已启用，不把 Agent 插件安装视为 .eext 已安装。
### Step 2　先查询 doc.external 的 easyedaMcp 组；BRIDGE_NOT_READY 时通过 invoke 调用 eda.sys_Help.help("external","easyedaMcp")。
### Step 3　用 invoke 调用 external.easyedaMcp.getCapabilities({}) 和 inspectProject({})，逐层检查返回值。
### Step 4　no_project 表示没有工程，project_only 表示工程已打开但没有活动图页；修改需要明确 projectUuid 和 documentUuid。
### Step 5　根据任务调用已发现的领域接口；修改模式由用户在 EDA 确认，参数不能开启权限。
### Step 6　用器件、引脚、网表和 DRC 回读；导出检查真实文件，超时后先核对已发生的变化。

## 验证结果

- 已确认内部扩展 UUID、版本、启用状态与接口目录。
- 只读任务没有调用工程修改、保存或制造导出。
- 工程、文档、对象和实际输出分别验证。

## 容易出错的地方

- doc.external 在某些主页 render 不可用，不能据此认为实际 external 接口断开。
- 原理图坐标为 10mil、PCB 为 mil，创建返回值不等于电气或制造通过。
- filesystem 需要客户端外部交互权限；保存窗口取消不能报告为落盘成功。

## 使用示例

“使用已安装的 EasyEDA MCP 扩展，只读检查当前工程和原理图器件。”

具体 API 入口、来源和执行范围见 [操作参考](references/operations.md)。

来源性质：从官方扩展与接口提炼的领域工作流。本技能的存在不代表上游扩展已安装或工作流已实测。

先读 [内部扩展调用](references/eext-integration.md)，包含 14 个领域接口与实测帮助查询替代路径。

## Gotchas · 异常处理

1. 当前窗口为空时说明缺少的工程或文档，先给[输入核对清单](examples/preflight.md)，不自动切换项目。
2. 操作超时先查状态，再按[中断恢复](examples/recovery.md)判断能否继续。
3. 结果与预期不符时加载[反模式与修正](references/anti-patterns.md)，保留原始证据。

## 常见问题

1. **从哪里开始？**　优先核对目标会话及已安装的 easyeda-mcp 扩展，复用已有文件和用户给出的边界。
2. **可以只做评审吗？**　可以，按[只读案例](examples/review.md)输出观察和依据，不保存或导出工程。
3. **多项要求怎么排序？**　先确定对象和权限，再检查风险，最后处理格式偏好。
4. **怎样说明不确定性？**　把假设和观察分列，遇到“doc.external 在某些主页 render 不可用，不能据此认为实际 external 接口断开”时写明还缺哪一项证据。
5. **什么时候可以交付？**　按[验收案例](examples/acceptance.md)逐项核实，下游未验证的步骤保留原状态。
6. **遇到版本冲突或空返回怎么办？**　先保留现状，再查[进阶问题](references/faq-deep.md)。
