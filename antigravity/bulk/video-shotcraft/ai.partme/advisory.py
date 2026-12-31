"""将原有只读提示转成 Agent Plugins 的 additional_context 响应。"""

import json
import re
import subprocess
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 3:
        return
    event, name = sys.argv[1:]
    patterns = {
        "SessionStart": r"env_check\.py",
        "UserPromptSubmit": r"check_[a-z_]+_intent\.py",
    }
    if event not in patterns or not re.fullmatch(patterns[event], name):
        return
    root = Path(__file__).resolve().parents[1]
    hook = (root / "hooks" / name).resolve()
    if hook.parent != root / "hooks" or not hook.is_file():
        return
    request = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    if not isinstance(request, dict) or request.get("hook_event_name") != event:
        return
    prompt = request.get("prompt", "")
    if not isinstance(prompt, str):
        return
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", str(hook)],
        cwd=root,
        input=json.dumps({"prompt": prompt}),
        text=True,
        encoding="utf-8",
        capture_output=True,
        timeout=10,
        check=False,
    )
    if result.returncode == 0 and result.stdout.strip():
        print(json.dumps({"additional_context": result.stdout.strip()}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError):
        # 提示失败时无意见，避免把输入或诊断信息返回给模型。
        pass
