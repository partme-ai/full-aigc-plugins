# 托管 Blender 会话

需要新建受控的前台会话或打开已授权工程时使用。从插件根目录执行 `python3 scripts/launch_harness.py --session-id <unique-id> --output-root <approved-root>`，占位符分别换成唯一会话标识和已批准根目录。工程路径必须指向已授权的普通 `.blend` 文件，新设计可省略。

- 自动任务得到授权后添加 `--execution-mode auto_with_budget`，根据实际格式重复提供 `--export-format blend --export-format mp4`。只有用户允许原创替代资产时才加 `--allow-designed-proxies`。
- 只读会话添加 `--execution-mode review_only`。省略模式时保留交互方式。启动器以前台模式执行 `scripts/managed_bootstrap.py`，启用 `--disable-autoexec`。不要改 Blender 偏好。
- 等待权限为 `0600` 的私有会话描述文件就绪，再用 `harness_cli.py` 通信。保留 Blender 进程直至用户关闭或批准 `session.close`。启动失败不得回退到未经复核的任意 Python。

检查 `session.status` 返回的模式。临时 Codex Live Session 面板和视口标题栏可查看进度并接管。界面复查用 `view.set`、`view.focus`、`playback.set_frame` 和 `playback.set`，不用专家脚本。缺前台视口时明确告知用户当前不可见。详细条件见[前台命令说明](references/foreground-policy.md)。
