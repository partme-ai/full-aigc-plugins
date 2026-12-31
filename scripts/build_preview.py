"""为 full-aigc-plugins 的验证分支构建市场。不安装插件，不更新标签。"""

import argparse
import ast
import hashlib
import json
import re
import shutil
import subprocess
import tarfile
import zipfile
import tempfile
from copy import deepcopy
from pathlib import Path

import yaml
from preview_integrity import advisory_hooks, verify_lock
from skill_guidance import enrich, read_cases

CASES = read_cases()

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT.parent / "full-aigc-plugins-repositories"
NAME = "full-aigc-plugins"
HOSTS = (
    ".codex-plugin/plugin.json",
    ".zcode-plugin/plugin.json",
    "kimi.plugin.json",
    ".claude-plugin/plugin.json",
    ".antigravity-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".codebuddy-plugin/plugin.json",
    ".trae-plugin/plugin.json",
    "gemini-extension.json",
)
MARKETS = (
    "marketplace.json",
    ".agents/plugins/marketplace.json",
    "kimi-marketplace.json",
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/marketplace.json",
    ".codebuddy-plugin/marketplace.json",
)
# v1.0.8 首次包含更名后的 plugins/video-shotcraft 正式快照。
BASE = "0d272cf450754bf52f7234197f72e74a0d61bd9e"
BUILD = "preview.20261227.19"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(obj, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def schema(component, version="1.1.0"):
    return f"https://agent-plugins.org/schemas/{version}/{component}.schema.json"


def check_skill(file):
    raw = file.read_text(encoding="utf-8")
    try:
        start, front, body = raw.split("---", 2)
        meta = yaml.safe_load(front)
        if (
            start
            or not body.strip()
            or not isinstance(meta, dict)
            or meta.get("name") != file.parent.name
            or not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", file.parent.name)
            or len(file.parent.name) > 64
            or not isinstance(meta.get("description"), str)
            or not 1 <= len(meta["description"].strip()) <= 1024
        ):
            raise ValueError("技能标识、描述或正文不合法")
    except (ValueError, yaml.YAMLError) as exc:
        raise ValueError(f"{file}: {exc}") from exc
    return meta


def local_file(root, relative):
    p = root / relative
    if not p.resolve().is_relative_to(root.resolve()) or not p.is_file():
        raise ValueError(f"缺少包内文件或路径越界 {p}")
    return p


def native(servers, token, *, google=False):
    result = {}
    for key, service in servers.items():
        if service["type"] != "stdio":
            remote = (
                {"serverUrl": service["url"]}
                if google
                else {
                    "type": "http" if service["type"] == "streamable-http" else "sse",
                    "url": service["url"],
                }
            )
            if "headers" in service:
                remote["headers"] = service["headers"]
            result[key] = remote
            continue
        server = {
            k: deepcopy(v)
            for k, v in service.items()
            if k not in ("type", "cwd", "extensions")
        }
        server["args"] = [
            token + "/" + v[2:]
            if v.startswith("./")
            else v.replace("${PLUGIN_ROOT}", token)
            for v in service.get("args", [])
        ]
        if service.get("args", [])[:1] == ["-m"] and service["command"].startswith(
            "python"
        ):
            server.setdefault("env", {})["PYTHONPATH"] = token
        result[key] = server
    return result


def server_map(root):
    path = root / "mcp.json"
    if path.exists():
        doc = read(path)
        if doc.get("$schema") not in (schema("mcp"), schema("mcp", "1.0.0")):
            raise ValueError(f"{path} 未识别协议")
        servers = doc["mcpServers"]
    elif root.name == "jianyingcraft":
        servers = read(root / ".codex-plugin/mcp.json")["mcpServers"]
        for server in servers.values():
            server["cwd"] = "./"
            server["args"] = ["./" + arg for arg in server["args"]]
    else:
        return {}
    for server in servers.values():
        for value in [server.get("command", ""), *server.get("args", [])]:
            if value.startswith(("./", "${PLUGIN_ROOT}/")):
                local_file(root, value.removeprefix("${PLUGIN_ROOT}/"))
    write(path, {"$schema": schema("mcp"), "mcpServers": servers})
    return servers


def protect_blender_stdio(root):
    """MCP 只允许向 stdout 写协议消息，首次启动的安装日志走 stderr。"""
    launcher = root / "scripts/mcp_bootstrap.py"
    source = launcher.read_text(encoding="utf-8")
    managed = "env.install_sdk(" in source
    if managed:
        # 共享安装器随锁定的 Add-on 分发，只校验包内代码，不修改 ZIP。
        entry = read(root / "runtime.lock.json")["artifacts"]["managedAddon"]
        archive = local_file(root, entry["path"])
        if hashlib.sha256(archive.read_bytes()).hexdigest() != entry["sha256"]:
            raise ValueError("Blender 配套包摘要不符")
        with zipfile.ZipFile(archive) as package:
            source = package.read("partme_blender_mcp/mcp_environment.py").decode("utf-8")
    updated = source
    tools = set()
    for call in ast.walk(ast.parse(source)):
        if not isinstance(call, ast.Call) or ast.unparse(call.func) != "subprocess.run":
            continue
        if not call.args or not isinstance(call.args[0], ast.List):
            continue
        args = call.args[0].elts
        if managed and len(args) >= 4 and isinstance(args[1], ast.Constant) and args[1].value == "-I":
            args = [args[0], *args[2:]]
        if (
            len(args) < 3
            or not isinstance(args[2], ast.Constant)
            or args[2].value not in ("venv", "pip")
        ):
            continue
        tools.add(args[2].value)
        options = {kw.arg: ast.unparse(kw.value) for kw in call.keywords}
        if options.get("stdout") == "sys.stderr":
            continue
        if managed:
            raise ValueError("Blender 配套安装器必须将安装日志写到标准错误")
        segment = ast.get_source_segment(source, call)
        if (
            "stdout" in options
            or "capture_output" in options
            or segment.count("check=True") != 1
        ):
            raise ValueError("Blender 启动器已变化，需检查安装日志的输出流")
        updated = updated.replace(
            segment, segment.replace("check=True", "stdout=sys.stderr, check=True")
        )
    if tools != {"venv", "pip"}:
        raise ValueError("未识别 Blender 首次启动的依赖安装步骤")
    if not managed:
        launcher.write_text(updated, encoding="utf-8", newline="\n")


def protect_minimax_preflight(root):
    """仅对校验过的原始脚本应用预检修复，拒绝漂移的来源。"""
    path = root / "scripts/minimax_video.py"
    if hashlib.sha256(path.read_bytes()).hexdigest() != "b88fbd611bfea9385fbb9e9ebafbfc004077976f99a313d7d91f7567771128d3":
        raise ValueError("MiniMax 预检来源已变更，请重新核对补丁")
    patch = Path(__file__).resolve().parent / "templates/minimax-preflight.patch"
    subprocess.run(["git", "apply", "--no-index", "--unidiff-zero", patch],
                   cwd=root, check=True)
    if hashlib.sha256(path.read_bytes()).hexdigest() != "e052e46d68cb97ac801bbd5d08f26bb602e0103ca30808fc00bb505f34aa387c":
        raise ValueError("MiniMax 预检补丁结果与已测版本不符")


def protect_comfy_platform(root):
    """保留依赖锁定版本，仅在 Windows 安装 pywin32。"""
    path = root / "vendor/comfyui-mcp-server/requirements-pinned.txt"
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != "05d946c17bfa54cfb1693baf6b2d00bb84daf7a7f54786d1595aed989986b0d4":
        raise ValueError("Comfy MCP 依赖锁已变更，请重新核对平台条件")
    path.write_bytes(data.replace(b"pywin32==312", b'pywin32==312; sys_platform == "win32"'))


def persist_comfy_runtime(root):
    """仅适配验证包，保留锁定依赖、上游快照和配置入口。"""
    templates = Path(__file__).resolve().parent / "templates"
    subprocess.run(["git", "apply", "--no-index", "--unidiff-zero",
                    templates / "comfy-runtime.patch"], cwd=root, check=True)
    shutil.copyfile(templates / "comfy_runtime.py", root / "scripts/comfy_runtime.py")


def chat_compatibility(root):
    """保留 hook 逻辑，去掉 Grok 不支持的可选显示字段。"""
    path = root / "hooks/hooks.json"
    if path.exists() and '"statusMessage"' in path.read_text(encoding="utf-8"):
        data = read(path)
        for groups in data["hooks"].values():
            for group in groups:
                for handler in group["hooks"]:
                    handler.pop("statusMessage", None)
        write(path, data)
    if root.name == "comfy-design":
        src = Path(__file__).resolve().parent / "templates/register_workbuddy.py"
        shutil.copyfile(src, root / "scripts/register_workbuddy.py")


def protect_maya_media(root):
    """在市场包内校正 Maya 的视频回执，来源或结果变化时停止。"""
    def hashes():
        return [hashlib.sha256((root / "scripts" / f).read_bytes()).hexdigest()
                for f in ("maya_bridge.py", "media_probe.py")]

    if hashes() != [
        "a3c204e7df3b41115d85bb11f2120584d5aa25d1b449f0ad30fc0aa06e4f831a",
        "4406fd684a0d78e89c2a73a7c7c7badf7076580129d85a9abb8fd9f07a3496d9",
    ]:
        raise ValueError("Maya 视频来源已变更，请重新核对补丁")
    patch = Path(__file__).resolve().parent / "templates/maya-media.patch"
    subprocess.run(["git", "apply", "--no-index", "--unidiff-zero", patch],
                   cwd=root, check=True)
    if hashes() != [
        "690c33290d5d6b370370f8778b35bc971d3b24948dde0a617a9fd5fc52596e6e",
        "f8f9cc4695e7a7ed9558453fa8fd73753fef83693e83c0d3b4de8d390ebeb1de",
    ]:
        raise ValueError("Maya 补丁结果与已测版本不符")
    runner = root / "scripts/maya_runner.py"
    if hashlib.sha256(runner.read_bytes()).hexdigest() != "ab0ecd1cb08d883e45c85054008259c5a6c3486d950cb2b247cf4174c7da72d0":
        raise ValueError("Maya 命令入口来源已变化")
    subprocess.run(["git", "apply", "--no-index", "--unidiff-zero",
                    patch.with_name("maya-runner.patch")], cwd=root, check=True)
    if hashlib.sha256(runner.read_bytes()).hexdigest() != "3171159ebb25a03e9d5c9e0410fce38ddf5bfe9be901485bc964ef2d87798a98":
        raise ValueError("Maya 命令入口与已测版本不符")


def adapt(root):
    skills = sorted(root.glob("skills/*/SKILL.md"))
    if not skills:
        raise ValueError(f"{root} 无可发现技能")
    verify_lock(root)
    changes = {}
    for file in skills:
        meta = check_skill(file)
        change = enrich(file, meta, CASES.get(file.parent.name))
        if change:
            changes[file.parent.name] = change
            check_skill(file)
    if root.name == "comfy-design":
        protect_comfy_platform(root)
        persist_comfy_runtime(root)
    if root.name == "maya-design":
        protect_maya_media(root)
    if root.name == "minimax-design":
        protect_minimax_preflight(root)
    if root.name == "blender-design":
        protect_blender_stdio(root)
        skill = root / "skills/blender-ai-replication"
        for doc in skill.rglob("*.md"):
            old = doc.read_text()
            normalized = re.sub(
                r"/Users/[^/\s]+/(?=partme/blender/|Library/Caches/PartMe/)",
                "$HOME/",
                old,
            )
            if normalized != old:
                doc.write_text(normalized)
        changes[skill.name]["packaged"] = hashlib.sha256(
            (skill / "SKILL.md").read_bytes()
        ).hexdigest()
    if changes:
        write(root / "ai.partme/review-changes.json", changes)
        verify_lock(root, package=True)
    chat_compatibility(root)
    hooks = advisory_hooks(root)
    if hooks:
        write(root / "hooks.json", {"$schema": schema("hooks"), "hooks": hooks})
    codex = read(root / HOSTS[0])
    if codex.get("mcpServers") == "./.mcp.json":
        shutil.copyfile(root / ".mcp.json", root / ".codex-plugin/mcp.json")
        codex["mcpServers"] = "./.codex-plugin/mcp.json"
        write(root / HOSTS[0], codex)
        write(
            root / ".mcp.json",
            {"mcpServers": native(server_map(root), "${CLAUDE_PLUGIN_ROOT}")},
        )
    iface = codex.get("interface", {})
    doc = (
        read(root / "plugin.json")
        if (root / "plugin.json").exists()
        else {
            k: codex[k]
            for k in (
                "name",
                "description",
                "version",
                "license",
                "author",
                "homepage",
                "repository",
                "keywords",
            )
            if k in codex
        }
    )
    if doc["name"] != root.name or codex["name"] != root.name:
        raise ValueError(f"{root.name} 与清单不一致")
    display = iface.get("displayName") or doc.get("displayName") or root.name
    original = doc["version"].split("+")[0]
    build = BUILD
    version = original + ("." if "-" in original else "-") + build
    doc.update(
        {"$schema": schema("plugin"), "displayName": display, "version": version}
    )
    for k in ["description_i18n", "displayName_i18n"]:
        if k in doc:
            doc.setdefault("extensions", {}).setdefault("ai.partme", {})[k] = doc.pop(k)
    write(root / "plugin.json", doc)
    servers = server_map(root)
    common = {
        k: doc[k]
        for k in (
            "name",
            "version",
            "description",
            "license",
            "author",
            "homepage",
            "repository",
            "keywords",
        )
        if k in doc
    }
    for path, token in zip(
        HOSTS,
        (
            "",
            "${ZCODE_PLUGIN_ROOT}",
            "${KIMI_PLUGIN_ROOT}",
            "${CLAUDE_PLUGIN_ROOT}",
            "${PLUGIN_ROOT}",
            "${CURSOR_PLUGIN_ROOT}",
            "${CODEBUDDY_PLUGIN_ROOT}",
            ".",
            "${extensionPath}",
        ),
    ):
        file = root / path
        old = read(file) if file.exists() else {}
        if old.get("name", root.name) != root.name:
            raise ValueError(f"{path} 与 {root.name} 不一致")
        host = dict(old or common, name=root.name, version=version)
        if path == HOSTS[3]:
            host = {
                k: v
                for k, v in host.items()
                if k not in ("displayName", "displayName_i18n", "description_i18n")
            }
            host.setdefault("skills", "./skills/")
            if servers and not (root / ".mcp.json").exists():
                write(root / ".mcp.json", {"mcpServers": native(servers, token)})
        elif path == HOSTS[4]:
            host = {k: v for k, v in host.items() if k not in ("keywords", "homepage")}
            host.update(
                {
                    "$schema": "https://antigravity.google/schemas/v1/plugin.json",
                    "displayName": display,
                }
            )
            if servers:
                write(
                    root / "mcp_config.json",
                    {"mcpServers": native(servers, token, google=True)},
                )
        else:
            if path in HOSTS[:3]:
                host.setdefault("skills", "./skills/")
            if path == HOSTS[1]:
                host.setdefault("displayName", display)
                if root.name == "comfy-design":
                    key = host["userConfig"]["comfy_api_key"]
                    if key.get("required") is False:
                        # ZCode 对可选变量也会提前展开。留空继续使用原有 OAuth 路径。
                        key.setdefault("default", "")
                if host.get("icon") and not (root / host["icon"]).is_file():
                    host.pop("icon")
            if path == HOSTS[8] and not old:
                host = {k: host[k] for k in ("name", "version", "description")}
            if servers and (
                not host.get("mcpServers")
                or host.get("mcpServers") == "./.mcp.json"
                and path != HOSTS[0]
            ):
                host["mcpServers"] = native(
                    servers, token or ".", google=path == HOSTS[8]
                )
        write(file, host)
    return {
        "name": root.name,
        "version": version,
        "description": doc["description"],
        "source": "./plugins/" + root.name,
        "displayName": display,
        "interface": iface,
        "componentTypes": ["skills"] + (["mcp"] if servers else []),
    }


def codex_marketplace(catalog, plugins):
    """市场展示名与订阅 ID 独立，两个渠道共用目录中的市场元数据。"""
    return {
        "name": catalog["name"],
        "description": catalog["description"],
        "owner": {"name": "PartMe.AI", "url": "https://github.com/partme-ai"},
        "interface": {"displayName": catalog["displayName"]},
        "plugins": plugins,
    }


def catalogs(out, items):
    common = {
        "name": NAME,
        "owner": {"name": "PartMe.AI"},
        "description": "Full AIGC 多宿主验证版",
    }
    desktop, codex, zcode, kimi = [], [], [], []
    for item in items:
        basic = {k: item[k] for k in ("name", "version", "description", "source")}
        desktop.append(basic)
        zcode.append({k: v for k, v in item.items() if k != "interface"})
        codex.append(
            dict(
                basic,
                source={"source": "local", "path": item["source"]},
                policy={"installation": "AVAILABLE", "authentication": "ON_USE"},
                category="Creativity",
                interface=item["interface"],
            )
        )
        kimi.append(
            {
                "id": item["name"],
                "displayName": item["displayName"],
                "source": item["source"],
            }
        )
    write(out / MARKETS[0], dict(common, plugins=zcode))
    write(out / MARKETS[1], codex_marketplace(read(ROOT / "catalog.json"), codex))
    write(
        out / MARKETS[2],
        {"version": "2", "displayName": common["description"], "plugins": kimi},
    )
    for path in MARKETS[3:]:
        write(out / path, dict(common, plugins=desktop))


def export(repo, commit, target):
    # 只读取 Git 对象，避免把工作区内未提交的配置、临时素材或依赖带入验证包。
    excluded = {
        ".git",
        ".codegraph",
        ".github",
        ".zcode",
        ".agents",
        ".kimi-code",
        ".worktrees",
        ".mimosa",
        ".superpowers",
        "openspec",
        "tests",
        "test",
        "evidence",
        "evaluation-results",
        "product-docs",
        "host-acceptance",
        ".idea",
        ".local",
        ".venv",
        "node_modules",
        "__pycache__",
    }
    with tempfile.TemporaryFile() as buf:
        subprocess.run(
            ["git", "-C", repo, "archive", "--format=tar", commit],
            stdout=buf,
            check=True,
        )
        buf.seek(0)
        with tarfile.open(fileobj=buf) as archive:
            for member in archive:
                name = Path(member.name)
                if name.is_absolute() or ".." in name.parts:
                    raise ValueError(f"越界文件 {name}")
                if name.parts[0] == "docs" and not (
                    target.name == "blender-design"
                    and name.name in {"getting-started.zh-CN.md", "getting-started.md"}
                ):
                    continue
                if (
                    member.isdir()
                    or name.parts[0] in excluded
                    or name.name in {".DS_Store", ".gitignore"}
                ):
                    continue
                if (
                    "__pycache__" in name.parts
                    or name.suffix == ".pyc"
                    or name.parts[0].startswith("host-acceptance-")
                ):
                    continue
                if not member.isfile() or name.name in {
                    ".env",
                    "credentials.json",
                    "connection.json",
                }:
                    raise ValueError(f"{repo.name} 非分发文件 {name}")
                file = target / name
                file.parent.mkdir(parents=True, exist_ok=True)
                with archive.extractfile(member) as src, file.open("wb") as dest:
                    shutil.copyfileobj(src, dest)
                file.chmod(member.mode & 0o777)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()


def add_editor(dist, target):
    receipt = read(dist / "build-info.json")
    if receipt.get("schema") != "jianyingcraft-dist/v1":
        raise ValueError("剪辑编辑器构建清单无效")
    for name, spec in receipt["files"].items():
        file = local_file(dist, name)
        if (
            name != file.name
            or hashlib.sha256(file.read_bytes()).hexdigest() != spec["sha256"]
        ):
            raise ValueError(f"剪辑编辑器制品不匹配 {name}")
        dest = target / "ui/dist" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file, dest)
    write(target / "ui/dist/build-info.json", receipt)


