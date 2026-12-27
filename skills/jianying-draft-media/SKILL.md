---
name: jianying-draft-media
description: 需要定位草稿中无法加载的媒体时使用剪映草稿的此项技能。针对剪映草稿，工作台时间线与草稿文件须分开核对。具体核对场景为“硬盘搬家后三个素材找不到，目录里有两个同名文件。” Import, inspect, replace, relink, concatenate, select, download, and verify JianYing video or image materials through released Rust CLI commands and approval-gated native resource adapters. 需要定位草稿中无法加载的媒体时使用。
license: Apache-2.0
---
> [中文示例 · 硬盘搬家后三个素材找不到，目录里有两个同名文件。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 移动了整个素材目录，重连时只按文件名匹配行吗？](references/examples.md)

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露本机素材路径、草稿标识与口播原声。每个判断附依据，无法证实的内容标为待核，禁止编造。

# JianYing Media

用于剪映“素材”面板及素材轨道操作。先取得真实媒体事实，再决定本地导入、子草稿导入、官方素材下载或替换路径。

## 什么时候使用

- 导入视频、图片、素材文件或另一个草稿/轨道。
- 检索并下载剪映官方素材，或替换、重链、删除已有素材。
- 分析场景切点、重复拍摄、素材流或资源权益。

## 能力边界

- ✅ 能做：本地视频/图片导入、整草稿或指定轨道导入、替换/重链/删除和素材事实检查。
- ⚠️ 需要条件：官方素材下载要权益与用途证据；写入要隔离副本；完成结论要冷重开。
- ❌ 不该用：不处理字幕排版、数字人生成或未建模的界面入口；这些请求改由对应分类技能或保持阻断。

## 快速开始

可以直接说：“把 `/素材/开场.mp4` 加到 0 秒”“把子草稿 B 接到主草稿末尾”“从官方素材找可商用的 9:16 科技园航拍”。首次使用先加载 [功能动线](references/workflow.md)，再选择唯一动作 ID。
遇到 WebM、透明 Web VFX、异常尺寸/帧率或兼容性未知素材时，加载
[媒体预检合同](references/media-preflight-workflow.md)，先形成可对账的派生媒体关系，再决定是否导入。

## 执行边界

- 本地素材优先使用固定 Rust argv；官方素材必须经过候选筛选、权益校验、下载收据和应用后检查。
- 标准化由受控 Provider 创建派生媒体；技能不静默转码，Provider 也不能直接修改草稿。
- 整个子草稿用 `project concat`；仅导入一条轨道用 `template inspect` + `template import-track`。
- 不把素材面板可见、下载图标消失或 GUI 提示当作加入草稿成功。

## 运行契约

- 触发条件：用户提出素材导入、子草稿、素材库、替换、重链、删除或素材分析。
- 所需 capability：`media.probe`、`media.add`、`project.edit_isolated`、`project.verify`、`template.import_track`、`media.replace`、`media.relink`、`media.official_resource`、`media.official_resource_apply`；`project concat` 另以发布命令目录的 supported 状态为准。
- 最低 CLI 版本：`1.6.19`；`media.official_resource_apply` 为 partial 时，官方素材只执行到已验证收据或版本绑定 Adapter 门禁。
- 默认风险：`reversible_write`。
- 输入事实：绝对素材/草稿路径、媒体探测结果、目标草稿隔离副本、时间范围、用途、渠道和权益证据。
- 确认点：下载官方资源、写入已有草稿、合并子草稿、删除片段和调用原生应用分别确认。
- 成功证据：`cold_reopen`；结构校验不等于剪映冷重开后资源可用。
- 禁止行为：不得伪造资源 ID、跳过探测、覆盖源草稿、把坐标当动作 ID，或用 Rust 源码代替发布二进制能力证明。

## 工作流

### Step 1 — 读取事实
运行 `doctor`、`capabilities`，并用 `media probe` 或 `project inspect` 读取事实。

### Step 2 — 选择动作
选择 [功能动线](references/workflow.md) 中唯一匹配的语义动作。

### Step 3 — 隔离与执行
先快照/隔离输出；固定 argv 写入，官方素材先登记权益与下载收据。

### Step 4 — 验证
运行 `project verify`、`project diff`；要求完成时冷重开并检查素材身份、时长和画面。

### Step 5 — 恢复
失败时局部删除或恢复快照；ambiguous 下载/应用不自动重试。

## Rules

- 媒体时长、尺寸、流和哈希只来自探测结果。
- 语义动作必须绑定绝对路径、目标范围和固定 argv。
- 官方素材先许可和收据，后应用。
- 验证等级按实际证据报告，不以计划代替完成。

## Gotchas

1. **整草稿与轨道混淆：** 整体追加用 `project concat`，单轨导入用 `template import-track`。
2. **图片被当视频：** 先 probe，再为图片明确目标时长。
3. **同名资源误选：** 使用稳定资源 ID 和哈希，不按标题猜测。
4. **下载后直接宣称完成：** 下载收据不等于已加入草稿。
5. **应用超时后重试：** 先检查草稿和任务状态，避免重复片段。

## 安全与数据

只读取用户授权路径，不上传本地素材，除非用户对精确文件、Provider、用途和有效期另行批准；凭据不进入技能、命令参数或日志。

最小隔离编辑合同见 [examples/minimal-job.json](examples/minimal-job.json)。

## 快速开始与能力边界说明

什么时候使用？需要定位草稿中无法加载的媒体时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “定位草稿中无法加载的媒体，先只读检查。”
- “请对照两个版本，列出素材路径、媒体标识和解码结果的差异。”
- “出现了‘重链到同名不同内容的文件’，先给修复建议，保留原件。”

- **擅长**　核对素材路径、媒体标识和解码结果，比较版本差异，复查“重链到同名不同内容的文件”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对素材路径、媒体标识和解码结果，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“重链到同名不同内容的文件”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对时长与内容摘要。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从素材路径、媒体标识和解码结果开始。
3. **容易误判什么？**　重链到同名不同内容的文件。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　核对时长与内容摘要。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
