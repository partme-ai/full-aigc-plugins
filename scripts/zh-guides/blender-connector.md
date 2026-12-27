# 连接现有 Blender 会话

需要继续编辑 Blender 已打开的场景时选择连接器模式。首次连接请用户安装生成的扩展 ZIP，在偏好设置中启用 **PartMe Blender MCP**，进入 `3D View → Sidebar → PartMe MCP`，点击 **Start MCP Server**。缺 Blender 或连接不可用时交给 `blender-mcp-setup`。

Codex、ZCode、Kimi 插件已包含按 SHA 锁定的 PartMe 运行时与未修改的上游扩展。需要 ZIP 时运行随包的 `scripts/package_connector.py` 并交付其输出文件，不重写或派生上游实现，也不用让普通用户通过 pip 安装平台归档。

仅在用户明确启动后读取私有描述文件。点击 **Revoke Access** 会让会话失效。Blender 切到未获准的文件时停止修改，重新确认授权。连接器与托管模式使用相同命令和回执。