def build(out, editor):
    out.mkdir(parents=True, exist_ok=False)
    catalog = read(ROOT / "catalog.json")
    versions = {
        p["localDirectory"]: p for p in catalog["plugins"] + catalog["candidatePlugins"]
    }
    packages, sources = [], {}
    pins = read(Path(__file__).with_name("preview-inputs.json"))
    for repo in sorted(SOURCES.glob("*-plugin")):
        if not (repo / HOSTS[0]).is_file():
            continue
        entry = versions.get(repo.name)
        name = entry["id"] if entry else read(repo / HOSTS[0])["name"]
        if not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", name) or name in sources:
            raise ValueError(f"重复或无效的插件名称 {name}")
        ref = "v" + entry["version"] if entry else pins[name]["commit"]
        commit = git(repo, "rev-parse", ref + "^{commit}")
        if repo.name != pins[name]["repository"] or commit != pins[name]["commit"]:
            raise ValueError("插件来源与已核对的版本不同 " + name)
        target = out / "plugins" / name
        if name != "blender-design" and (ROOT / "plugins" / name).is_dir():
            # 已在公开市场分发的内容从市场 Git 对象读，沿用发行时的路径与许可处理。
            export(ROOT, BASE + ":plugins/" + name, target)
        else:
            export(repo, commit, target)
        if entry and read(target / "plugin.json")["version"] != entry["version"]:
            raise ValueError(f"{name} 标签版本不符")
        if name == "dreamina-design":
            # 统一使用已核对标签与提交的正式快照，并对上游和工作副本进行摘要比对。
            lock = read(repo / "skills.lock.json")
            upstream = ROOT.parent / "full-aigc-skills-repositories/dreamina-skills"
            source = lock["sources"][0]
            if source["sha"] != git(
                upstream, "rev-parse", source["ref"] + "^{commit}"
            ) or git(upstream, "status", "--porcelain", "skills"):
                raise ValueError("即梦上游提交不匹配或存在未提交改动")
            subprocess.run(
                [
                    "python3",
                    "-B",
                    target / "scripts/vendor/skill_vendor.py",
                    "update",
                    "--source-ref",
                    "dreamina-skills=" + source["ref"],
                    "--source-path",
                    "dreamina-skills=" + str(upstream),
                    "--expected-sha",
                    "dreamina-skills=" + source["sha"],
                ],
                cwd=target,
                check=True,
            )
            if read(target / "skills.lock.json") != lock:
                raise ValueError("即梦聚合技能与锁定来源不一致")
        if name == "easyeda":
            upstream = ROOT.parent / "full-aigc-skills-repositories/easyeda-skills"
            subprocess.run(
                [
                    "python3",
                    "-B",
                    target / "scripts/sync_skills.py",
                    "--source",
                    upstream,
                ],
                check=True,
            )
            if read(target / "skill-snapshot.json") != read(
                repo / "skill-snapshot.json"
            ):
                raise ValueError("EasyEDA 快照与独立技能仓不符")
        if name == "jianyingcraft":
            add_editor(editor, target)
        sources[name] = {"repository": repo.name, "commit": commit}
        packages.append(adapt(target))
    if not {i["id"] for i in versions.values()} <= sources.keys():
        raise ValueError("部分已登记插件缺失")
    if sources.keys() != pins.keys():
        raise ValueError("来源缺失")
    catalogs(out, packages)
    write(out / "preview-sources.json", sources)
    print(
        len(packages),
        "个验证包",
        len(list(out.glob("plugins/*/skills/*/SKILL.md"))),
        "个技能",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--editor-dist", type=Path, required=True)
    args = parser.parse_args()
    build(args.output.resolve(), args.editor_dist.resolve())
