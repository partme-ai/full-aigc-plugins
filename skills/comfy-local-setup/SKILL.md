---
name: comfy-local-setup
description: 需要检查本机为什么找不到模型节点时使用ComfyUI的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“浏览器能访问 8188，宿主仍说服务不可达。” 配置本机 Comfy Design 环境：ComfyUI 目标主机（本机或局域网）、可选 Comfy Cloud API Key 与本地 MCP 运行环境自检。首次使用、连接失败、更换目标主机或需要云端升级凭据时使用。
license: Apache-2.0
---
> [中文示例 · 浏览器能访问 8188，宿主仍说服务不可达。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 容器内能访问服务，桌面却连不上，先重装吗？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　复查小红书封面的生成工作流时，先核对工作流版本与目标节点。在飞书表格中只填脱敏后的复核结论。
> **问**　浏览器能打开服务，命令行却说连接失败。　**示例答复**　先确认浏览器与命令是否在同一台机器。容器里的本机地址指向容器自身，需核对获准连接的服务地址。
> [查看检查过程](references/examples.md#完整示范)　能连接但缺节点时再查节点注册。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工作流中的令牌、私人链接与原图元数据。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Comfy Design 本地设置

## 快速开始

典型触发：

1. “第一次使用 Comfy Design / ComfyUI MCP。”
2. “bootstrap 说 ComfyUI 不可达 / venv 缺失。”
3. “我要连局域网另一台机器上的 ComfyUI。”
4. “要升级云端伙伴模型，帮我配 API Key。”

## 能力边界

### ✅ 擅长处理

- 只读检查（不打印任何密钥值）：

  ```bash
  python3 /absolute/plugin/root/scripts/comfy_local_setup.py check
  ```

- 打开本地配置页（仅本机 127.0.0.1 可访问；表单含“测试连接”实时显示版本/GPU/显存）：

  ```bash
  python3 /absolute/plugin/root/scripts/comfy_local_setup.py ui
  ```

- 保存结果落在两个位置：目标主机写入插件内 `vendor/comfyui-mcp-server/.env`；
  Cloud Key 写入当前用户受限配置文件（0600，Windows 为
  `%LOCALAPPDATA%\comfy-design-plugin\config.json`），绝不进 Git/聊天/日志。

### ⚠️ 需要用户完成

- 在配置页里**亲手填写**目标地址与（可选）Cloud Key——不要让用户把 Key 粘贴到聊天。
- Cloud Key 在 <https://platform.comfy.org/profile/api-keys> 创建（`comfyui-` 前缀）。
- 保存目标主机后**下次启动**本地 MCP 才生效（正在运行的实例不会热切换）。

### ❌ 不适用场景及交接

- ChatGPT 网页端连接：走 webcodex/connector 的正式凭据，不用本页面。
- 纯本地生成不需要 Cloud Key：留空即为零计费模式。
- ComfyUI 本身没启动：先让用户启动 ComfyUI（本插件不代管其进程）。

## 工作流

1. 先跑 `check`；三行输出分别对应目标可达性 / venv / Cloud Key 状态。
2. 有任何一项不合格 → 打开 `ui` 让用户在表单里完成（含一键安装 venv 按钮）。
3. 配置完成后回宿主重试原任务；首次使用建议按 `comfy-harness` 技能先调
   `get_system_status()` 确认链路。

## 快速开始与能力边界说明

什么时候使用？需要检查本机为什么找不到模型节点时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查本机为什么找不到模型节点，先只读检查。”
- “请对照两个版本，列出实际节点清单、模型目录和版本的差异。”
- “出现了‘把云端能力当成本地已安装’，先给修复建议，保留原件。”

- **擅长**　核对实际节点清单、模型目录和版本，比较版本差异，复查“把云端能力当成本地已安装”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对实际节点清单、模型目录和版本，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把云端能力当成本地已安装”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先分别列出本地发现与远端要求。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从实际节点清单、模型目录和版本开始。
3. **容易误判什么？**　把云端能力当成本地已安装。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　分别列出本地发现与远端要求。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
