from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import build_ai_corpus as ai
import extractor
import multi_path
import upgrade_transcripts as quality


def write_json(p: Path, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj), encoding='utf8')


class QualityMultiPathTests(unittest.TestCase):
    def test_parse_path_strict(self):
        self.assertEqual(multi_path.parse_path('https://www.skills.google/paths/16')[0], '16')
        self.assertEqual(multi_path.parse_path('321')[1], 'https://www.skills.google/paths/321')
        for url in ('https://evil.google/paths/16', 'https://www.skills.google/paths/16?x=1', 'http://www.skills.google/paths/16'):
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    multi_path.parse_path(url)

    def test_load_paths_dedup(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'paths.txt'
            p.write_text('# note\n16\nhttps://www.skills.google/paths/16\n222\n', encoding='utf-8')
            self.assertEqual(len(multi_path.load_paths(p)), 2)

    def test_upgrade_reports_missing_media_and_preserves_original(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'export_pde'
            vid = 'abcdefghijk'
            write_json(out / 'videos_manifest.json', [{'id': vid, 'url': 'https://www.youtube.com/watch?v=' + vid}])
            folder = out / 'videos' / vid
            folder.mkdir(parents=True)
            (folder / 'transcript.txt').write_text('existing', encoding='utf8')
            code = quality.upgrade(out, runner=lambda *a, **k: None)
            self.assertEqual(code, 0)
            rep = json.loads((out / 'hq_upgrade_report.json').read_text(encoding='utf8'))
            self.assertEqual(rep['missing_local_media'], 1)
            self.assertEqual((folder / 'transcript.txt').read_text(encoding='utf8'), 'existing')

    def test_upgrade_writes_quality_without_overwrite(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'export_pde'
            vid = 'abcdefghijk'
            write_json(out / 'videos_manifest.json', [{'id': vid, 'url': 'https://www.youtube.com/watch?v=' + vid}])
            folder = out / 'videos' / vid
            folder.mkdir(parents=True)
            (folder / 'source.mp4').write_bytes(b'0' * 2048)
            (folder / 'transcript.txt').write_text('Original', encoding='utf8')

            def fake_runner(cmd, **kwargs):
                self.assertEqual(cmd[cmd.index('--model') + 1], 'large-v3')
                self.assertEqual(cmd[cmd.index('--output-prefix') + 1], 'transcript_hq')
                write_json(folder / 'transcript_hq.json', {
                    'model': 'large-v3', 'language': 'en',
                    'segments': [{'text': 'New text', 'start': 3, 'duration': 2}],
                })
                (folder / 'transcript_hq.txt').write_text('HQ text', encoding='utf8')
                return subprocess.CompletedProcess(cmd, 0, stdout='', stderr='')

            self.assertEqual(quality.upgrade(out, runner=fake_runner), 0)
            self.assertEqual((folder / 'transcript.txt').read_text(encoding='utf8'), 'Original')
            self.assertEqual(
                quality.upgrade(out, runner=lambda *a, **k: (_ for _ in ()).throw(Exception('No retry'))),
                0,
            )

    def test_ai_corpus_prefers_hq(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'export_pde'
            write_json(out / 'coverage_report.json', {'path': 'https://www.skills.google/paths/16'})
            vid = 'abcdefghijk'
            url = 'https://www.youtube.com/watch?v=' + vid
            write_json(out / 'videos_manifest.json', [
                {'id': vid, 'url': url, 'sources': ['https://www.skills.google/paths/16/course_templates/72']},
            ])
            folder = out / 'videos' / vid
            write_json(folder / 'transcript.json', {'language': 'en', 'segments': [{'text': 'original', 'start': 0, 'duration': 2}]})
            write_json(folder / 'transcript_hq.json', {'language': 'en', 'model': 'large-v3', 'segments': [{'text': 'enhanced', 'start': 4, 'duration': 3}]})
            (folder / 'transcript_hq.txt').write_text('enhanced', encoding='utf8')
            page = out / 'pages' / 'page_a'
            write_json(page / 'metadata.json', {'title': 'Course title', 'url': 'https://www.skills.google/paths/16'})
            (page / 'content.md').write_text('# Great study guide\n\nLearn Dataflow.', encoding='utf8')
            stats = ai.build(out)
            items = [json.loads(x) for x in (out / 'ai_library' / 'study_corpus.jsonl').read_text(encoding='utf8').splitlines()]
            v = next(x for x in items if x['kind'] == 'video_transcript')
            self.assertIn('enhanced', v['text'])
            self.assertNotIn('original', v['text'])
            self.assertEqual(v['start_seconds'], 4)
            self.assertEqual(v['end_seconds'], 7)
            self.assertTrue(v['timestamp_url'].endswith('&t=4s'))
            self.assertEqual(v['provenance'], 'whisper_hq')
            self.assertEqual(v['model'], 'large-v3')
            self.assertGreaterEqual(len(items), 2)
            self.assertEqual(stats['pages_with_text'], 1)
            self.assertTrue((out / 'ai_library' / 'study_pack_path_16.zip').is_file())

    def test_combine_includes_legacy(self):
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            path_root = tmp_path / 'root'
            write_json(path_root / 'path_111' / 'ai_library' / 'study_corpus.jsonl', {})
            p = path_root / 'path_111' / 'ai_library' / 'study_corpus.jsonl'
            p.write_text(json.dumps({'id': 'one'}) + '\n', encoding='utf8')
            legacy = tmp_path / 'export_pde' / 'ai_library'
            legacy.mkdir(parents=True)
            (legacy / 'study_corpus.jsonl').write_text(json.dumps({'id': 'two'}) + '\n', encoding='utf8')
            self.assertEqual(ai.combine(path_root, legacy.parent)['chunks'], 2)

    def test_path_scope_changes_with_start(self):
        old = extractor.START
        try:
            extractor.START = 'https://www.skills.google/paths/432'
            self.assertTrue(extractor.is_learning_url(extractor.START))
            self.assertTrue(extractor.is_learning_url('https://www.skills.google/paths/432/course_templates/72'))
            self.assertFalse(extractor.is_learning_url('https://www.skills.google/paths/16/course_templates/72'))
        finally:
            extractor.START = old

    def test_partner_path_stays_on_partner_site(self):
        old = extractor.START
        try:
            extractor.START = 'https://partner.skills.google/paths/82'
            self.assertTrue(extractor.is_learning_url('https://partner.skills.google/paths/82/course_templates/9'))
            self.assertFalse(extractor.is_learning_url('https://www.skills.google/paths/82/course_templates/9'))
        finally:
            extractor.START = old

    def test_registered_partner_path_uses_cert_folder(self):
        self.assertEqual(multi_path.parse_path('https://partner.skills.google/paths/82'),
                         ('82', 'https://partner.skills.google/paths/82'))
        root = Path('certifications').resolve()
        self.assertEqual(multi_path.output_for(root, '82', 'https://partner.skills.google/paths/82'),
                         (Path('certifications') / 'pcd_path_82').resolve())
        self.assertEqual(multi_path.output_for(root, '16', 'https://www.skills.google/paths/16'),
                         (Path('certifications') / 'pde_path_16').resolve())
        self.assertEqual(multi_path.output_for(root, '7', 'https://www.skills.google/paths/7'), root / 'path_7')

    def test_combine_includes_named_cert_folders(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name, chunk_id in (('path_7', 'a'), ('pcd_path_82', 'b')):
                lib = root / name / 'ai_library'
                lib.mkdir(parents=True)
                (lib / 'study_corpus.jsonl').write_text(json.dumps({'id': chunk_id}) + '\n', encoding='utf-8')
            self.assertEqual(ai.combine(root)['paths'], 2)


if __name__ == '__main__':
    unittest.main()
