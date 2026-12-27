"""按来源摘要装配中文操作指南。保留原入口，凭据示例改用会话环境。"""

import hashlib
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).with_name("zh-guides")
GUIDES = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def credential_examples(text, lang):
    hint = {
        "zh": "请在新会话中从本地密钥管理器注入令牌",
        "en": "Inject the token from a local secret store in a fresh shell",
    }[lang]
    updated, count = re.subn(
        r"""(?m)^PARTME_BLENDER_REMOTE_TOKEN=(['"])[^'"\r\n]+\1 python3 scripts/mcp_bootstrap\.py """,
        ': "$' + "{PARTME_BLENDER_REMOTE_TOKEN:?" + hint + '}"\n'
        "export PARTME_BLENDER_REMOTE_TOKEN\npython3 scripts/mcp_bootstrap.py ",
        text,
    )
    if count != 1:
        raise ValueError("远程令牌示例数量不符")
    return updated


def safe_original(name, old):
    if name != "minimax-design-use":
        return old
    old = old.replace(
        "then `export MINIMAX_API_KEY=...` (shell config or\n  project `.env`)",
        "then inject MINIMAX_API_KEY from a local secret store",
    )
    old = old.replace(
        "npm install -g mmx-cli && mmx auth login --api-key sk-xxx",
        "npm install -g mmx-cli && mmx auth login --help",
    )
    start = old.index("Persist it on any OS")
    end = old.index("## Never do", start)
    return (
        old[:start]
        + """For Bash and PowerShell session setup see [the current guide](SKILL.md).
The auth --api-key option stores the value locally (attempts chmod 600). Avoid literal
values in command arguments, shell startup files and setx. Only use auth --clear
when asked to remove the saved file. Do not paste keys into chat.

"""
        + old[end:]
    )


def render(old, guide, expected, description, anchor):
    start = old.index("\n# ") + 1
    end = old.index(anchor, start)
    if digest(old[start:end]) != expected or not guide.startswith("# "):
        raise ValueError("原文已变更，请复核译文")
    _, header, intro = old[:start].split("---", 2)
    data = yaml.safe_load(header)
    data["description"] = description
    revised = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=3000)
    new = (
        "---\n"
        + revised
        + "---"
        + intro
        + guide.strip()
        + "\n\n[对照原说明](guide.original.md)（凭据示例已安全化，授权与操作步骤以本页为准）。\n\n"
        + old[end:]
    )
    if len(new.splitlines()) >= 500 or len(description) > 1024:
        raise ValueError("中文入口超长")
    return new, old


def prepare(skill, old, prefix):
    name = skill.parent.name
    entry = GUIDES[name]
    if digest(old) != entry["archive"]:
        raise ValueError(f"对照原文发生变化 {name}")
    return render(
        old,
        (ROOT / (name + ".md")).read_text(encoding="utf-8"),
        entry["section"],
        prefix + " " + entry["description"],
        entry["end"],
    )


def localize(skill, prefix):
    name = skill.parent.name
    if name not in GUIDES:
        return
    old = skill.read_text(encoding="utf-8")
    if digest(old) != GUIDES[name]["source"]:
        raise ValueError(f"技能来源发生变化 {name}")
    new, archive = prepare(skill, safe_original(name, old), prefix)
    with skill.with_name("guide.original.md").open(
        "x", encoding="utf-8", newline="\n"
    ) as f:
        f.write(archive)
    if name == "blender-mcp-setup":
        for lang, suffix in [("zh", ".zh-CN"), ("en", "")]:
            target = skill.parent / f"references/getting-started{suffix}.md"
            updated = credential_examples(target.read_text(encoding="utf-8"), lang)
            target.write_text(updated, encoding="utf-8", newline="\n")
    skill.write_text(new, encoding="utf-8", newline="\n")


def verify_guide(skill, prefix, text):
    name = skill.parent.name
    if name not in GUIDES:
        return text
    original = skill.with_name("guide.original.md").read_text(encoding="utf-8")
    new, archive = prepare(skill, original, prefix)
    if text != new:
        raise ValueError(f"中文指南与来源不符 {name}")
    if name == "blender-mcp-setup":
        for suffix in (".zh-CN", ""):
            target = skill.parent / f"references/getting-started{suffix}.md"
            raw = target.read_text(encoding="utf-8")
            if (
                raw.count("PARTME_BLENDER_REMOTE_TOKEN:?") != 1
                or "PARTME_BLENDER_REMOTE_TOKEN=" in raw
            ):
                raise ValueError(f"凭据示例不符 {target}")
    return archive
