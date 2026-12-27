"""分发目录中的离线图与已验证原稿必须一致。"""
import hashlib
import json
import os
import re
import unittest
from pathlib import Path

BASE = Path(os.environ.get("AIGC_TEST_PREVIEW", Path(__file__).resolve().parents[1] / "plugins/preview"))


class InstalledAssetsTest(unittest.TestCase):
    def test_images(self):
        root = BASE / "easyeda"
        sha = {i["path"]: i["sha256"] for i in json.loads(
            (root / "skill-snapshot.json").read_text(encoding="utf-8"))["files"]}
        folder = root / "skills/easyeda-api/references/format"
        verified = set()
        for doc in folder.rglob("*.md"):
            for link in re.findall(r"!\[.*?\]\((.*?)\)", doc.read_text(encoding="utf-8")):
                path = (doc.parent / link).resolve()
                self.assertTrue(path.is_relative_to(folder.resolve()))
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                self.assertIn(digest, sha.values())
                verified.add(digest)
        self.assertEqual(len(verified), 5)

    def test_snapshot_rules(self):
        root = BASE / "easyeda"
        self.assertFalse(list((root / "skills").rglob(".gitignore")))
        records = json.loads((root / "skill-snapshot.json").read_text(encoding="utf-8"))["files"]
        rules = [x for x in records if x["path"].endswith("/.gitignore")]
        self.assertEqual(len(rules), 3)
        for x in rules:
            archived = (root / x["path"]).with_name("gitignore.upstream.txt")
            self.assertEqual(hashlib.sha256(archived.read_bytes()).hexdigest(), x["sha256"])

    def test_first_response(self):
        for name, expected in {
            "copywriting": "副标题", "content-strategy": "客户影响",
            "social": "8 至 12", "copy-editing": "按钮落点",
            "product-marketing": "未改章节",
        }.items():
            body = (BASE / "content-factory/skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(expected, body[:1700])
        song = (BASE / "minimax-design/skills/minimax-music-gen/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("快速开始", song[:1600])
        self.assertGreaterEqual(len(re.findall(r"^\d+\. \*\*.+？\*\*", song, re.M)), 6)
