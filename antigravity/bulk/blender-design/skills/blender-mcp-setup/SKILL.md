---
name: blender-mcp-setup
description: 需要检查 Blender MCP 为什么没有工具时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“启动时第一行出现安装日志，客户端说 JSON 格式错误。” 首次安装或诊断 PartMe Blender MCP 扩展、启动服务、查找可用的 Harness 会话。
---
> [中文示例 · 启动时第一行出现安装日志，客户端说 JSON 格式错误。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 服务启动了却没有工具名，算配置好了吗？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　复核京东商品页的旋转展示图时，先核对工程修订号与目标机位。在飞书表格中只填脱敏后的复核结论。
> **问**　插件显示启用，工具列表却是空的。　**示例答复**　先看宿主能否列出服务。若服务存在但没有工具，核对启动日志和工具注册，暂不重装 Blender。
> [查看检查过程](references/examples.md#完整示范)　能列工具但读不到场景时改查会话连接。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender MCP 安装与连接排查

首次使用或连接失败时先调用 `blender_connection_status`，记录当前状态、目标实例与可见能力。如果只是询问设置、只读诊断或尚未获准改动环境，返回判断和所需权限，不能修改用户配置。

## 自动连接

连接不可用且已获准安装与启动时，先调用 `blender_auto_setup`。它会查找本机 Blender，优先从 GitHub Releases 获取 PartMe Blender MCP 插件，失败时回退到随包离线版本。它可以在 Blender 用户插件目录安装、持久启用插件，启动 Blender，并在默认批准的输出根目录 `~/partme/blender/design-outputs` 下自动启动连接器。其他系统变更仍需单独授权。

1. 返回 `connected: true` 时，用中文告知“Blender 已自动连接”，列出实际安装包来源和输出目录。无需用户再做手动操作。
2. 返回 `ok: false` 时，保留 `manualHint` 的有效指引，转述前检查其中是否有私人信息。若是 `stage: discover`，说明未找到 Blender，提供[官方下载页](https://www.blender.org/download/)，安装后可再说“连接 Blender”。
3. 若是 `stage: enable` 且 Blender 正在运行，提示先保存工作、完全退出应用，再试一次 `blender_auto_setup`。用户也可改选手动连接。
4. 仅在自动设置失败或用户主动指定手动方式时，先用 `blender_getting_started` 查看图解，再按[中文安装指引](references/getting-started.zh-CN.md)或[英文原版](references/getting-started.md)操作。

## 手动连接与常见误判

手动路径中，打开 Blender，在“偏好设置 → 插件”启用 **PartMe Blender MCP**，进入三维视图的 N 面板，打开 **PartMe MCP**，点击 **Start MCP Server**。再次查连接状态和当前工程，不凭界面上出现相似名称就宣布成功。

另行安装的 **MCP for Blender** 是社区插件，不能证明本插件的 Blender Harness 已连接。禁止索取或展示私有描述文件中的令牌。排查具体错误、支持范围、误用和首次连接示例时看[故障排查](references/setup-troubleshooting.md)。

[对照原说明](guide.original.md)（凭据示例已安全化，授权与操作步骤以本页为准）。

## 快速开始与能力边界说明

什么时候使用？需要检查 Blender MCP 为什么没有工具时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查 Blender MCP 为什么没有工具，先只读检查。”
- “请对照两个版本，列出服务发现、握手与工具列表的差异。”
- “出现了‘只看到进程就判连接成功’，先给修复建议，保留原件。”

- **擅长**　核对服务发现、握手与工具列表，比较版本差异，复查“只看到进程就判连接成功”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对服务发现、握手与工具列表，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只看到进程就判连接成功”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先分层记录首个失败位置。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从服务发现、握手与工具列表开始。
3. **容易误判什么？**　只看到进程就判连接成功。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　分层记录首个失败位置。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
