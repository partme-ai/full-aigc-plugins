"""用内存生成的 MP4 元数据验证市场分发包，无需 Maya 或 FFmpeg。"""
import importlib.util
import json
import os
import subprocess
import shutil
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def box(key, data):
    return struct.pack(">I4s", len(data) + 8, key) + data


def movie(scale=12800, runs=((50, 512),), version=0, audio=False, extra=0):
    def header(key, units):
        return box(key, bytes([version]) + bytes(11 + 8 * version)
                   + struct.pack(">IQ" if version else ">II", units, units * 2) + bytes(4))

    def track(kind):
        dims = box(b"tkhd", bytes(76) + struct.pack(">II", 320 << 16, 180 << 16))
        handler = box(b"hdlr", bytes(8) + kind + bytes(12))
        desc = box(b"stsd", struct.pack(">II", 0, 1) + box(b"avc1" if kind == b"vide" else b"mp4a", b""))
        samples = box(b"stts", struct.pack(">II", 0, len(runs) + extra)
                      + b"".join(struct.pack(">II", *r) for r in runs))
        return box(b"trak", dims + box(b"mdia", header(b"mdhd", scale) + handler
                   + box(b"minf", box(b"stbl", desc + samples))))

    return box(b"moov", header(b"mvhd", 1000) + (track(b"soun") if audio else b"") + track(b"vide"))


class MayaMediaTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.video = Path(tmp.name) / "clip.mp4"
        root = Path(os.environ.get("AIGC_INSTALLED_MAYA", ROOT / "plugins/preview/maya-design"))
        if "AIGC_INSTALLED_MAYA" not in os.environ and not root.exists():
            from build_preview import protect_maya_media
            root = Path(tmp.name)
            shutil.copytree(ROOT / "plugins/maya-design/scripts", root / "scripts")
            protect_maya_media(root)
        self.runner = root / "scripts/maya_runner.py"
        for name in ("media_probe", "maya_bridge"):
            spec = importlib.util.spec_from_file_location(name, root / "scripts" / (name + ".py"))
            mod = importlib.util.module_from_spec(spec)
            with patch.dict(sys.modules, {name: mod}):
                spec.loader.exec_module(mod)
            setattr(self, name, mod)

    def test_existing_video(self):
        self.video.write_bytes(movie())
        with patch.dict(sys.modules, {"media_probe": self.media_probe}):
            req = dict(mode="existing_video", video_path=str(self.video), authorize_upload=False)
            receipt = self.maya_bridge.export_playblast(None, req)
            self.assertEqual([receipt[k] for k in ("frame_rate", "duration_seconds", "width", "height")],
                             [25, 2, 320, 180])
            req["frame_rate"] = 30
            self.assertEqual(self.maya_bridge.export_playblast(None, req)["frame_rate"], 30)

    def test_video_track_and_clock(self):
        for v in (0, 1):
            self.video.write_bytes(movie(30000, [(60, 1001)], v, audio=True))
            info = self.media_probe.probe(self.video)
            self.assertEqual(info["codec"], "avc1")
            self.assertAlmostEqual(info["fps"], 30000 / 1001)
            self.assertEqual(info["duration_seconds"], 2)

    def test_multi_run(self):
        self.video.write_bytes(movie(1000, [(20, 25), (30, 50)]))
        self.assertEqual(self.media_probe.probe(self.video)["fps"], 25)

    def test_incomplete_video_rejected_even_with_matching_digest(self):
        for key in (b"hdlr", b"stts"):
            with self.subTest(missing=key):
                self.video.write_bytes(movie().replace(key, b"free"))
                receipt = dict(media_path=str(self.video), media_sha256=self.media_probe.sha256(self.video))
                with self.assertRaises(self.media_probe.MediaProbeError):
                    self.media_probe.probe(self.video)
                with self.assertRaises(self.media_probe.MediaProbeError):
                    self.media_probe.validate_receipt(receipt)

    def test_invalid_table(self):
        for data in [movie(extra=1), movie(runs=[]), movie(runs=[(1, 0)]), movie()[:-1]]:
            with self.subTest(size=len(data)), self.assertRaises(self.media_probe.MediaProbeError):
                self.video.write_bytes(data)
                self.media_probe.probe(self.video)

    def test_public_export_without_maya(self):
        request = self.video.with_suffix(".json")
        request.write_text(json.dumps(dict(mode="existing_video", video_path=str(self.video),
                                          authorize_upload=False)), encoding="utf-8")
        for valid in (True, False):
            self.video.write_bytes(movie() if valid else movie(extra=1))
            call = subprocess.run([sys.executable, "-B", str(self.runner), "export", "--request", str(request)],
                                  capture_output=True, encoding="utf-8", timeout=15)
            if valid:
                self.assertEqual(call.returncode, 0, call.stderr)
                receipt = json.loads(call.stdout)
                self.assertEqual(receipt["frame_rate"], 25)
                self.assertNotIn("jimeng_link", receipt)
            else:
                self.assertNotEqual(call.returncode, 0)
                self.assertEqual(json.loads(call.stderr)["code"], "MEDIA_INVALID")


class UpstreamMayaTest(unittest.TestCase):
    def test_probe_and_playblast(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            original = ROOT / "plugins/maya-design"
            package = Path(os.environ.get("AIGC_INSTALLED_MAYA", ROOT / "plugins/preview/maya-design"))
            if "AIGC_INSTALLED_MAYA" not in os.environ and not package.exists():
                from build_preview import protect_maya_media
                shutil.copytree(original / "scripts", root / "scripts")
                protect_maya_media(root)
                shutil.copytree(original / "schemas", root / "schemas")
            else:
                for directory in ("scripts", "schemas"):
                    shutil.copytree(package / directory, root / directory)
            tests = root / "tests"
            (tests / "fakes").mkdir(parents=True)
            for file in ("test_media_probe.py", "test_playblast.py", "fakes/fake_maya_cmds.py"):
                shutil.copyfile(original / "tests" / file, tests / file)
            # 只校正临时测试副本。上游快照和被测脚本均保持原样。
            fixture = ROOT / "scripts/templates/maya-media-tests.patch"
            subprocess.run(["git", "apply", "--no-index", "--unidiff-zero", fixture],
                           cwd=root, check=True)
            result = subprocess.run(
                [sys.executable, "-B", "-m", "unittest", "discover", "-v", "-s", "tests"],
                cwd=root, capture_output=True, text=True, timeout=90,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Ran 29 tests", result.stderr)
            self.assertNotIn("skipped=", result.stderr)
