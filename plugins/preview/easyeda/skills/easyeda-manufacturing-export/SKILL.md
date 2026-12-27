---
name: easyeda-manufacturing-export
description: "从已核对的 EasyEDA PCB 导出 Gerber、钻孔、BOM、贴片坐标或 STEP，并检查制造包完整性。"
license: Apache-2.0
metadata:
  source-kind: extension-derived
---

# easyeda-manufacturing-export

从已核对的 EasyEDA PCB 导出 Gerber、钻孔、BOM、贴片坐标或 STEP，并检查制造包完整性。


## 快速开始

什么时候使用？当目标涉及目标 PCB 和输出目录，且需要核对“铜层、板框和钻孔完整”时，按下方流程处理。
个人设计者可直接说明目标，团队评审可指定版本、报告格式及只读范围。

- “导出当前板的 Gerber、钻孔、BOM 和贴片坐标到新目录。”
- “检查发给板厂的文件是否缺底层和钻孔。”
- “只检查单位、层及钻孔选项是否明确，先列缺口，不要写入。”

## 能力边界说明

- **擅长**　梳理输入、按当前接口核实目标、按下方判据复核结果。
- **需补材料**　缺目标 PCB 和输出目录时先给假设清单。单位、层及钻孔选项有歧义时给候选。涉及实际修改时明确对象和授权范围。
- **不适用**　不代替板厂认证、第三方签核或下单。分别提供工艺核对项、[评审摘要](examples/handoff.md)或本地交付清单。

**禁止行为与隐私**　不上传工程，不记录访问凭据。对外用代号替换客户名、工程路径和敏感料号。禁止猜测接口、编造回读值或替用户授权。

## 首次使用

读取 [原生 MCP 约定](references/native-mcp.md)，按真实工具返回执行 help、doctor、session.list。
不要把工程为空或扩展未安装解释为需要切换到 WebSocket Gateway。

## 当前任务

需要明确：目标 PCB 和输出目录；制板或贴片所需格式；单位、层及钻孔选项。

### Step 1　确认目标板及当前保存状态，不静默保存未授权修改。
### Step 2　查询 getGerberFile、getBomFile、getPickAndPlaceFile 等当前签名。
### Step 3　分别生成请求的文件，拒绝 undefined 或空结果。
### Step 4　写入授权输出位置并检查实际文件与压缩包。
### Step 5　预览层、钻孔、板框和坐标，报告遗漏。

## 验证结果

- 铜层、板框和钻孔完整。
- BOM 位号与贴片坐标一致。
- 文件可以重新读取和预览。

## 容易出错的地方

- JSON-RPC 成功不代表 File 对象有效。
- 自定义 objects/layers 可能误删必要制造数据。

## 使用示例

“导出当前板的 Gerber、钻孔、BOM 和贴片坐标到新目录。”

具体 API 入口、来源和执行范围见 [操作参考](references/operations.md)。

来源性质：从官方扩展与接口提炼的领域工作流。本技能的存在不代表上游扩展已安装或工作流已实测。

## Gotchas · 异常处理

1. 当前窗口为空时说明缺少的工程或文档，先给[输入核对清单](examples/preflight.md)，不自动切换项目。
2. 操作超时先查状态，再按[中断恢复](examples/recovery.md)判断能否继续。
3. 结果与预期不符时加载[反模式与修正](references/anti-patterns.md)，保留原始证据。

## 常见问题

1. **从哪里开始？**　优先核对目标 PCB 和输出目录，复用已有文件和用户给出的边界。
2. **可以只做评审吗？**　可以，按[只读案例](examples/review.md)输出观察和依据，不保存或导出工程。
3. **多项要求怎么排序？**　先确定对象和权限，再检查风险，最后处理格式偏好。
4. **怎样说明不确定性？**　把假设和观察分列，遇到“JSON-RPC 成功不代表 File 对象有效”时写明还缺哪一项证据。
5. **什么时候可以交付？**　按[验收案例](examples/acceptance.md)逐项核实，下游未验证的步骤保留原状态。
6. **遇到版本冲突或空返回怎么办？**　先保留现状，再查[进阶问题](references/faq-deep.md)。
