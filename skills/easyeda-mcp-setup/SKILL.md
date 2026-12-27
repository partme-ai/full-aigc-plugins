---
name: easyeda-mcp-setup
description: 需要连接本地专业版，仅验证能否读取工程时使用嘉立创 EDA的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“本地工具端口拒绝连接，要改工程吗？” 连接或排查嘉立创 EDA 内置 MCP，诊断 macOS 启动 EPERM、会话为空和原生工具发现问题。
license: Apache-2.0
metadata:
  source-kind: extension-derived
---
> [中文示例 · 本地工具端口拒绝连接，要改工程吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 服务端口已响应但看不到任何图页，连接算正常吗？](references/examples.md)
> **运行前核对**　native_mcp.py　默认访问本机回环地址的 31637 端口。先验证本地端点和只读能力，另获许可才能启动编辑器或修改工程。不要公开会话标识。
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　给国内板厂准备打样前的工程审阅意见时，先核对工程修订与活动图页。在飞书表格中只填脱敏后的复核结论。
> **问**　本机 31637 拒绝连接，是否要重新建工程？　**示例答复**　连接被拒绝时还没读到工程。记录地址与错误，确认本机服务监听后再查页名，保留现有工程。
> [查看检查过程](references/examples.md#完整示范)　若能列页但选错了项目，改查文档标识。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程编号、供应商价格与内部网络名。每个判断附依据，无法证实的内容标为待核，禁止编造。

# easyeda-mcp-setup · 连接本地专业版，仅验证能否读取工程

连接或排查嘉立创 EDA 内置 MCP，诊断 macOS 启动 EPERM、会话为空和原生工具发现问题。


## 快速开始

什么时候使用？当目标涉及已安装客户端的位置，且需要核对“服务名为 JLCEDA Pro 或 EasyEDA Pro”时，按下方流程处理。
个人设计者可直接说明目标，团队评审可指定版本、报告格式及只读范围。

- “连接本地专业版，仅验证能否读取工程。”
- “客户端已启动，为什么工具列表有 help 却读不到工程？”
- “只检查期望只读验证的工程是否明确，先列缺口，不要写入。”

## 能力边界说明

- **擅长**　梳理输入、按当前接口核实目标、按下方判据复核结果。
- **需补材料**　缺已安装客户端的位置时先给假设清单。期望只读验证的工程有歧义时给候选。涉及实际修改时明确对象和授权范围。
- **不适用**　不代替板厂认证、第三方签核或下单。分别提供工艺核对项、[评审摘要](examples/handoff.md)或本地交付清单。

**禁止行为与隐私**　不上传工程，不记录访问凭据。对外用代号替换客户名、工程路径和敏感料号。禁止猜测接口、编造回读值或替用户授权。

## 首次使用

读取 [原生 MCP 约定](references/native-mcp.md)，按真实工具返回执行 help、doctor、session.list。
不要把工程为空或扩展未安装解释为需要切换到 WebSocket Gateway。

## 当前任务

需要明确：已安装客户端的位置；本机 MCP 地址；期望只读验证的工程。

### Step 1　先用原生 MCP initialize/tools/list 确认服务身份。
### Step 2　调用 help 后查询 doctor 与 session.list。
### Step 3　macOS 直接启动出现文稿权限对话框时，显式使用 LaunchServices 启动原生 HTTP 服务。
### Step 4　只读查询选定会话的当前工程与文档。
### Step 5　记录客户端版本、桥接状态和实际返回，不为 null 伪造项目。

## 验证结果

- 服务名为 JLCEDA Pro 或 EasyEDA Pro。
- bridge connected 与 versionMatch 分别检查。
- 保留原有宿主配置。

## 容易出错的地方

- 不得靠增加 timeout 掩盖原生权限对话框。
- 不要同时安装 Gateway 路径来替代原生 MCP 故障定位。

## 使用示例

“连接本地专业版，仅验证能否读取工程。”

具体 API 入口、来源和执行范围见 [操作参考](references/operations.md)。

来源性质：从官方扩展与接口提炼的领域工作流。本技能的存在不代表上游扩展已安装或工作流已实测。

## 本地诊断脚本

脚本支持 start、doctor、sessions、current-project、api-help；没有任意工程写入入口。
使用当前已加载技能目录中的脚本；挂载型宿主可使用：

```bash
python3 -B /mnt/skills/user/easyeda-mcp-setup/scripts/native_mcp.py doctor
python3 -B /mnt/skills/user/easyeda-mcp-setup/scripts/native_mcp.py current-project --session 实际会话ID
```

普通文件系统宿主请换成当前加载目录的绝对路径。默认地址为
`http://127.0.0.1:31637/mcp`；可用 --endpoint 指定其他 loopback 地址。
仅当用户要求启动服务时运行 start；它不安装客户端、不更改系统权限、不打开工程。

## Gotchas · 异常处理

1. 当前窗口为空时说明缺少的工程或文档，先给[输入核对清单](examples/preflight.md)，不自动切换项目。
2. 操作超时先查状态，再按[中断恢复](examples/recovery.md)判断能否继续。
3. 结果与预期不符时加载[反模式与修正](references/anti-patterns.md)，保留原始证据。

## 常见问题

1. **从哪里开始？**　优先核对已安装客户端的位置，复用已有文件和用户给出的边界。
2. **可以只做评审吗？**　可以，按[只读案例](examples/review.md)输出观察和依据，不保存或导出工程。
3. **多项要求怎么排序？**　先确定对象和权限，再检查风险，最后处理格式偏好。
4. **怎样说明不确定性？**　把假设和观察分列，遇到“不得靠增加 timeout 掩盖原生权限对话框”时写明还缺哪一项证据。
5. **什么时候可以交付？**　按[验收案例](examples/acceptance.md)逐项核实，下游未验证的步骤保留原状态。
6. **遇到版本冲突或空返回怎么办？**　先保留现状，再查[进阶问题](references/faq-deep.md)。
