---
name: blender-connector
description: 需要确认当前连接的是哪一个 Blender 窗口时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“宿主列出工具了，为什么读不到正在编辑的场景？” Connect Codex to an already-open Blender window through the pinned PartMe Blender MCP Add-on. 例如需要确认当前连接的是哪一个 Blender 窗口时，核对会话信息与活动场景名称，排查“旧连接仍指向另一个工程”。
---
> [中文示例 · 宿主列出工具了，为什么读不到正在编辑的场景？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Connector Blender Session

Use when the user wants to continue the scene already open in Blender. Ask them to install the
generated Add-on zip once, enable **PartMe Blender MCP** in Preferences, open
`3D View → Sidebar → PartMe MCP`, and click **Start MCP Server**. Use `blender-mcp-setup` when
Blender or the connection is missing.

The Codex/ZCode/Kimi plugin already bundles the SHA-pinned PartMe runtime and the unmodified upstream Add-on.
Never ask an ordinary user to pip-install a platform archive. When the Add-on ZIP is needed, run
the bundled `scripts/package_connector.py` helper and present its output file; do not recreate or
fork the upstream implementation.

Read the private descriptor only after explicit start. **Revoke Access** invalidates the session.
If Blender switches to an unapproved file, stop mutations and require fresh authorization.
Connector and managed modes use the same commands and receipts.

## 快速开始与能力边界说明

什么时候使用？需要确认当前连接的是哪一个 Blender 窗口时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “确认当前连接的是哪一个 Blender 窗口，先只读检查。”
- “请对照两个版本，列出会话信息与活动场景名称的差异。”
- “出现了‘旧连接仍指向另一个工程’，先给修复建议，保留原件。”

- **擅长**　核对会话信息与活动场景名称，比较版本差异，复查“旧连接仍指向另一个工程”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对会话信息与活动场景名称，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“旧连接仍指向另一个工程”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先读取窗口身份并等待目标明确。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从会话信息与活动场景名称开始。
3. **容易误判什么？**　旧连接仍指向另一个工程。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　读取窗口身份并等待目标明确。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
