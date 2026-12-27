---
name: easyeda-format-skill
description: 需要解释这条 PCB_LINE 记录并按当前格式检查字段时使用嘉立创 EDA的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“两个项目都写着 EasyEDA，能共用一个解析器吗？” 读取或生成 EasyEDA 专业版原理图、PCB、符号、封装的底层记录，处理 DOCHEAD、ticket、Schema 和文档类型差异。
license: Apache-2.0
metadata:
  source-kind: official-adapted
---
> [中文示例 · 两个项目都写着 EasyEDA，能共用一个解析器吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 同一个坐标在两版文件里差十倍，可以统一除以十吗？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程编号、供应商价格与内部网络名。每个判断附依据，无法证实的内容标为待核，禁止编造。

# easyeda-format-skill

读取或生成 EasyEDA 专业版原理图、PCB、符号、封装的底层记录，处理 DOCHEAD、ticket、Schema 和文档类型差异。


## 快速开始

什么时候使用？当目标涉及目标版本与文档类型，且需要核对“DOCHEAD、CANVAS 适用域正确”时，按下方流程处理。
个人设计者可直接说明目标，团队评审可指定版本、报告格式及只读范围。

- “解释这条 PCB_LINE 记录并按当前格式检查字段。”
- “判断样本中的 CANVAS 记录是否放错了文档。”
- “只检查工程副本目录是否明确，先列缺口，不要写入。”

## 能力边界说明

- **擅长**　梳理输入、按当前接口核实目标、按下方判据复核结果。
- **需补材料**　缺目标版本与文档类型时先给假设清单。工程副本目录有歧义时给候选。涉及实际修改时明确对象和授权范围。
- **不适用**　不代替板厂认证、第三方签核或下单。分别提供工艺核对项、[评审摘要](examples/handoff.md)或本地交付清单。

**禁止行为与隐私**　不上传工程，不记录访问凭据。对外用代号替换客户名、工程路径和敏感料号。禁止猜测接口、编造回读值或替用户授权。

## 首次使用

读取 [原生 MCP 约定](references/native-mcp.md)，按真实工具返回执行 help、doctor、session.list。
不要把工程为空或扩展未安装解释为需要切换到 WebSocket Gateway。

## 当前任务

需要明确：目标版本与文档类型；需检查或生成的记录；工程副本目录。

### Step 1　先通过 doc.format 查询当前类型并读取官方字段定义。
### Step 2　明确 SCH_PAGE、PCB、SYMBOL 等文档域，按域选 Schema。
### Step 3　生成正确关联文档与记录边界，不从记忆猜字段。
### Step 4　执行与目标版本匹配的校验器；缺依赖时报告而不假称通过。
### Step 5　在工程副本中打开并回读对象与连接。

## 验证结果

- DOCHEAD、CANVAS 适用域正确。
- 记录结束符和 ID 合法。
- 实际对象与网表和目标一致。

## 容易出错的地方

- 同名 LINE 在不同文档类型中 Schema 不同。
- DELETE_DOC 载荷与原子记录删除不可互换；META 不能随意置空。

## 使用示例

“解释这条 PCB_LINE 记录并按当前格式检查字段。”

具体 API 入口、来源和执行范围见 [操作参考](references/operations.md)。

来源性质：官方技能整合，已将传输改为内置 MCP。本技能的存在不代表上游扩展已安装或工作流已实测。
上游技能名：`easyeda-format-skill`；这里为中文整理与原生 MCP 适配版本。

## 已随包携带的官方完整资源

先读 [包内资源与内置 MCP 适配](references/bundled-official.md)，再按任务读取 [完整官方原文](upstream/SKILL.md)。原文、脚本、Schema、样例和配套资料已随本技能携带。
官方原文中的 WebSocket Bridge、旧安装路径或 companion 旧仓库名仅作来源记录；实时编辑始终使用上述原生 MCP，离线工具使用本技能内的实际路径。不要启动 upstream/scripts/bridge-server.mjs。

## Gotchas · 异常处理

1. 当前窗口为空时说明缺少的工程或文档，先给[输入核对清单](examples/preflight.md)，不自动切换项目。
2. 操作超时先查状态，再按[中断恢复](examples/recovery.md)判断能否继续。
3. 结果与预期不符时加载[反模式与修正](references/anti-patterns.md)，保留原始证据。

## 常见问题

1. **从哪里开始？**　优先核对目标版本与文档类型，复用已有文件和用户给出的边界。
2. **可以只做评审吗？**　可以，按[只读案例](examples/review.md)输出观察和依据，不保存或导出工程。
3. **多项要求怎么排序？**　先确定对象和权限，再检查风险，最后处理格式偏好。
4. **怎样说明不确定性？**　把假设和观察分列，遇到“同名 LINE 在不同文档类型中 Schema 不同”时写明还缺哪一项证据。
5. **什么时候可以交付？**　按[验收案例](examples/acceptance.md)逐项核实，下游未验证的步骤保留原状态。
6. **遇到版本冲突或空返回怎么办？**　先保留现状，再查[进阶问题](references/faq-deep.md)。
