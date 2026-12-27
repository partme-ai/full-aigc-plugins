"""构建前校验原锁，保留上游来源，单独标识安装包摘要。"""

import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path


def sorted_paths(files):
    # WindowsPath 对大小写折叠，原锁采用逐段区分大小写的 POSIX 顺序。
    return sorted(files, key=lambda p: p.parts)


def digest(folder, raw=False):
    plugin = folder.parent.parent
    if plugin.name == "content-factory":
        # 原仓用 Node 的 localeCompare 排序，复用其摘要算法。
        return subprocess.check_output(
            [
                "node",
                "--input-type=module",
                "-e",
                "import {hashSkillDir} from './scripts/vendor/skill_vendor.mjs'; console.log(await hashSkillDir(process.argv[1]))",
                str(folder),
            ],
            cwd=plugin,
            text=True,
        ).strip()
    result = hashlib.sha256()
    for file in sorted_paths(f for f in folder.rglob("*") if f.is_file()):
        relative = file.relative_to(folder)
        if (
            not raw
            and plugin.name != "minimax-design"
            and (
                any(
                    part.startswith(".") or part == "__pycache__"
                    for part in relative.parts
                )
                or file.suffix in {".pyc", ".pyo"}
            )
        ):
            continue
        result.update(relative.as_posix().encode() + b"\0")
        data = file.read_bytes()
        result.update(
            data if raw else hashlib.sha256(data).hexdigest().encode() + b"\n"
        )
    return result.hexdigest()


def verify_lock(root, *, package=False):
    path = root / "skills.lock.json"
    if not path.is_file():
        return
    data = json.loads(path.read_text())

    def compare(mapping, name, actual):
        if not package and mapping[name] != actual:
            raise ValueError(f"原始技能摘要不一致 {root.name}/{name}")
        mapping[name] = actual

    for source in data.get("sources", []):
        for name in source["skills"]:
            folder = (root / source["dest"] / name).resolve()
            if (
                folder.parent != (root / "skills").resolve()
                or not (folder / "SKILL.md").is_file()
            ):
                raise ValueError(f"技能路径无效 {folder}")
            compare(source["sha256"], name, digest(folder))
    if root.name == "dreamina-novel":
        for name in data["skills"]:
            compare(data["skills"], name, digest(root / "skills" / name, raw=True))
    if "files_sha256" in data:
        for name in data["files_sha256"]:
            compare(
                data["files_sha256"],
                name,
                hashlib.sha256((root / name).read_bytes()).hexdigest(),
            )
        for name in data["skills_sha256"]:
            compare(
                data["skills_sha256"],
                name,
                data["files_sha256"][f"skills/{name}/SKILL.md"],
            )
        if package:
            for f in (root / "skills").rglob("*"):
                if f.is_file():
                    data["files_sha256"][f.relative_to(root).as_posix()] = (
                        hashlib.sha256(f.read_bytes()).hexdigest()
                    )
    if package and data != json.loads(path.read_text()):
        original = root / "ai.partme/upstream-skills.lock.json"
        original.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, original)
        data["distribution"] = {
            "upstreamLock": "ai.partme/upstream-skills.lock.json",
            "changes": "ai.partme/review-changes.json",
        }
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        verify_lock(root)


def advisory_hooks(root):
    file = root / "hooks/hooks.json"
    if not file.is_file():
        return {}
    events = {}
    for event, groups in json.loads(file.read_text()).get("hooks", {}).items():
        if event not in ("SessionStart", "UserPromptSubmit"):
            continue
        for group in groups:
            for handler in group.get("hooks", []):
                match = re.fullmatch(
                    r'python3 "\$\{CLAUDE_PLUGIN_ROOT\}/hooks/(env_check\.py|check_[a-z_]+_intent\.py)"',
                    handler.get("command", ""),
                )
                if not match or handler.get("type") != "command":
                    continue
                name = match.group(1)
                if (event == "SessionStart") != (name == "env_check.py") or not (
                    file.parent / name
                ).is_file():
                    raise ValueError(f"无法映射 {event} {name}")
                events.setdefault(event, []).append(
                    {
                        "command": "python3",
                        "args": [
                            "$" + "{PLUGIN_ROOT}/ai.partme/advisory.py",
                            event,
                            name,
                        ],
                    }
                )
    if events:
        adapter = root / "ai.partme/advisory.py"
        adapter.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(__file__).parent / "templates/advisory.py", adapter)
    return events
