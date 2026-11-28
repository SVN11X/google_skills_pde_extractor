"""Offline tests for Rise SVG validation and safe image saving."""
from __future__ import annotations

import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from rise_svg_asset import is_safe_svg_document

SVG = b'<svg xmlns="http://www.w3.org/2000/svg"><rect width="10" height="10" /></svg>'
SRC = 'https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/content/assets/chart.svg'


class RiseSvgAssetTests(unittest.TestCase):
    def test_svg_valid_and_attacks_rejected(self):
        self.assertTrue(is_safe_svg_document(SVG))
        self.assertFalse(is_safe_svg_document(b'<html/>'))
        self.assertFalse(is_safe_svg_document(b'<!DOCTYPE svg><svg/>'))
        self.assertFalse(is_safe_svg_document(b'<svg><script>alert(1)</script></svg>'))
        self.assertFalse(is_safe_svg_document(b'<svg onload="alert(1)"></svg>'))
        self.assertFalse(is_safe_svg_document(b'<svg><image href="https://evil.example/image.png"/></svg>'))
        self.assertTrue(is_safe_svg_document(b'<svg xmlns="http://www.w3.org/2000/svg"><use href="#shape"/></svg>'))

    def test_core_saves_safe_svg_image(self):
        stub = types.ModuleType('recover_path_resources')
        for name in (
            'json_write', 'live_bundle_urls', 'page_resources', 'quiz_has_questions',
            'rise_frame_metadata', 'rise_lesson_id', 'routed_training_urls',
            'safe_lesson_url', 'sanitized_origin', 'timestamp', 'training_html_urls',
        ):
            setattr(stub, name, lambda *args, **kwargs: None)
        with patch.dict(sys.modules, {'recover_path_resources': stub}):
            module_path = Path(__file__).resolve().parents[1] / 'src' / 'deep_capture_path16.py'
            spec = importlib.util.spec_from_file_location('deep_capture_path16_svg_test', module_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        _save_training_images = module._save_training_images
        self.assertEqual(module.IMAGE_EXTENSIONS['image/svg+xml'], '.svg')

        class Resp:
            status = 200
            headers = {'content-type': 'image/svg+xml'}

            def body(self):
                return SVG

        class Request:
            def get(self, url, timeout):
                return Resp()

        class Context:
            request = Request()

        class Page:
            context = Context()

        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            assets = [{'source_url': SRC, 'alt': 'Test'}]
            result = _save_training_images(Page(), assets, tmp_path, 10)
            self.assertEqual(result, {'images_saved': 1, 'images_failed': 0, 'images_limit_reached': False})
            self.assertTrue((tmp_path / 'images' / assets[0]['local_image'].split('/')[-1]).is_file())


if __name__ == '__main__':
    unittest.main()
