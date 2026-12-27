"""Codex 本地任务在提交时加载当前安装包的 Comfy 调用规范。"""
import json
from pathlib import Path
import re
import sys


def main():
    request = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    if not isinstance(request, dict) or request.get("hook_event_name") != "UserPromptSubmit":
        return
    prompt = request.get("prompt")
    if not isinstance(prompt, str) or prompt.lstrip().startswith(("/", "$")):
        return
    if not re.search(r"(?<!\w)comfy(?:ui|-mcp)?\b|comfyui", prompt, re.I):
        return
    skill = Path(__file__).resolve().parents[1] / "skills/comfy-harness/SKILL.md"
    content = skill.read_text(encoding="utf-8")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": f"已加载 comfy-design:comfy-harness，来源 {skill}。遵循用户授权范围。\n{content}",
    }}, ensure_ascii=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError):
        pass
