---
name: blender-mcp-setup
description: 需要检查 Blender MCP 为什么没有工具时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“启动时第一行出现安装日志，客户端说 JSON 格式错误。” Set up or diagnose the plugin-owned Blender MCP connection when Blender is missing, the Add-on is disabled, Start MCP Server has not been clicked, or no guarded Harness session is discoverable. 需要检查 Blender MCP 为什么没有工具时使用。
---
> [中文示例 · 启动时第一行出现安装日志，客户端说 JSON 格式错误。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender MCP Setup

Use this for first use and connection failures. Call `blender_connection_status` before doing
anything else. If it is not connected, run `blender_auto_setup` first — it is the automated
first-run path and requires no manual steps from the user:

1. `blender_auto_setup` discovers the local Blender installation, installs the PartMe Blender MCP
   Add-on into the user's Blender (pulling the latest package from GitHub Releases, falling back
   to the bundled offline package), enables it persistently, and launches Blender with the
   connector auto-started against the default approved output root
   (`~/partme/blender/design-outputs`).
2. When it returns `connected: true`, tell the user in Chinese that Blender 已自动连接 and
   summarize the installed package source and output directory. Setup is done — no manual steps.
3. When it returns `ok: false`, relay `manualHint` verbatim to the user. The two common cases:
   - `stage: discover` — Blender 未安装：给出官网下载链接 <https://www.blender.org/download/> ，
     装好后让用户再说一次"连接 Blender"即可。
   - `stage: enable` 且检测到 Blender 正在运行：请用户完全退出 Blender 后重试
     `blender_auto_setup`（自动路径），或改走下面的手动步骤。
4. Only after `blender_auto_setup` fails or the user explicitly prefers manual setup, present the
   illustrated manual path: `blender_getting_started`, then the Chinese setup guide
   [getting-started.zh-CN.md](references/getting-started.zh-CN.md) or the English guide
   [getting-started.md](references/getting-started.md).

Use this manual-fallback summary only in step 4:

> 打开 Blender，在 偏好设置 > 插件 中启用 MCP 插件，然后在 N 面板中点击 Start MCP Server。

The trusted Add-on name is **PartMe Blender MCP** (N-panel category **PartMe MCP**). A separately
installed community Add-on named **MCP for Blender** is not the endpoint for this plugin and must
not be treated as proof that the Blender Harness is connected.

`blender_auto_setup` is the product-approved automation: it may install the Add-on into Blender's
user add-ons directory, enable it persistently, and launch Blender. Any other system change still
requires the user's authorization. Never request or display the private Harness descriptor token.

For error-specific recovery, supported/unsupported boundaries, common misrouting patterns, and
first-use examples, read [setup troubleshooting](references/setup-troubleshooting.md).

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
