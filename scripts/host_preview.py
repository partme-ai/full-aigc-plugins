"""为有版本或加载限制的宿主生成可验证的同仓副本。"""

import hashlib
import shutil
from pathlib import Path

from build_preview import local_file, read, schema, write
from preview_integrity import verify_lock

CODEX = "plugins/codex"
ALIAS = {"blender-design": "b", "dreamina-design": "d", "jianyingcraft": "j"}
# 仅移动连续的原始章节。入口保留完整开场、结束检查及指向原文的必读链接。
SECTIONS = {
    "baoyu-xhs-images": (
        "## Layouts (8)",
        "## File Layout",
        "选择样式、布局、配色和参考图",
    ),
    "minimalist-product-ad-generator": (
        "## STEP 2:",
        "## STEP 9:",
        "制作简报、叙事、动效、文案、锚点、分镜与视频生成（第 2 至 8 步）",
    ),
    "paper-collage-explainer-generator": (
        "## STEP 2:",
        "## STEP 5:",
        "审批制作计划、静帧规格和静帧成稿（第 2 至 4 步）",
    ),
}


def codex_copy(package, dest):
    omit = {"hooks.json"}
    if package.name == "blender-design":
        # Codex 0.180 优先加载根清单时会截断模型可见的工具。仅在 Codex
        # 副本使用原生清单，完整保留各工具的参数、审批和按需加载行为。
        native = read(local_file(package, ".codex-plugin/plugin.json"))
        if native.get("name") != package.name or native.get("mcpServers") != "./.codex-plugin/mcp.json":
            raise ValueError("Blender Design 缺少 Codex 原生 MCP 入口")
        config = read(local_file(package, native["mcpServers"]))
        server = config.get("mcpServers", {}).get("partme_blender", {})
        if server.get("command") != "node" or server.get("args") != ["scripts/mcp_bootstrap.mjs"]:
            raise ValueError("Blender Design 的 Codex 启动器与预期不符")
        local_file(package, server["args"][0])
        omit.add("plugin.json")
    shutil.copytree(
        package,
        dest,
        ignore=lambda path, names: omit if Path(path) == package else (),
    )
    if package.name == "comfy-design":
        hook = Path(__file__).resolve().parent / "templates/comfy_codex_intent.py"
        shutil.copyfile(hook, dest / "hooks/check_comfy_intent.py")
    for component in ("plugin", "mcp"):
        file = dest / (component + ".json")
        if not file.exists():
            continue
        doc = read(file)
        doc["$schema"] = schema(component, "1.0.0")
        if component == "plugin":
            title = doc.pop("displayName")
            doc.setdefault("extensions", {}).setdefault("com.openai", {}).setdefault(
                "interface",
                read(dest / ".codex-plugin/plugin.json").get("interface", {}),
            ).setdefault("displayName", title)
        write(file, doc)


def google_layout(folder):
    alias = ALIAS.get(folder.name)
    if alias:
        for filename in ["mcp.json", "mcp_config.json"]:
            file = folder / filename
            doc = read(file)
            servers = doc["mcpServers"]
            if len(servers) != 1:
                raise ValueError("不能合并多个 MCP 服务")
            doc["mcpServers"] = {alias: next(iter(servers.values()))}
            write(file, doc)
    changed = False
    for entry in folder.glob("skills/*/SKILL.md"):
        raw = entry.read_text()
        if len(raw.split("---", 2)[2].encode()) < 24000:
            continue
        name = entry.parent.name
        start, end, title = SECTIONS[name]
        i = raw.index("\n" + start) + 1
        j = raw.index("\n" + end, i) + 1
        ref = entry.parent / "references/extended-workflow.md"
        if ref.exists():
            raise ValueError("不可覆盖已有参考文档")
        ref.write_text(raw[i:j], encoding="utf-8", newline="\n")
        link = f"继续之前必须阅读[{title}](references/extended-workflow.md)，按原顺序执行。文中相对路径以本技能根目录为准。\n\n"
        body = raw[:i] + link + raw[j:]
        if len(body.encode()) >= 24000 or body.replace(link, ref.read_text()) != raw:
            raise ValueError("分段不完整 " + name)
        entry.write_text(body, encoding="utf-8", newline="\n")
        report = folder / "ai.partme/review-changes.json"
        changes = read(report)
        changes[name]["packaged"] = hashlib.sha256(entry.read_bytes()).hexdigest()
        write(report, changes)
        changed = True
    if changed:
        original = folder / "ai.partme/upstream-skills.lock.json"
        if original.exists():
            shutil.copyfile(original, folder / "skills.lock.json")
        verify_lock(folder, package=True)


def google_archive(root, dest, archive):
    # agy 按仓库子目录批量安装。ZIP 与批量路径来自同一份文件。
    folder = dest.parent / "bulk" / root.name
    omit = {".antigravity-plugin", ".mcp.json", "AGENTS.md", "commands"}

    def ignored(path, names):
        if Path(path) == root:
            return omit
        if Path(path) == root / "hooks":
            return {"hooks.json"}
        return set()

    shutil.copytree(root, folder, ignore=ignored)
    google_layout(folder)
    return archive(folder, dest)
