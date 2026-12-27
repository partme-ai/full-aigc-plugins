"""核对单技能安装时读者能看到的案例、边界和引用。"""
import os
import shutil
import tempfile
import re
import unittest
from pathlib import Path

BASE = Path(os.environ.get("AIGC_TEST_PREVIEW", Path(__file__).resolve().parents[1] / "plugins/preview"))


class BusinessExamplesTest(unittest.TestCase):
    def test_installed_examples(self):
        skills = sorted(BASE.glob("*/skills/*/SKILL.md"))
        self.assertEqual(len(skills), 242)
        missing = [p.parent.name for p in skills if not (p.parent / "references/examples.md").is_file()]
        self.assertFalse(missing, f"缺少可单独查看的业务示例，涉及 {len(missing)} 项")
        situations = set()
        for skill in skills:
            body = skill.read_text(encoding="utf-8")
            self.assertIn("](references/examples.md)", body[:2300])
            self.assertLess(len(body.splitlines()), 500)
            examples = (skill.parent / "references/examples.md").read_text(encoding="utf-8")
            for category in ("可以直接判断", "需要补充的材料", "超出此项范围"):
                section = examples.split("## " + category + "\n", 1)[1].split("\n## ", 1)[0]
                self.assertEqual(len(re.findall(r"^\d+\. ", section, re.M)), 3)
            self.assertNotIn("](../", examples)
            response = examples.split("**示例答复**", 1)[1].split("\n", 1)[0]
            self.assertGreater(len(response), 14)
            self.assertNotIn(response, situations)
            situations.add(response)

    def test_timeout(self):
        text = (BASE / "minimax-design/skills/minimax-music-gen/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("状态不明时不要重复提交", text)
        self.assertIn("## Gotchas · 常见问题", text)

    def test_extracts(self):
        for key, terms in {
            "maya-export-preview": ["30000", "1001"],
            "easyeda-bom-assembly": ["不装", "采购"],
            "blender-character-rigging": ["骨骼", "权重"],
            "copywriting": ["副标题", "按钮"],
            "jianying-draft-subtitles": ["字幕", "断句"],
        }.items():
            files = list(BASE.glob(f"*/skills/{key}/references/examples.md"))
            self.assertEqual(len(files), 1)
            for text in terms:
                self.assertIn(text, files[0].read_text(encoding="utf-8"))

    def test_tampering(self):
        from business_examples import ARCHIVE, DOC, original_entry
        from field_cases import load_cases

        cases = load_cases()
        with tempfile.TemporaryDirectory() as folder:
            for skill in ("content-factory/skills/copywriting", "maya-design/skills/maya-export-preview"):
                dest = Path(folder) / skill
                shutil.copytree(BASE / skill, dest)
                original_entry(dest / "SKILL.md", cases)
                for file in (dest / ARCHIVE, dest / DOC, dest / "SKILL.md"):
                    if file.exists():
                        raw = file.read_bytes()
                        file.write_bytes(raw + b"X")
                        with self.assertRaises(ValueError):
                            original_entry(dest / "SKILL.md", cases)
                        file.write_bytes(raw)

    def test_chinese_triggers(self):
        import yaml

        english = []
        for p in BASE.glob("*/skills/*/SKILL.md"):
            value = yaml.safe_load(p.read_text(encoding="utf-8").split("---", 2)[1])["description"]
            if re.search(r"(?:[a-zA-Z]{2,} ){5,}", value):
                english.append(p.parent.name)
        self.assertEqual(english, [])
        for key, words in {
            "dreamina-opencli-image2video": ("手动", "历史"),
            "volcengine-tts-narration": ("分句", "采样率"),
            "volcengine-image-generation": ("参考图", "组图"),
            "maya-use": ("分流", "不启动"),
        }.items():
            entry, = BASE.glob(f"*/skills/{key}/SKILL.md")
            raw = entry.read_text(encoding="utf-8")
            for word in words:
                self.assertIn(word, raw[:1700])
            self.assertIn("](operation.original.md)", raw)
            self.assertTrue(entry.with_name("operation.original.md").is_file())

    def test_context(self):
        for name in ("social", "copy-editing", "copywriting", "content-strategy", "product-marketing"):
            entry = BASE / "content-factory/skills" / name / "SKILL.md"
            opening = entry.read_text(encoding="utf-8")[:1350]
            self.assertIn(".agents/product-marketing.md", opening)
            self.assertIn("项目不可读", opening)
            self.assertIn("未找到", opening)
