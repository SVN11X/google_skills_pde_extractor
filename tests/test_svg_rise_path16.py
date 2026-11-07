import json
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rise_svg_asset import is_safe_svg_document
from reparar_svg_rise_path16 import allowed_svg_url, inventory, repair, page_directory
from preparar_20_rise_sin_interacciones import collect

SVG = b'<svg xmlns="http://www.w3.org/2000/svg"><rect width="10" height="10" /></svg>'
BASE = 'https://www.skills.google/paths/16/course_templates/52/html_bundles/592749'
SRC = 'https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/content/assets/chart.svg'


def make_export(tmp_path, controls=7, failed=1):
    out = tmp_path / 'export_pde'
    slug = page_directory(BASE)
    folder = out / 'pages' / slug / 'rise_deep'
    folder.mkdir(parents=True)
    rel = (folder / 'lesson_blocks.json').relative_to(out).as_posix()
    lesson = {'source_url': BASE, 'rise_lesson_id': '0123456789abcdefghijkl',
              'lesson_title': 'Leccion de prueba',
              'images_failed': failed, 'blocks': [{'block_id': 'abc0123456',
                  'visible_initial_text_characters': 10,
                  'images': [SRC], 'states': []}]}
    (folder / 'lesson_blocks.json').write_text(json.dumps(lesson))
    (folder / 'lesson_content.md').write_text('# Prueba de texto', encoding='utf-8')
    manifest = {BASE: {'kind': 'html_bundle', 'lesson_mapping_verified': True,
                       'lesson_id': lesson['rise_lesson_id'], 'evidence_file': rel,
                       'controls_activated': controls}}
    (out / 'rise_deep_manifest.json').write_text(json.dumps(manifest))
    return out, folder


def test_svg_valid_and_attacks_rejected():
    assert is_safe_svg_document(SVG)
    assert not is_safe_svg_document(b'<html/>')
    assert not is_safe_svg_document(b'<!DOCTYPE svg><svg/>')
    assert not is_safe_svg_document(b'<svg><script>alert(1)</script></svg>')
    assert not is_safe_svg_document(b'<svg onload="alert(1)"></svg>')
    assert not is_safe_svg_document(b'<svg><image href="https://evil.example/image.png"/></svg>')
    assert is_safe_svg_document(b'<svg xmlns="http://www.w3.org/2000/svg"><use href="#shape"/></svg>')


def test_url_allowlist_excludes_queries_and_off_domain():
    assert allowed_svg_url(SRC)
    assert not allowed_svg_url(SRC + '?X-Goog-Signature=secret')
    assert not allowed_svg_url(SRC.replace('storage.googleapis.com', 'example.com'))
    assert not allowed_svg_url('http://storage.googleapis.com/cloud-training/cls-html5-courses/a.svg')
    assert not allowed_svg_url('https://storage.googleapis.com/other/a.svg')


def test_inventory_only_verified_failed_svg(tmp_path):
    out, _ = make_export(tmp_path)
    got = inventory(out)
    assert len(got) == 1 and got[0]['source_url'] == SRC
    manifest_file = out / 'rise_deep_manifest.json'
    d = json.loads(manifest_file.read_text())
    d[BASE]['lesson_mapping_verified'] = False
    manifest_file.write_text(json.dumps(d))
    assert inventory(out) == []


def test_repair_only_adds_files_preserving_original_evidence(tmp_path):
    out, folder = make_export(tmp_path)
    original = (folder / 'lesson_blocks.json').read_bytes()
    manifest_old = (out / 'rise_deep_manifest.json').read_bytes()
    with patch('reparar_svg_rise_path16.fetch_svg', return_value=SVG) as fetch:
        first = repair(out)
        second = repair(out)
    assert fetch.call_count == 2
    assert first['downloaded'] == 1 and second['already_present'] == 1
    assert first['failed'] == 0
    assert len(list((folder/'images').glob('*.svg'))) == 1
    assert original == (folder / 'lesson_blocks.json').read_bytes()
    assert manifest_old == (out / 'rise_deep_manifest.json').read_bytes()


def test_audit_only_does_not_fetch(tmp_path):
    out, folder = make_export(tmp_path)
    with patch('reparar_svg_rise_path16.fetch_svg', side_effect=AssertionError('network')):
        result = repair(out, audit_only=True)
    assert result['svg_candidates'] == 1 and result['downloaded'] == 0
    assert not (folder/'images').exists()


def test_collector_only_zero_controls(tmp_path):
    out, folder = make_export(tmp_path, controls=0)
    zip_path = tmp_path / '20.zip'
    imported = collect(out, zip_path)
    assert len(imported) == 1 and imported[0]['blocks'] == 1
    import zipfile
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        assert any(s.endswith('/lesson_blocks.json') for s in names)
        assert any(s.endswith('/lesson_content.md') for s in names)
        assert 'indice_20_lecciones.csv' in names


def test_collector_ignores_interactive(tmp_path):
    out, folder = make_export(tmp_path, controls=1)
    got = collect(out, tmp_path/'20.zip')
    assert got == []


def test_core_saves_safe_svg_image(tmp_path):
    # Verify the fix applies to the actual deep capture image downloader too.
    import importlib.util, types
    stub = types.ModuleType('recover_path_resources')
    for name in ('json_write', 'live_bundle_urls', 'page_resources', 'quiz_has_questions',
                 'rise_frame_metadata', 'rise_lesson_id', 'routed_training_urls',
                 'safe_lesson_url', 'sanitized_origin', 'timestamp', 'training_html_urls'):
        setattr(stub, name, lambda *args, **kwargs: None)
    with patch.dict(sys.modules, {'recover_path_resources': stub}):
        module_path = Path(__file__).resolve().parents[1] / 'deep_capture_path16.py'
        spec = importlib.util.spec_from_file_location('deep_capture_path16_svg_test', module_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    _save_training_images, IMAGE_EXTENSIONS = module._save_training_images, module.IMAGE_EXTENSIONS
    assert IMAGE_EXTENSIONS['image/svg+xml'] == '.svg'
    class Resp:
        status = 200
        headers = {'content-type': 'image/svg+xml'}
        def body(self): return SVG
    class Request:
        def get(self, url, timeout): return Resp()
    class Context:
        request = Request()
    class Page:
        context = Context()
    assets=[{'source_url': SRC, 'alt':'Test'}]
    r=_save_training_images(Page(), assets, tmp_path, 10)
    assert r == {'images_saved':1, 'images_failed':0,'images_limit_reached':False}
    assert (tmp_path/'images').joinpath(assets[0]['local_image'].split('/')[-1]).is_file()
