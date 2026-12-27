"""在已生成的市场包上验证多宿主契约。"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from templates import comfy_runtime as runtime

ROOT = Path(__file__).resolve().parents[1]
PKGS = ROOT / "plugins/preview"


class ChatHosts(unittest.TestCase):
    def test_cross_python(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict("os.environ", {"XDG_DATA_HOME":tmp,"LOCALAPPDATA":tmp}):
            lock = Path(tmp)/"lock"
            lock.write_bytes(b"first")
            with patch.object(runtime, "verified", side_effect=lambda p, _: str(p/"bin/python")):
                self.assertEqual(runtime.prepare(lock, lambda p: 0), 0)
                old = runtime.ready(lock)
                with patch.object(runtime.sysconfig, "get_platform", return_value="other"):
                    self.assertEqual(runtime.ready(lock), old)
                    lock.write_bytes(b"changed")
                    self.assertIsNone(runtime.ready(lock))
                    lock.write_bytes(b"first")
                    with patch.object(runtime, "verified", return_value=None):
                        self.assertIsNone(runtime.ready(lock))
                    base = runtime.location(lock)
                    base.mkdir()
                    (base/"active").write_text("../escape")
                    self.assertIsNone(runtime.ready(lock))

    def test_grok(self):
        hooks = list(PKGS.glob("*/hooks/hooks.json"))
        self.assertGreaterEqual(len(hooks), 9)
        for path in hooks:
            self.assertNotIn('"statusMessage"', path.read_text(), path)

    def test_codex_route(self):
        root = ROOT/"plugins/codex/comfy-design"
        def run(prompt):
            p = subprocess.run([sys.executable,"-I","-B","hooks/check_comfy_intent.py"],
                               cwd=root, input=json.dumps({"prompt": prompt, "hook_event_name":"UserPromptSubmit"}),
                               capture_output=True, text=True, check=True)
            return p.stdout
        value = json.loads(run("用本地 ComfyUI MCP 裁边放大商品图"))["hookSpecificOutput"]
        self.assertEqual(value["hookEventName"],"UserPromptSubmit")
        self.assertIn((root/"skills/comfy-harness/SKILL.md").read_text(),value["additionalContext"])
        self.assertEqual(run("请计算购物车价格"),"")
        self.assertEqual(run("/comfy-help"),"")
        request = json.dumps({"prompt":"本地 ComfyUI 商品图","hook_event_name":"UserPromptSubmit"},
                             ensure_ascii=False).encode("utf-8")
        code = ('import sys,runpy;sys.stdin.reconfigure(encoding="cp1252");'
                'sys.stdout.reconfigure(encoding="cp1252");'
                'runpy.run_path("hooks/check_comfy_intent.py",run_name="__main__")')
        output = subprocess.check_output([sys.executable, "-I", "-B", "-c", code], cwd=root, input=request)
        self.assertEqual(json.loads(output)["hookSpecificOutput"], value)

    def test_workbuddy_registration(self):
        tool = PKGS/"comfy-design/scripts/register_workbuddy.py"
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp)/"mcp.json"
            cfg.write_text('{"mcpServers":{"existing":{"command":"example"}}}')
            def register():
                return subprocess.run([sys.executable, str(tool), "--config", str(cfg)],capture_output=True)
            self.assertEqual(register().returncode, 0)
            current = cfg.read_bytes()
            data = json.loads(current)["mcpServers"]
            self.assertEqual(set(data), {"existing","comfy-mcp"})
            self.assertEqual(data["existing"], {"command":"example"})
            self.assertTrue(Path(data["comfy-mcp"]["args"][0]).is_file())
            self.assertEqual(register().returncode, 0)
            self.assertEqual(current,cfg.read_bytes())
            cfg.write_text('{"mcpServers":{"comfy-mcp":{"command":"other"}}}')
            before = cfg.read_bytes()
            self.assertNotEqual(register().returncode, 0)
            self.assertEqual(before,cfg.read_bytes())
