"""用隔离的配置、进程和标准输入测试已构建的 MiniMax 能力预检。"""

import contextlib
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

TARGET = (
    Path(__file__).resolve().parents[1]
    / "plugins/preview/minimax-design/scripts/minimax_video.py"
)


class PreflightTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.target = TARGET
        if not TARGET.is_file():
            from build_preview import protect_minimax_preflight

            self.target = self.root / "scripts/minimax_video.py"
            self.target.parent.mkdir()
            shutil.copyfile(
                TARGET.parents[3] / "minimax-design/scripts/minimax_video.py",
                self.target,
            )
            protect_minimax_preflight(self.root)
        self.env = {
            "HOME": tmp.name,
            "USERPROFILE": tmp.name,
            "PATH": tmp.name,
            "SystemRoot": os.getenv("SystemRoot", ""),
            "PYTHONIOENCODING": "utf-8",
        }
        spec = importlib.util.spec_from_file_location("minimax_video", self.target)
        self.mm = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.mm)

    def test_interactive_check_finishes_without_eof(self):
        with subprocess.Popen(
            [sys.executable, "-B", self.target, "check"],
            cwd=self.root,
            env=self.env,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        ) as proc:
            try:
                code = proc.wait(timeout=5)
            finally:
                if proc.poll() is None:
                    proc.kill()
            out, _ = proc.communicate()
        self.assertEqual(code, 0)
        self.assertIn("未设置", out.decode())
        self.assertNotIn("sk-...", out.decode())
        self.assertFalse((self.root / ".minimax-design/credentials.json").exists())

    def check_output(self, rc):
        output = io.StringIO()
        marker = "private-console-line"
        response = subprocess.CompletedProcess([], rc, stdout=marker)
        with patch.dict(
            os.environ, dict(self.env, MINIMAX_API_KEY="abc"), clear=True
        ), patch.object(sys, "stdin", io.StringIO("")), patch.object(
            self.mm.shutil, "which", return_value="mmx"
        ), patch.object(
            self.mm.subprocess, "run", return_value=response
        ) as run, contextlib.redirect_stdout(
            output
        ):
            self.assertEqual(self.mm.check(), 0)
        run.assert_called_once()
        self.assertEqual(run.call_args.args[0], ["mmx", "auth", "status"])
        text = output.getvalue()
        self.assertNotIn(marker, text)
        self.assertNotIn("abc", text)
        return text

    def test_login_status_does_not_expose_external_output(self):
        self.assertIn("状态命令成功", self.check_output(0))
        self.assertIn("未确认", self.check_output(1))

    def test_setup_does_not_suggest_literal_secrets(self):
        for platform in ("windows", "linux", "macos"):
            hints = "\n".join(self.mm.platform_setup_hint(platform))
            self.assertNotIn("sk-...", hints)
            self.assertIn("MINIMAX_API_KEY", hints)
            self.assertIn("不", hints)
