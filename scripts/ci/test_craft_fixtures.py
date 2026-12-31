"""Windows 原生场景的固定输入必须可离线校验，损坏时禁止继续。"""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import craft_windows


class FixtureTests(unittest.TestCase):
    @patch('craft_windows.urlopen', side_effect=AssertionError('unexpected download'))
    def test_checked_in_inputs_match_existing_locks(self, _network):
        root = Path(__file__).parent
        raw = json.loads((root / 'light_raw_fixture.lock.json').read_text(encoding='utf-8'))
        models = json.loads((root / 'pdf_ocr_models.lock.json').read_text(encoding='utf-8'))
        self.assertEqual({m['file'] for m in models}, {'text-detection.rten', 'text-recognition.rten'})
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / '中文 workspace'
            work.mkdir()
            for lock in [raw, *models]:
                target = work / lock.get('file', 'camera.nef')
                with self.subTest(file=target.name):
                    craft_windows.stage_fixture(target, lock)
                    self.assertEqual(hashlib.sha256(target.read_bytes()).hexdigest(), lock['sha256'])
            self.assertEqual((work / 'camera.nef').stat().st_size, raw['bytes'])

    def test_missing_input_is_fatal(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / 'missing.rten'
            with self.assertRaisesRegex(FileNotFoundError, 'missing.rten'):
                craft_windows.stage_fixture(target, {'sha256': '0' * 64})
            self.assertFalse(target.exists())

    def test_wrong_hash_or_size_cannot_replace_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / 'camera.nef'
            target.write_bytes(b'keep')
            raw = json.loads(Path(__file__).with_name('light_raw_fixture.lock.json').read_text(encoding='utf-8'))
            for override in [{'sha256': '0' * 64}, {'bytes': 1}]:
                with self.subTest(override=override), self.assertRaisesRegex(ValueError, 'camera.nef'):
                    craft_windows.stage_fixture(target, {**raw, **override})
                self.assertEqual(target.read_bytes(), b'keep')
