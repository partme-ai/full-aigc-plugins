"""由 Blender 的 --python 执行，在独立空白场景中加载已校验的插件 SDK。"""
import os
from pathlib import Path
import sys
import tempfile


def new_runtime(base):
    path = base / "partme-blender"
    path.mkdir(mode=0o700, exist_ok=True)
    if path.is_symlink() or (hasattr(os, "getuid") and path.stat().st_uid != os.getuid()):
        raise ValueError("运行目录不属于当前用户或为链接")
    if any(path.glob("*.json")):
        raise FileExistsError("请先核对已有 Blender 会话。未覆盖任何描述文件。")
    return path


def exit_handlers(handlers):
    current = getattr(handlers, "exit_pre", None)
    return current if current is not None else handlers.quit_pre


def start():
    import bpy

    sdk, folder, session = sys.argv[sys.argv.index("--") + 1:]
    base = Path(os.environ.get("PARTME_BLENDER_RUNTIME_DIR")
                or os.environ.get("CODEX_BLENDER_RUNTIME_DIR")
                or Path(tempfile.gettempdir()) / "partme-blender")
    if base.name != "partme-blender" or not base.is_absolute():
        raise ValueError("请在干净的隔离环境中启动，使用 SDK 默认的绝对运行路径")
    runtime = new_runtime(base.parent)
    sys.path.insert(0, sdk)
    from partme_blender_mcp.harness.server import start_harness

    handlers = exit_handlers(bpy.app.handlers)
    service = start_harness(bpy, session_id=session, runtime_dir=runtime,
                            approved_output_root=Path(folder), show_frontend=False)

    def shutdown(*_):
        service.close()

    handlers.append(shutdown)
    print("Blender 会话已启动", session, flush=True)
    return service


if __name__ == "__main__":
    active = start()
