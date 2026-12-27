"""对照完整验收基线，校验正式渠道的范围、版本和每一个文件。"""

import os
import unittest
from pathlib import Path

from build_preview import HOSTS, ROOT, read
from check_preview import file_hashes

BASE = Path(os.environ.get("AIGC_TEST_PREVIEW", ROOT / "plugins/preview"))


class MarketRelease(unittest.TestCase):
    def test_release(self):
        catalog = read(ROOT / "catalog.json")
        release = read(ROOT / "market-release.json")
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
                self.assertEqual(item["version"], version + "+market.1")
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
