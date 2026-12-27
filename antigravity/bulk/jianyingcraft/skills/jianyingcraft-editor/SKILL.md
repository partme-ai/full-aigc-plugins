---
name: jianyingcraft-editor
description: 需要判断面板是否真的连上剪辑工程时使用剪辑工作台的此项技能。面向独立剪辑工作台，原生草稿应走剪映草稿流程。具体核对场景为“编辑面板能打开，时间线却和选中的工程不一样。” 在 Codex、ZCode、Kimi、Claude Code 里打开 JianyingCraft 可见编辑器面板，让 Agent 的剪辑动作实时显示给用户。需要"打开面板""打开编辑器""让我看着剪"时使用。
license: Apache-2.0
---
> [中文示例 · 编辑面板能打开，时间线却和选中的工程不一样。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 编辑器显示的是昨天的时间线，刷新会覆盖今天的修改吗？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露编辑会话、私有素材地址与出镜人信息。每个判断附依据，无法证实的内容标为待核，禁止编造。

# JianyingCraft Editor

负责把可见编辑器打开并保持可用；所有剪辑动作都经 `command_run` 落到这份可见工程上。

## 打开面板

```
open_editor { workspace: "<绝对路径>" }
```

第一次必须给绝对工作区路径；打开后**工作区被锁定**，换工作区必须先保存并关闭实例。
返回值里的 `ready` 表示面板是否已连上，为 false 时命令调用会失败。

## 两个 URL 的区别

- `editorUrl`：宿主内嵌面板（ZCode / Codex MCP Apps）。这是"用户看得见"的那条路径。
- `open_browser_editor`：把同一会话交给宿主内置浏览器。**能用不等于内嵌面板验收通过**，
  对外汇报必须说清楚是在哪个界面验证的。

## 命令面

1. `command_list` 取目录（165 条），不要凭记忆猜。
2. `command_run {"id", "params"}` 执行；批量用 `command_batch`（按顺序，遇错停）。
3. 读状态：`sequence.inspect`（轨道/片段/选区）、`project.inspect`（工程树）。
4. 看画面：`render_frame {"seconds"}` 抽帧，或 `screenshot` 取面板画面。
5. 保存：`file.saveAs`（新路径）或 `save_project`（adapter 的导出封装），读回后再确认。

## 排错

| 现象 | 原因 | 处理 |
|---|---|---|
| `command_run` 报"Open the editor panel" | 心跳超 15 秒，面板已关或崩溃 | 重新 `open_editor` |
| 面板卡在"正在加载编辑器" | 宿主 CSP 未放行 WASM | 检查 `.zcode-plugin/panel-meta.json` 的 `wasmUnsafeEval` |
| 引擎下载失败 | 网络受限 | 设 `JIANYINGCRAFT_CLI_UPDATE=off` 手工放置，或 `JIANYINGCRAFT_CLI_BIN` 指向本机二进制 |
| 报错"轨道不存在" | 把素材 id 当成了轨道 id | 先 `sequence.inspect` 看真实轨道名 |
| 导出结果 `offlineMedia` 非空 | 素材缺失/离线 | 先修素材，不要把占位帧当成品 |

## 保存与复核

保存到**全新路径**，不覆盖已有文件。保存后 `file.open` 读回并 `sequence.inspect` 核对，
确认交付的不是空壳。

## 快速开始与能力边界说明

什么时候使用？需要判断面板是否真的连上剪辑工程时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “判断面板是否真的连上剪辑工程，先只读检查。”
- “请对照两个版本，列出面板连接、工程身份和当前帧的差异。”
- “出现了‘把页面打开误判为引擎就绪’，先给修复建议，保留原件。”

- **擅长**　核对面板连接、工程身份和当前帧，比较版本差异，复查“把页面打开误判为引擎就绪”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对面板连接、工程身份和当前帧，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把页面打开误判为引擎就绪”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对会话附着状态，未连接时仅给诊断。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从面板连接、工程身份和当前帧开始。
3. **容易误判什么？**　把页面打开误判为引擎就绪。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　核对会话附着状态，未连接时仅给诊断。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
