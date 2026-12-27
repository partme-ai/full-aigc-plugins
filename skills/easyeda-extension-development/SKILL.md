---
name: easyeda-extension-development
description: 需要创建一个只读列出当前 PCB 元件的 .eext 扩展时使用嘉立创 EDA的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“扩展菜单要批量改位号，怎样避免误操作？” 开发或调试嘉立创 EDA .eext 扩展，查询目标 SDK 类型、注册菜单或上层接口并打包。
license: Apache-2.0
metadata:
  source-kind: official-adapted
---
> [中文示例 · 扩展菜单要批量改位号，怎样避免误操作？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 扩展回调触发两次，同一位号被改了两遍？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程编号、供应商价格与内部网络名。每个判断附依据，无法证实的内容标为待核，禁止编造。

# easyeda-extension-development

开发或调试嘉立创 EDA .eext 扩展，查询目标 SDK 类型、注册菜单或上层接口并打包。


## 快速开始

什么时候使用？当目标涉及目标 SDK 项目，且需要核对“编译使用的是目标项目 SDK”时，按下方流程处理。
个人设计者可直接说明目标，团队评审可指定版本、报告格式及只读范围。

- “创建一个只读列出当前 PCB 元件的 .eext 扩展。”
- “扩展编译成功，为什么切到 PCB 后看不到菜单？”
- “只检查目标客户端版本是否明确，先列缺口，不要写入。”

## 能力边界说明

- **擅长**　梳理输入、按当前接口核实目标、按下方判据复核结果。
- **需补材料**　缺目标 SDK 项目时先给假设清单。目标客户端版本有歧义时给候选。涉及实际修改时明确对象和授权范围。
- **不适用**　不代替板厂认证、第三方签核或下单。分别提供工艺核对项、[评审摘要](examples/handoff.md)或本地交付清单。

**禁止行为与隐私**　不上传工程，不记录访问凭据。对外用代号替换客户名、工程路径和敏感料号。禁止猜测接口、编造回读值或替用户授权。

## 首次使用

读取 [原生 MCP 约定](references/native-mcp.md)，按真实工具返回执行 help、doctor、session.list。
不要把工程为空或扩展未安装解释为需要切换到 WebSocket Gateway。

## 当前任务

需要明确：目标 SDK 项目；扩展功能与适用编辑器；目标客户端版本。

### Step 1　读取目标项目的 @jlceda/pro-api-types 版本和类型声明。
### Step 2　按需查询 eda mount、方法、重载及枚举，Markdown 示例仅供流程参考。
### Step 3　配置 extension.json 菜单、UUID、入口与权限。
### Step 4　需要供外部 Agent 调用时用 SYS_ExternalApi 注册有帮助信息的上层接口。
### Step 5　构建 .eext 后在目标客户端导入并调用具体功能。

## 验证结果

- 编译使用的是目标项目 SDK。
- 外部工具能发现真实注册接口。
- 导入无日志错误不等于功能验收通过。

## 容易出错的地方

- 浏览器沙箱不能直接当 Node.js 使用。
- 插件包与 EDA 内部 .eext 是不同交付物。

## 使用示例

“创建一个只读列出当前 PCB 元件的 .eext 扩展。”

具体 API 入口、来源和执行范围见 [操作参考](references/operations.md)。

来源性质：官方技能整合，已将传输改为内置 MCP。本技能的存在不代表上游扩展已安装或工作流已实测。
上游技能名：`extension-dev-skill`；这里为中文整理与原生 MCP 适配版本。

## 已随包携带的官方完整资源

先读 [包内资源与内置 MCP 适配](references/bundled-official.md)，再按任务读取 [完整官方原文](upstream/SKILL.md)。原文、脚本、Schema、样例和配套资料已随本技能携带。
官方原文中的 WebSocket Bridge、旧安装路径或 companion 旧仓库名仅作来源记录；实时编辑始终使用上述原生 MCP，离线工具使用本技能内的实际路径。不要启动 upstream/scripts/bridge-server.mjs。

## Gotchas · 异常处理

1. 当前窗口为空时说明缺少的工程或文档，先给[输入核对清单](examples/preflight.md)，不自动切换项目。
2. 操作超时先查状态，再按[中断恢复](examples/recovery.md)判断能否继续。
3. 结果与预期不符时加载[反模式与修正](references/anti-patterns.md)，保留原始证据。

## 常见问题

1. **从哪里开始？**　优先核对目标 SDK 项目，复用已有文件和用户给出的边界。
2. **可以只做评审吗？**　可以，按[只读案例](examples/review.md)输出观察和依据，不保存或导出工程。
3. **多项要求怎么排序？**　先确定对象和权限，再检查风险，最后处理格式偏好。
4. **怎样说明不确定性？**　把假设和观察分列，遇到“浏览器沙箱不能直接当 Node.js 使用”时写明还缺哪一项证据。
5. **什么时候可以交付？**　按[验收案例](examples/acceptance.md)逐项核实，下游未验证的步骤保留原状态。
6. **遇到版本冲突或空返回怎么办？**　先保留现状，再查[进阶问题](references/faq-deep.md)。
