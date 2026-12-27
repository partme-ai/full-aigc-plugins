"""在启动桌面宿主前，使用已安装且与市场一致的插件准备本地运行环境。"""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def validate(root, plugin):
    root = root.resolve(strict=True)
    market = Path(__file__).resolve().parents[1]
    expected = market / "plugins/preview" / plugin
    if root.is_relative_to(market) or not expected.is_dir():
        raise ValueError("请指定宿主安装目录")
    for item in expected.rglob("*"):
        if not item.is_file():
            continue
        target = root / item.relative_to(expected)
        if target.is_symlink() or not target.resolve().is_relative_to(root) or target.read_bytes() != item.read_bytes():
            raise ValueError("安装内容与当前市场不符 " + str(item.relative_to(expected)))
    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", type=Path)
    parser.add_argument("--comfy", type=Path)
    parser.add_argument("--workbuddy-config", type=Path)
    args = parser.parse_args()
    if not (args.comfy or args.blender) or (args.workbuddy_config and not args.comfy):
        parser.error("至少选择一个插件，WorkBuddy 注册需要 --comfy")
    if args.blender:
        root = validate(args.blender, "blender-design")
        result = subprocess.check_output(
            ["node", "scripts/mcp_bootstrap.mjs", "--bootstrap-status"],
            cwd=root, text=True, timeout=600)
        runtime = json.loads(result)
        if not Path(runtime["python"]).is_file():
            raise RuntimeError("Blender MCP 运行环境未就绪")
        print("Blender MCP", runtime["version"], "就绪")
    if args.comfy:
        root = validate(args.comfy, "comfy-design")
        subprocess.run([sys.executable, "-B", "scripts/setup_comfy_mcp.py"],
                       cwd=root, check=True, timeout=600)
        if args.workbuddy_config:
            subprocess.run([sys.executable, "-B", "scripts/register_workbuddy.py",
                            "--config", str(args.workbuddy_config.absolute())],
                           cwd=root, check=True)


if __name__ == "__main__":
    main()
