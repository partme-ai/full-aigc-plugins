"""对照完整验收基线，校验正式渠道的范围、版本和每一个文件。"""

import os
import shutil
import tempfile
import unittest
from pathlib import Path

from build_preview import HOSTS, ROOT, read
from check_preview import file_hashes

BASE = Path(os.environ.get("AIGC_TEST_PREVIEW", ROOT / "plugins/preview"))


class MarketRelease(unittest.TestCase):
    def test_preview_inputs_match_catalog_sources(self):
        catalog = read(ROOT / "catalog.json")
        pins = read(ROOT / "scripts/preview-inputs.json")
        for item in catalog["plugins"] + catalog["candidatePlugins"]:
            with self.subTest(plugin=item["id"]):
                pin = pins[item["id"]]
                self.assertEqual(f'{pin["org"]}/{pin["repository"]}', item["repository"])

    def test_release(self):
        catalog = read(ROOT / "catalog.json")
        release = read(ROOT / "market-release.json")
        self.assertEqual(release["release"], "1.0.8")
        self.assertEqual(release["verifiedCommit"], "2c3c02221c11922485f18856797592195d3480c8")
        entries = release["plugins"]
        stable = {p["id"]: p["version"] for p in catalog["plugins"]}
        candidates = {p["id"]: p["version"] for p in catalog["candidatePlugins"]
                      if p["status"] == "release_candidate_installable"}
        self.assertEqual(set(candidates), {"content-factory", "dreamina-novel"})
        self.assertEqual(set(entries), stable.keys() | candidates.keys())
        for path in ("plugins/market", "plugins/codex", "antigravity/bulk"):
            self.assertEqual(set(entries), {p.name for p in (ROOT / path).iterdir()})
        self.assertEqual(sum(p["skills"] for p in entries.values()), 183)
        for name, version in {**stable, **candidates}.items():
            with self.subTest(name=name):
                item = entries[name]
                self.assertEqual(item["channel"], "stable" if name in stable else "candidate")
                self.assertEqual(item["version"], version + "+market.2")
                src, dst = BASE / name, ROOT / "plugins/market" / name
                original = read(src / "plugin.json")["version"]
                expected, actual = file_hashes(src), file_hashes(dst)
                for path in map(Path, ("plugin.json", "package.json", *HOSTS)):
                    self.assertEqual((src / path).read_bytes().replace(
                        f'"{original}"'.encode(), f'"{item["version"]}"'.encode()),
                        (dst / path).read_bytes())
                    expected.pop(path)
                    actual.pop(path)
                self.assertEqual(expected, actual)

    def test_host_preparation_validates_official_package(self):
        from prepare_chat_host import validate

        with tempfile.TemporaryDirectory() as tmp:
            for name in ("comfy-design", "blender-design"):
                target = Path(tmp).resolve() / name
                shutil.copytree(ROOT / "plugins/market" / name, target)
                self.assertEqual(validate(target, name), target)
                (target / "plugin.json").write_text("{}")
                with self.assertRaises(ValueError):
                    validate(target, name)
