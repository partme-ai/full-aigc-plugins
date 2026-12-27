"""隔离场景必须加载插件自带 SDK，并保留现有会话。"""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from blank_blender import exit_handlers, new_runtime


class BlankScene(unittest.TestCase):
    def test_blender_versions(self):
        legacy, current = [], []
        self.assertIs(exit_handlers(SimpleNamespace(quit_pre=legacy)), legacy)
        self.assertIs(exit_handlers(SimpleNamespace(exit_pre=current)), current)

    def test_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "partme-blender"
            self.assertEqual(new_runtime(Path(tmp)), folder)
            (folder / "active.json").touch()
            with self.assertRaises(FileExistsError):
                new_runtime(Path(tmp))
            self.assertTrue((folder / "active.json").exists())
