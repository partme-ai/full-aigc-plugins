"""Codex CLI 外部钩子注册不能覆盖已有的配置。"""
import json
from pathlib import Path
import tempfile
import unittest

from prepare_chat_host import register_codex, validate


class CodexHookRegistration(unittest.TestCase):
    def test_register_installed_command(self):
        with tempfile.TemporaryDirectory(prefix="aigc test ") as tmp:
            root = Path(tmp).resolve()
            path = root / "hooks.json"
            plugin = root / "plugins" / "comfy-design"
            hooks = plugin / "hooks"
            hooks.mkdir(parents=True)
            src = Path(__file__).resolve().parents[1] / "plugins/codex/comfy-design/hooks"
            for name in ("hooks.json", "check_comfy_intent.py"):
                (hooks / name).write_bytes((src / name).read_bytes())
            register_codex(plugin, path)
            before = path.read_bytes()
            config = json.loads(before)["hooks"]
            self.assertEqual(list(config), ["UserPromptSubmit"])
            item = config["UserPromptSubmit"][0]["hooks"][0]
            self.assertEqual(item["timeout"], 15)
            self.assertIn(str(hooks / "check_comfy_intent.py"), item["command"])
            register_codex(plugin, path)
            self.assertEqual(path.read_bytes(), before)
            path.write_text('{"hooks":{"SessionStart":[]}}', encoding="utf-8")
            with self.assertRaises(FileExistsError):
                register_codex(plugin, path)
            self.assertEqual(path.read_text(), '{"hooks":{"SessionStart":[]}}')
            with self.assertRaises(ValueError):
                register_codex(plugin, root / "config.toml")

    def test_no_source_install(self):
        root = Path(__file__).resolve().parents[1] / "plugins/codex/comfy-design"
        with self.assertRaises(ValueError):
            validate(root, "comfy-design", "codex")
