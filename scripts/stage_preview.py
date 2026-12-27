"""从审查后的包生成验证分支内容。输出空目录，禁止直接改写已安装的市场。"""

import argparse
import hashlib
import shutil
import zipfile
from pathlib import Path

from build_preview import BASE, MARKETS, ROOT, git, read, write
from field_cases import load_cases, package_cases
from host_preview import CODEX, codex_copy, google_archive

REPO = "https://github.com/partme-ai/full-aigc-plugins"
REF = "verify-aigc-20261227"
SUBDIR = "plugins/preview"


def archive(folder, dest, exclude=()):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "x") as z:
        for file in sorted(folder.rglob("*")):
            rel = file.relative_to(folder)
            if (
                file.is_file()
                and rel.parts[0] not in exclude
                and rel.as_posix() not in exclude
            ):
                entry = zipfile.ZipInfo(rel.as_posix())
                entry.external_attr = (file.stat().st_mode & 0xFFFF) << 16
                z.writestr(entry, file.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    return hashlib.sha256(dest.read_bytes()).hexdigest()


def short_paths(root):
    examples = (
        root
        / "skills/easyeda-format-skill/upstream/companions/easyeda-file-format-v2/examples/easyeda-pro-v2.2-format-example"
    )
    target = root / "skills/easyeda-format-skill/references/v2-examples.zip"
    checksum = archive(examples, target)
    records = {
        v["path"]: v["sha256"] for v in read(root / "skill-snapshot.json")["files"]
    }
    with zipfile.ZipFile(target) as z:
        for path in examples.rglob("*"):
            if path.is_file() and (
                hashlib.sha256(
                    z.read(path.relative_to(examples).as_posix())
                ).hexdigest()
                != records[path.relative_to(root).as_posix()]
            ):
                raise ValueError(f"官方样例未完整保留 {path}")
    write(
        root / "ai.partme/archives.json",
        {
            target.relative_to(root).as_posix(): {
                "destination": examples.relative_to(root).as_posix(),
                "sha256": checksum,
            }
        },
    )
    shutil.rmtree(examples)
    with (target.parent / "bundled-official.md").open("a") as f:
        f.write(
            "\n## Windows 路径兼容\n\n市场包保留原始 .epro 文件。已展开的 V2 示例工程另存为 [v2-examples.zip](v2-examples.zip)，可在工作副本解压查看。原始目录和摘要记录在包根 ai.partme/archives.json，验证原始快照前请在副本中还原目录。不要修改宿主缓存。\n"
        )


def dsh(root, info):
    manifest = root / "package.json"
    pkg = read(manifest) if manifest.is_file() else {"type": "module", "private": True}
    if not pkg.get("dsh"):
        # 复用本市场的标准技能提供器，MCP 仍由宿主按需授权。
        template = (ROOT / "plugins/dreamina-design/dsh/lib/index.js").read_text()
        adapter = root / "dsh/lib/index.js"
        adapter.parent.mkdir(parents=True, exist_ok=True)
        adapter.write_text(template.replace("dreamina-design", root.name))
        pkg.update(
            main="./dsh/lib/index.js",
            name=root.name,
            type="module",
            dsh={"bundle": {"patch": "./dsh/cordis.patch.yml"}},
        )
        (root / "dsh/cordis.patch.yml").write_text(
            f"- insert:\n    - id: {root.name}-plugin\n      name: {root.name}\n"
        )
    pkg["version"] = info["version"]
    if (
        not (root / pkg["main"]).is_file()
        or not (root / pkg["dsh"]["bundle"]["patch"]).is_file()
    ):
        raise ValueError("DSH 入口缺失 " + root.name)
    write(manifest, pkg)
    return pkg["name"]


def stage(build, out):
    if (
        git(ROOT, "remote", "get-url", "origin") != REPO + ".git"
        or git(ROOT, "rev-parse", BASE) != BASE
    ):
        raise ValueError("不是指定的市场来源")
    pins = read(Path(__file__).with_name("preview-inputs.json"))
    sources = read(build / "preview-sources.json")
    out.mkdir(parents=True, exist_ok=False)
    cases = load_cases()
    entries, google, packages = {}, {}, {}
    for name, pin in pins.items():
        if pin["org"] == "full-work-plugins":
            continue
        if sources[name] != {k: pin[k] for k in ("commit", "repository")}:
            raise ValueError("来源锁不匹配 " + name)
        root = out / SUBDIR / name
        shutil.copytree(build / "plugins" / name, root)
        info = read(root / "plugin.json")
        if (
            info["name"] != name
            or "-preview." not in info["version"]
            and ".preview." not in info["version"]
        ):
            raise ValueError("身份无效 " + name)
        package_cases(root, cases)
        if name == "easyeda":
            from portable_guides import preserve_rules
            preserve_rules(root)
            short_paths(root)
        packages[name] = dsh(root, info)
        path = f"./{SUBDIR}/{name}"
        entries[name] = dict(
            pin,
            path=path,
            version=info["version"],
            skills=len(list(root.glob("skills/*/SKILL.md"))),
        )
        zip_path = "antigravity/" + name + ".zip"
        codex_copy(root, out / CODEX / name)
        sha = google_archive(root, out / zip_path, archive)
        google[name] = {
            "name": name,
            "displayName": info["displayName"],
            "description": info["description"],
            "version": info["version"],
            "source": {
                "url": f"https://raw.githubusercontent.com/partme-ai/full-aigc-plugins/{REF}/{zip_path}",
                "sha256": sha,
            },
        }
    write(
        out / "antigravity/marketplace.json",
        {"name": "full-aigc-plugins", "plugins": list(google.values())},
    )
    write(
        out / "preview-sources.json",
        {
            "repository": REPO + ".git",
            "base": BASE,
            "ref": REF,
            "plugins": entries,
            "dsh": packages,
        },
    )
    for path in MARKETS:
        market = read(build / path)
        identity = "id" if path == MARKETS[2] else "name"
        market["plugins"] = [
            item for item in market["plugins"] if item[identity] in entries
        ]
        if len(market["plugins"]) != len(entries):
            raise ValueError("清单缺项 " + path)
        for item in market["plugins"]:
            name = item[identity]
            src = entries[name]["path"]
            if path == MARKETS[1]:
                item["source"]["path"] = f"./{CODEX}/{name}"
                iface = item["interface"]
                item["interface"] = {
                    key: iface[key]
                    for key in ("displayName", "shortDescription")
                    if key in iface
                }
            elif path == MARKETS[2]:
                item["source"] = f"{REPO}/tree/{REF}/{SUBDIR}/{name}"
            else:
                item["source"] = src
        write(out / path, market)
    print(
        len(entries), "个验证插件", sum(v["skills"] for v in entries.values()), "个技能"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    stage(args.build.resolve(), args.output.resolve())
