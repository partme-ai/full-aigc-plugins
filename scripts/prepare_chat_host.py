"""在启动桌面宿主前，使用已安装且与市场一致的插件准备本地运行环境。"""
import argparse
import json
from pathlib import Path
import os
import secrets
import shlex
import shutil
import subprocess
import tempfile
import sys


def validate(root, plugin, channel='preview'):
    root = root.resolve(strict=True)
    market = Path(__file__).resolve().parents[1]
    expected = market / "plugins" / channel / plugin
    if root.is_relative_to(market) or not expected.is_dir():
        raise ValueError("请指定宿主安装目录")
    for item in expected.rglob("*"):
        if not item.is_file():
            continue
        target = root / item.relative_to(expected)
        if target.is_symlink() or not target.resolve().is_relative_to(root) or target.read_bytes() != item.read_bytes():
            raise ValueError("安装内容与当前市场不符 " + str(item.relative_to(expected)))
    return root


def register_codex(root, path):
    """仅在用户明确指定的空配置位置发布 UserPromptSubmit，保留其他配置。"""
    if path.name != "hooks.json" or path.is_symlink():
        raise ValueError("请指定普通 hooks.json 文件")
    if path.resolve().is_relative_to(root.resolve()):
        raise ValueError("宿主配置不能写入插件目录")
    entries = json.loads((root / "hooks/hooks.json").read_text(encoding="utf-8"))["hooks"]["UserPromptSubmit"]
    script = root / "hooks/check_comfy_intent.py"
    if script.is_symlink() or not script.is_file() or script.resolve().parent != root / "hooks":
        raise ValueError("插件钩子路径无效")
    command = entries[0]["hooks"][0]
    if command["command"] != 'python3 "${CLAUDE_PLUGIN_ROOT}/hooks/check_comfy_intent.py"':
        raise ValueError("请核实当前安装包的触发命令")
    argv = [sys.executable, str(script)]
    command["command"] = subprocess.list2cmdline(argv) if os.name == "nt" else shlex.join(argv)
    obj = {"hooks": {"UserPromptSubmit": entries}}
    path.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as file:
        tmp = Path(file.name)
        file.write((json.dumps(obj, indent=2) + "\n").encode())
    try:
        try:
            os.link(tmp, path)
        except FileExistsError:
            if path.is_symlink() or not path.is_file() or path.read_bytes() != tmp.read_bytes():
                raise FileExistsError("已有其他配置，未修改。请在宿主中核对并手动合并。") from None
    finally:
        tmp.unlink(missing_ok=True)
    print("请重启 Codex，通过 /hooks 审阅 UserPromptSubmit 后再验证。")


def open_blank_scene(runtime, folder):
    if os.environ.get("PARTME_BLENDER_DESCRIPTOR") or os.environ.get("CODEX_BLENDER_DESCRIPTOR"):
        raise ValueError("当前指定了其他 Blender 会话，请先使用独立环境")
    blender = shutil.which("blender")
    if not blender and sys.platform == "darwin":
        blender = "/Applications/Blender.app/Contents/MacOS/Blender"
    if not blender or not Path(blender).is_file():
        raise FileNotFoundError("找不到 Blender 可执行文件")
    sdk = Path(subprocess.check_output(
        [runtime["python"], "-I", "-B", "-c",
         "import sysconfig; print(sysconfig.get_path('purelib'))"], text=True, timeout=20).strip())
    if not (sdk / "partme_blender_mcp/harness/server.py").is_file():
        raise FileNotFoundError("未找到 PartMe Blender SDK")
    folder = folder.absolute()
    folder.mkdir(parents=True, exist_ok=False)
    output = folder / "output"
    output.mkdir()
    env = os.environ.copy()
    for name in ("CONFIG", "SCRIPTS", "DATAFILES", "RESOURCES"):
        path = folder / name.lower()
        path.mkdir()
        env["BLENDER_USER_" + name] = str(path)
    command = [blender, "--factory-startup", "--disable-autoexec", "--python-exit-code", "17",
               "--python", str(Path(__file__).resolve().with_name("blank_blender.py")),
               "--", str(sdk), str(output), secrets.token_hex(4)]
    subprocess.run(command, cwd=folder, env=env, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", type=Path)
    parser.add_argument("--comfy", type=Path)
    parser.add_argument("--workbuddy-config", type=Path)
    parser.add_argument("--codex-hooks", type=Path)
    parser.add_argument("--blank-scene", type=Path, help="以新目录启动独立空白 Blender，关闭该实例后命令返回")
    args = parser.parse_args()
    if args.blank_scene and (not args.blender or args.comfy):
        parser.error("空白场景需要单独指定 --blender 安装目录")
    if args.codex_hooks and (not args.comfy or args.workbuddy_config):
        parser.error("Codex 钩子需要单独指定 --comfy 安装目录")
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
        if args.blank_scene:
            open_blank_scene(runtime, args.blank_scene)
    if args.comfy:
        root = validate(args.comfy, "comfy-design", "codex" if args.codex_hooks else "preview")
        subprocess.run([sys.executable, "-B", "scripts/setup_comfy_mcp.py"],
                       cwd=root, check=True, timeout=600)
        if args.codex_hooks:
            register_codex(root, args.codex_hooks.absolute())
        if args.workbuddy_config:
            subprocess.run([sys.executable, "-B", "scripts/register_workbuddy.py",
                            "--config", str(args.workbuddy_config.absolute())],
                           cwd=root, check=True)


if __name__ == "__main__":
    main()
