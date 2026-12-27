---
name: maya-harness
description: '需要核查 Maya 场景的预览交付条件时使用Maya的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“绑定检查通过了，动画预演还缺什么？” Maya calling spec: the read-only preflight and diagnostics boundary, MAYA_LOCATION resolution, reversible Playblast discipline, and the honest no-runtime posture. Read this before any Maya task. 需要核查 Maya 场景的预览交付条件时使用。'
---
> [中文示例 · 绑定检查通过了，动画预演还缺什么？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 预演文件生成了，恢复现场检查却失败，能继续交接吗？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工作室目录、项目代号与内部资产名。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Maya 调用规范

执行通道：`scripts/` 下的确定性脚本（`maya_preflight.py` / `maya_diagnostics.py` /
`maya_bridge.py` / `maya_runner.py`）。**本插件无 MCP 服务器**——全部经脚本驱动。

## 1. 凭据与环境

- `MAYA_LOCATION`：Maya 安装位置（env/userConfig/默认探测三路）。
- **本机未装 Maya 时如实降级**：仅可运行只读预检（`maya_preflight`）与诊断；
  场景检查/Playblast 不可用，不要假装能跑。

## 2. 硬规则（来自上游验证记录）

- Playblast 不可逆动作需要显式授权；恢复路径先于提交。
- 场景自会话上次接触后被改动 → 旧预览作废（哈希失效），必须重新导出。
- 相机名带 `*Shape` 后缀时按用户原样传递，不自行规范。

## 3. 标准工作流

1. `maya_preflight` 只读预检（安装位置/Python/运行前置）。
2. `maya_inspect` 场景巡检 → `maya_export_preview` Playblast。
3. 出片交接走 `maya-seedance-pipeline`（volcengine/minimax 出片）。

## 4. 纪律

- 运行时声明必须来自实测（preflight 输出），"应该装了"不算数。
- 诊断失败原文上报；不编造 Maya 行为。

## 快速开始与能力边界说明

什么时候使用？需要核查 Maya 场景的预览交付条件时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核查 Maya 场景的预览交付条件，先只读检查。”
- “请对照两个版本，列出会话、场景单位和活动相机的差异。”
- “出现了‘导出时使用错误机位’，先给修复建议，保留原件。”

- **擅长**　核对会话、场景单位和活动相机，比较版本差异，复查“导出时使用错误机位”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对会话、场景单位和活动相机，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“导出时使用错误机位”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先回读当前场景与渲染相机。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从会话、场景单位和活动相机开始。
3. **容易误判什么？**　导出时使用错误机位。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先回读当前场景与渲染相机。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
