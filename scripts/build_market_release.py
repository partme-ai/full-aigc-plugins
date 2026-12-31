"""根据验收提交和目录资格生成正式分发文件。只写入新目录。"""

import argparse
import json
import shutil
import subprocess
from pathlib import Path

from build_preview import HOSTS, MARKETS, ROOT, codex_marketplace, read, write
from gemini_market import generate
from host_preview import CODEX, codex_copy, google_archive
from preview_integrity import verify_lock
from stage_preview import REPO, REF, archive

ACCEPTED = "2c3c02221c11922485f18856797592195d3480c8"
VERSION = "1.0.9"


def release_codex_market(catalog, plugins):
    # 旧验收包可能缺少市场展示名，插件卡片也可能包含仅安装后使用的相对资源路径。
    for plugin in plugins:
        interface = plugin["interface"]
        plugin["interface"] = {
            key: interface[key] for key in ("displayName", "shortDescription") if key in interface
        }
    return codex_marketplace(catalog, plugins)


def build(source, out):
    def git(*args):
        return subprocess.check_output(["git", "-C", source, *args], text=True).strip()

    if (git("remote", "get-url", "origin") != REPO + ".git"
            or git("rev-parse", "HEAD") != ACCEPTED or git("status", "--porcelain")):
        raise ValueError("需要指定市场验收提交的干净检出")
    catalog = read(ROOT / "catalog.json")
    original = read(source / "preview-sources.json")
    release = dict(repository=REPO + ".git", ref="main", release=VERSION,
                   verifiedCommit=ACCEPTED, plugins={}, dsh={})
    out.mkdir()
    digests = {}
    for item in catalog["plugins"] + catalog["candidatePlugins"]:
        name = item["id"]
        if item in catalog["candidatePlugins"]:
            if item["status"] != "release_candidate_installable":
                continue
            channel = "candidate"
        else:
            channel = "stable"
        info = original["plugins"][name]
        old = info["version"]
        upstream = item["version"]
        if old not in [upstream + sep + "preview.20261227.19" for sep in (".", "-")]:
            raise ValueError("验收版本与目录不匹配 " + name)
        version = upstream + "+market.2"
        path = "./plugins/market/" + name
        release["plugins"][name] = dict(info, version=version, path=path,
                                         channel=channel, sourceVersion=upstream)
        release["dsh"][name] = original["dsh"][name]
        package = out / path
        shutil.copytree(source / info["path"], package)
        for filename in ("plugin.json", "package.json", *HOSTS):
            file = package / filename
            file.write_bytes(file.read_bytes().replace(
                f'"{old}"'.encode(), f'"{version}"'.encode()))
        verify_lock(package, package=True)
        codex_copy(package, out / CODEX / name)
        digests[name] = google_archive(package, out / "antigravity" / (name + ".zip"), archive)
    for path in (*MARKETS, "antigravity/marketplace.json"):
        data = (source / path).read_text(encoding="utf-8")
        market = json.loads(data.replace("Full AIGC 多宿主验证版", "Full AIGC Plugins")
                            .replace("plugins/preview/", "plugins/market/").replace(REF, "main"))
        selected = []
        for entry in market["plugins"]:
            name = entry.get("id") or entry["name"]
            if name not in release["plugins"]:
                continue
            if "version" in entry:
                entry["version"] = release["plugins"][name]["version"]
            if path.startswith("antigravity/"):
                entry["source"]["sha256"] = digests[name]
            if release["plugins"][name]["channel"] == "candidate":
                if "displayName" in entry:
                    entry["displayName"] += "（测试候选）"
            selected.append(entry)
        if path == MARKETS[1]:
            market = release_codex_market(catalog, selected)
        else:
            market["plugins"] = selected
        write(out / path, market)
    write(out / "market-release.json", release)
    generate(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    build(args.source.resolve(), args.out.resolve())
