"""验证同仓渠道、宿主清单、技能摘要和官方 JSON Schema，不运行第三方服务。"""

import argparse
import hashlib
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from build_preview import HOSTS, MARKETS, check_skill, local_file, read
from field_cases import load_cases, validate
from local_routes import verify_route
from portable_guides import verify_links
from host_preview import CODEX, codex_copy, google_layout
from jsonschema import Draft202012Validator
from preview_integrity import verify_lock
from stage_preview import REF, REPO, SUBDIR


def require(value, message):
    if not value:
        raise ValueError(message)


def file_hashes(folder):
    return {
        f.relative_to(folder): hashlib.sha256(f.read_bytes()).digest()
        for f in folder.rglob("*")
        if f.is_file()
    }


def verify(root, schemas):
    official = (root / "market-release.json").is_file()
    preview = read(root / ("market-release.json" if official else "preview-sources.json"))
    ref = "main" if official else REF
    subdir = "plugins/market" if official else SUBDIR
    entries = preview["plugins"]
    cases = load_cases()
    checked = set()
    require(
        preview["repository"] == REPO + ".git" and preview["ref"] == ref, "市场地址不符"
    )
    for relative in (*MARKETS, "antigravity/marketplace.json"):
        market = read(root / relative)
        names = set()
        for item in market["plugins"]:
            name = item.get("name") or item["id"]
            require(name not in names and name in entries, "插件重复或越界 " + name)
            names.add(name)
            path = f"./{subdir}/{name}"
            source = item["source"]
            if relative == MARKETS[1]:
                require(
                    source == {"source": "local", "path": f"./{CODEX}/{name}"},
                    name + " Codex 来源不符",
                )
                with tempfile.TemporaryDirectory() as tmp:
                    expected = Path(tmp) / name
                    codex_copy(root / path, expected)
                    actual = root / CODEX / name
                    require(
                        file_hashes(expected) == file_hashes(actual),
                        name + " Codex 副本不一致",
                    )
            elif relative == MARKETS[2]:
                require(
                    source == f"{REPO}/tree/{ref}/{path[2:]}", name + " Kimi 来源不符"
                )
            elif relative.startswith("antigravity/"):
                package = local_file(root, f"antigravity/{name}.zip")
                require(
                    source["url"]
                    == f"https://raw.githubusercontent.com/partme-ai/full-aigc-plugins/{ref}/antigravity/{name}.zip",
                    name + " ZIP 来源不符",
                )
                require(
                    hashlib.sha256(package.read_bytes()).hexdigest()
                    == source["sha256"],
                    name + " ZIP 摘要不符",
                )
                with (
                    zipfile.ZipFile(package) as z,
                    tempfile.TemporaryDirectory() as tmp,
                ):
                    expected = Path(tmp) / name
                    shutil.copytree(root / path, expected)
                    google_layout(expected)
                    require(
                        {
                            Path(n): hashlib.sha256(z.read(n)).digest()
                            for n in z.namelist()
                        }
                        == file_hashes(root / "antigravity/bulk" / name),
                        name + " 批量包与 ZIP 不一致",
                    )
                    for f in z.namelist():
                        require(
                            z.read(f) == local_file(expected, f).read_bytes(),
                            name + " ZIP 不一致 " + f,
                        )
                    for f in (root / path).glob("skills/*/SKILL.md"):
                        require(
                            f.relative_to(root / path).as_posix() in z.namelist(),
                            name + " ZIP 遗漏技能",
                        )
            else:
                require(source == path, name + " 来源不符")
        require(names == entries.keys(), "清单缺项 " + relative)
    counts = {"plugin": 0, "mcp": 0, "hooks": 0, "skills": 0}
    validators = {
        key: Draft202012Validator(read(schemas / (key + ".schema.json")))
        for key in ["plugin", "mcp", "hooks"]
    }
    for name, entry in entries.items():
        require(
            re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", name)
            and entry["path"] == f"./{subdir}/{name}",
            name + " 目录不符",
        )
        folder = root / entry["path"]
        for key, validator in validators.items():
            file = folder / (key + ".json")
            if file.exists():
                validator.validate(read(file))
                counts[key] += 1
        for host in ("plugin.json", *HOSTS):
            info = read(local_file(folder, host))
            require(
                info["name"] == name and info["version"] == entry["version"],
                name + " 宿主身份不符 " + host,
            )
        skills = list(folder.glob("skills/*/SKILL.md"))
        require(len(skills) == entry["skills"] > 0, name + " 技能数不符")
        verify_lock(folder)
        for skill in skills:
            meta = check_skill(skill)
            validate(skill, cases)
            verify_links(skill.parent)
            verify_route(skill, cases, packaged=True)
            require(skill.parent.name not in checked, "技能重复 " + skill.parent.name)
            checked.add(skill.parent.name)
            require(
                re.search("[一-龥]", meta["description"]), str(skill) + " 缺中文触发语"
            )
            require(len(skill.read_text().splitlines()) < 500, str(skill) + " 过长")
            for path in ["references/anti-patterns.md", "references/faq-deep.md"]:
                local_file(skill.parent, path)
            counts["skills"] += 1
    subprocess.run(
        [
            "node",
            "--input-type=module",
            "-e",
            """
import {validatePortableMcp} from './scripts/portable-mcp-config.mjs';
for (const path of process.argv.slice(1)) {
 const errors=validatePortableMcp(path);
 if (errors.length) throw new Error(path+' '+errors.join(', '));
}""",
            *[str(root / e["path"]) for e in entries.values()],
        ],
        cwd=Path(__file__).resolve().parents[1],
        check=True,
    )
    if official:
        catalog = read(root / "catalog.json")
        eligible = {p["id"] for p in catalog["plugins"]}
        eligible.update(p["id"] for p in catalog["candidatePlugins"]
                        if p["status"] == "release_candidate_installable")
        require(entries.keys() == eligible, "正式目录与发布资格不一致")
        require(len(checked) == 183 and checked <= cases.keys(), "正式技能案例缺失")
    else:
        require(checked == cases.keys(), "案例与市场技能不一致")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--schemas", type=Path, required=True)
    args = parser.parse_args()
    print(verify(args.root.resolve(), args.schemas.resolve()))
