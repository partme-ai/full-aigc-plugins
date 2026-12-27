"""生成同仓 Gemini CLI 根扩展。校验模式不读写宿主配置。"""

import argparse
import re
import shutil
from pathlib import Path

from build_preview import BUILD, read, write

MANIFEST = "gemini-extension.json"
TOKEN = "${extensionPath}"


def servers_for(name, servers, subdir="plugins/preview"):
    if not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError(f"插件名无效 {name}")
    location = f"{TOKEN}/{subdir}/{name}"

    def relocate(value):
        if isinstance(value, list):
            return [relocate(item) for item in value]
        if isinstance(value, dict):
            return {key: relocate(v) for key, v in value.items()}
        if isinstance(value, str):
            return value.replace(TOKEN, location)
        return value

    result = {}
    for key, server in servers.items():
        if len(server.keys() & {"command", "serverUrl", "httpUrl", "url"}) != 1:
            raise ValueError(f"MCP 传输类型不唯一 {key}")
        config = relocate(server)
        if "serverUrl" in config:
            config["httpUrl"] = config.pop("serverUrl")
        if "command" in config:
            config.setdefault("cwd", location)
        # Gemini 会拒绝注入 PYTHONPATH。python3 -m 已从 cwd 查找模块。
        env = config.get("env", {})
        if (
            config.get("command") == "python3"
            and config.get("args", [])[:1] == ["-m"]
            and env.get("PYTHONPATH") == config.get("cwd") == location
        ):
            del env["PYTHONPATH"]
            if not env:
                del config["env"]
        if (name, key) in {
            ("dreamina-design", "dreamina_design"),
            ("blender-design", "partme_blender"),
        }:
            config.setdefault("env", {})["PYTHONDONTWRITEBYTECODE"] = "1"
        if (name, key) == ("comfy-design", "comfy-mcp"):
            if config.get("args") != [f"{location}/scripts/comfy_mcp_bootstrap.py"]:
                raise ValueError("Comfy 上游启动入口已变化")
            config["args"] = ["-B", f"{TOKEN}/scripts/gemini_comfy.py"]
        result[key] = config
    return result


def layout(root):
    skills, servers = {}, {}
    official = (root / "market-release.json").is_file()
    manifest = read(root / ("market-release.json" if official else "preview-sources.json"))
    subdir = "plugins/market" if official else "plugins/preview"
    for name, meta in manifest["plugins"].items():
        # 一次安装整个扩展的宿主只默认启用稳定包。
        if official and meta["channel"] == "candidate":
            continue
        folder = root / subdir / name
        package = read(folder / MANIFEST)
        if package["name"] != name or package["version"] != meta["version"]:
            raise ValueError("Gemini 插件与市场版本不匹配 " + name)
        additions = servers_for(name, package.get("mcpServers", {}), subdir)
        if additions.keys() & servers.keys():
            raise ValueError("Gemini MCP 服务重名 " + name)
        servers.update(additions)
        entries = list(folder.glob("skills/*/SKILL.md"))
        if len(entries) != meta["skills"]:
            raise ValueError("Gemini 技能数量不符 " + name)
        for entry in entries:
            if entry.parent.name in skills:
                raise ValueError("Gemini 技能重名 " + entry.parent.name)
            skills[entry.parent.name] = entry.parent
    return {
        "name": "full-aigc-plugins",
        "version": manifest.get("release", f"0.1.0-{BUILD}"),
        "description": "通过 Full AIGC 市场提供图像、短片、三维、内容制作和工程设计能力。",
        "mcpServers": servers,
    }, skills


def generate(root):
    manifest, skills = layout(root)
    if (root / MANIFEST).exists() or (root / "skills").exists():
        raise ValueError("请在未生成根扩展的暂存目录执行，避免覆盖现有文件")
    for name, folder in skills.items():
        shutil.copytree(folder, root / "skills" / name)
    write(root / MANIFEST, manifest)


def verify(root):
    from check_preview import file_hashes

    expected, skills = layout(root)
    if expected != read(root / MANIFEST):
        raise ValueError("Gemini 根扩展配置不符")
    if {item.name for item in (root / "skills").iterdir()} != skills.keys():
        raise ValueError("Gemini 根目录技能集合不符")
    for name, folder in skills.items():
        if file_hashes(folder) != file_hashes(root / "skills" / name):
            raise ValueError("Gemini 技能或附属文件不完整 " + name)
    print("Gemini CLI", len(skills), "个技能", len(expected["mcpServers"]), "个服务")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    root = Path.cwd()
    if args.generate:
        generate(root)
    verify(root)
