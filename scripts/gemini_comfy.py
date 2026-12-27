"""Gemini 校验整个安装目录。只在显式配置时把可写的 Comfy 运行时置于用户数据区。"""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def run(source, runtime, setup):
    scripts = runtime / "scripts"
    ready = runtime / ".ready"
    if setup:
        if not runtime.exists():
            runtime.mkdir(mode=0o700, parents=True)
            vendor = "vendor/comfyui-mcp-server"
            shutil.copytree(
                source / vendor, runtime / vendor,
                ignore=shutil.ignore_patterns(".env", ".venv", "__pycache__"),
            )
            scripts.mkdir()
            for name in ("setup_comfy_mcp.py", "comfy_mcp_bootstrap.py"):
                shutil.copyfile(source / "scripts" / name, scripts / name)
            helper = source / "scripts/comfy_runtime.py"
            if helper.exists():
                shutil.copyfile(helper, scripts / helper.name)
        script = scripts / "setup_comfy_mcp.py"
    elif ready.is_file():
        script = scripts / "comfy_mcp_bootstrap.py"
    else:
        print("Comfy 本地运行时未配置。确认需要本地服务后，在扩展根目录执行 "
              "python3 -B scripts/gemini_comfy.py --setup。", file=sys.stderr)
        return 1
    status = subprocess.call([sys.executable, "-B", str(script)], cwd=runtime)
    if setup and status == 0:
        ready.touch()
    return status


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--setup", action="store_true", help="准备本地服务并安装锁定依赖")
    root = Path(__file__).resolve().parents[1]
    package = root / ("plugins/market" if (root / "market-release.json").exists() else "plugins/preview") / "comfy-design"
    version = json.loads((package / "plugin.json").read_text(encoding="utf-8"))["version"]
    base = Path(os.getenv("LOCALAPPDATA") or Path.home() / ".local/share")
    location = base / "full-aigc-plugins/gemini/comfy-design" / version
    sys.exit(run(package, location, parser.parse_args().setup))
