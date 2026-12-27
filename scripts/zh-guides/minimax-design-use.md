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
