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
