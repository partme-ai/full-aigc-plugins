---
name: minimax-design-use
description: 需要从一段品牌文案选择合适的视频入口时使用MiniMax的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“只有品牌文案，想先判断做静态图还是广告片。” 预检 mmx 和 MINIMAX_API_KEY，按区域和输入类型分流到 H3 视频、提示词、图像、语音、搜索或音乐接口。
---
> [中文示例 · 只有品牌文案，想先判断做静态图还是广告片。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 我只有图片，想判断可以走哪种工具，能不发请求吗？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　准备一条用于视频号的产品演示时，先核对目标媒介与时长范围。在飞书表格中只填脱敏后的复核结论。
> **问**　只有一段自写旁白，想配三张静帧做提案。　**示例答复**　先走图片方案，交开场环境、动作细节、结果展示三张画面描述。保留原旁白，授权前不调用服务。
> [查看检查过程](references/examples.md#完整示范)　如果需要连续运动，再规划视频。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露请求头、声纹素材与临时下载链接。每个判断附依据，无法证实的内容标为待核，禁止编造。

# MiniMax 设计入口

先区分用户要的是制作建议、已有任务查询，还是实际生成。只有需要真实调用时才检查相应凭据。申请、保存或付费前，先核对用户授权。不要让用户把密钥粘贴到聊天里。

## 第 0 步　能力预检

任何付费生成前都要预检。确认当前宿主加载的插件根目录，再运行以下命令。Claude Code 可用 `CLAUDE_PLUGIN_ROOT`。其他宿主以对应插件根目录替换该变量，不能假定工作目录就是插件目录。

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/minimax_video.py" check
```

成功退出只说明检查完成。按返回的状态继续判断。

- `MINIMAX_API_KEY: 未设置` 时，先确认所用区域。国内账号从 <https://platform.minimax.cn>、国际账号从 <https://platform.minimax.io> 进入用户中心的接口密钥页面。请用户在本机完成配置，之后重跑检查。未配好时可准备分镜、提示词和用量说明，不提交任务。
- `mmx CLI: 未安装` 表示缺少通用生成、语音、视觉或搜索所需的 Token Plan 客户端。有对应订阅和安装授权时，可执行 `npm install -g mmx-cli`。先看 `mmx auth login --help`，按当前版本支持的本地方式登录。旧的 `--api-key` 参数可能暴露在历史记录和进程列表中，避免直接填入明文。视频 v2 API 只需合适的 `MINIMAX_API_KEY`，无需 mmx 登录。
- 区域通常自动识别。若收到 401 或 `Invalid API key`，先对照来源和区域。国内默认网关是 `https://api.minimax.cn`，旧账号可能使用 `api.minimaxi.com`，国际网关为 `https://api.minimax.io`。先核实 `MINIMAX_API_HOST` 是否覆盖了默认值。对于 mmx，确认后可用 `mmx config set --key region --value cn` 或将最后一项改为 `global`。切勿把同一密钥轮流发给多个区域试错。

## 选择执行入口

| 需求 | 交接方式 | 提交前确认 |
|---|---|---|
| H3 文生视频、图生视频、首尾帧或参考图 | 先由 `h3-prompt-writing` 组织 T2VA、I2VA、FL2VA、L2VA 或 Ref2VA 提示词，再由 `minimax-video-generation` 提交 | 输入类型、首尾顺序、时长与付费授权 |
| 文本对话、图像生成、语音合成、视觉描述、搜索 | 使用 `minimax-multimodal-toolkit` 的 Token Plan CLI 路径 | 区域、登录状态和工具是否可用 |
| 音乐、歌曲或歌单 | 分别交给 `minimax-music-gen` 或 `minimax-music-playlist` 的 API 路径 | 先查素材权限与用量。mmx 本身没有音乐命令 |

## 凭据与隐私

按进程环境、项目 `.env`、插件 `.env`、`~/.minimax-design/credentials.json` 的顺序读取，空值跳过。已有配置应只核对来源，不能把完整环境、文件或认证输出发给他人。不要在安装缓存内写配置或把凭据加入版本库。

优先由本地密钥管理器向工作进程注入 `MINIMAX_API_KEY`。确需临时手动输入时，使用独立终端，确认没有录屏、命令跟踪或会话转录。以下步骤仅供用户本机操作，预检过程自身不会等待用户输入。

- PowerShell 7.1 及以上在新会话中运行 `$env:MINIMAX_API_KEY = Read-Host -MaskInput 'MiniMax'`。使用完毕关闭该会话。输入掩码不能加密进程环境。
- macOS 或 Linux 的 Bash 新会话中用 `read -rs -p 'MiniMax ' MINIMAX_API_KEY && export MINIMAX_API_KEY`，结束时关闭会话。不把明文写入 `.zshrc`、`.bashrc` 或 `.bash_profile`，也不要用 Windows 的 `setx` 持久化明文。
- 原有 `python3 scripts/minimax_video.py auth --api-key` 接口写用户配置，脚本尝试设置权限 600。它没有替代系统凭据管理器的加密能力。只有明确要求清除时才使用 `python3 scripts/minimax_video.py auth --clear`。该操作不影响其他来源的值，也不会撤销平台上的密钥。

报告时仅给出已配置与否、区域和需补步骤。确实需要核对时最多展示经掩码的尾号。已提交的 v2 任务只能用 `query` 和原任务标识恢复。查不到状态时保留待核标记，不重复提交。

[对照原说明](guide.original.md)（凭据示例已安全化，授权与操作步骤以本页为准）。

## 快速开始与能力边界说明

什么时候使用？需要从一段品牌文案选择合适的视频入口时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “从一段品牌文案选择合适的视频入口，先只读检查。”
- “请对照两个版本，列出受众、画幅和素材完整性的差异。”
- “出现了‘只有文案却要求沿用参考图’，先给修复建议，保留原件。”

- **擅长**　核对受众、画幅和素材完整性，比较版本差异，复查“只有文案却要求沿用参考图”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对受众、画幅和素材完整性，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只有文案却要求沿用参考图”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先列缺图项和可行的文字方案。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从受众、画幅和素材完整性开始。
3. **容易误判什么？**　只有文案却要求沿用参考图。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先列缺图项和可行的文字方案。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
