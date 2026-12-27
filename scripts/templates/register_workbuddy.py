"""将已安装插件的本地 MCP 注册到用户指定的 WorkBuddy 配置。"""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile


def register(path):
    if path.is_symlink():
        raise ValueError("不覆盖符号链接配置")
    before = path.read_bytes() if path.exists() else None
    obj = json.loads(before) if before is not None else {}
    servers = obj.setdefault("mcpServers", {})
    root = Path(__file__).resolve().parents[1]
    source = json.loads((root / ".codebuddy-plugin/plugin.json").read_bytes())
    server = source["mcpServers"]["comfy-mcp"]
    if server != {"command":"python3","args":["${CODEBUDDY_PLUGIN_ROOT}/scripts/comfy_mcp_bootstrap.py"]}:
        raise ValueError("请核对当前安装包的 MCP 命令")
    bootstrap = root / "scripts/comfy_mcp_bootstrap.py"
    if not bootstrap.is_file() or bootstrap.resolve().parent != root / "scripts":
        raise ValueError("找不到插件内的启动脚本")
    entry = {"command": sys.executable, "args": [str(bootstrap)]}
    if "comfy-mcp" in servers:
        if servers["comfy-mcp"] == entry:
            return
        raise ValueError("同名 MCP 配置已有其他来源，保留原项")
    servers["comfy-mcp"] = entry
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        f.write((json.dumps(obj, ensure_ascii=False, indent=2)+"\n").encode())
    try:
        if before is None:
            os.link(tmp, path)
        elif path.is_symlink() or path.read_bytes() != before:
            raise ValueError("配置已变化，请重新检查")
        else:
            os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    register(parser.parse_args().config)
