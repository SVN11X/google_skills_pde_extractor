"""Local regression tests; no connection to Google Skills or browser sessions."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import auditar_rise_deep as auditor
import deep_capture_path16 as deep


def _lesson(kind='html_bundle', states=17, screenshots=12, controls=23):
    return {
        'kind': kind, 'status': 'partial', 'lesson_mapping_verified': True,
        'evidence_file': 'pages/sample/rise_deep/lesson_blocks.json',
        'lesson_id': 'lesson123456abcdef',
        'blocks_detected': 12, 'blocks_visited': 12,
        'controls_activated': controls, 'states_captured': states,
        'screenshots_saved': screenshots, 'images_saved': 3,
        'verified_full_coverage': False,
    }


class RiseVisualGapRepairTests(unittest.TestCase):
    def test_manifest_audit_highlights_12_screenshot_cap_and_quiz_boundary(self):
        manifest = {
            'https://www.skills.google/lessons/a': _lesson(),
            'https://www.skills.google/lessons/b': _lesson(states=0, screenshots=0, controls=0),
            'https://www.skills.google/quizzes/a': {
                'kind': 'quiz', 'status': 'partial', 'quiz_started': False,
                'reason': 'quiz_requires_start_or_no_questions_visible',
            },
        }
        report = auditor.audit(manifest)
        self.assertEqual(report['summary']['rise_lessons'], 2)
        self.assertEqual(report['summary']['unpictured_states'], 5)
        self.assertEqual(report['summary']['suspected_old_screenshot_cap_lessons'], 1)
        self.assertEqual(report['summary']['zero_interaction_lessons_need_review'], 1)
        self.assertEqual(report['summary']['quiz_attempts_started_by_capture'], 0)
        self.assertIs(report['summary']['full_coverage_proven'], False)
        self.assertEqual(report['lessons'][0]['priority'], 'high_visual_gap')

    def test_audit_rejects_paths_outside_export(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'export_pde'
            out.mkdir()
            self.assertIsNone(auditor._safe_evidence(out, '../secret.json'))
            self.assertIsNone(auditor._safe_evidence(out, '/absolute/elsewhere.json'))

    def test_visual_repair_only_selected_for_missed_screenshots(self):
        entry = _lesson()
        self.assertTrue(deep.needs_visual_repair(entry))
        self.assertFalse(deep.needs_visual_repair(_lesson(states=12, screenshots=12)))
        self.assertFalse(deep.needs_visual_repair(_lesson(kind='quiz', states=17, screenshots=12)))
        entry['lesson_mapping_verified'] = False
        self.assertFalse(deep.needs_visual_repair(entry))

    def test_staged_evidence_swap_keeps_original_backup_and_fixes_screenshot_urls(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'export_pde'
            folder = out / 'pages' / 'example'
            original = folder / 'rise_deep'
            original.mkdir(parents=True)
            (original / 'lesson_content.md').write_text('old evidence', encoding='utf-8')
            (original / 'lesson_blocks.json').write_text('{"old": true}', encoding='utf-8')
            staging = folder / '_rise_repair_test'
            staged = staging / 'rise_deep'
            (staged / 'screenshots').mkdir(parents=True)
            (staged / 'lesson_content.md').write_text('better evidence', encoding='utf-8')
            screenshot = 'pages/example/_rise_repair_test/rise_deep/screenshots/new.png'
            (staged / 'screenshots' / 'new.png').write_bytes(b'png')
            (staged / 'lesson_blocks.json').write_text(json.dumps({
                'blocks': [{'block_id': 'block123', 'states': [{'screenshot': screenshot}]}]}),
                encoding='utf-8',
            )
            response = deep.replace_from_staging(out, folder, staging, {
                'content_file': 'pages/example/_rise_repair_test/rise_deep/lesson_content.md',
                'evidence_file': 'pages/example/_rise_repair_test/rise_deep/lesson_blocks.json',
            })
            self.assertEqual(response['content_file'], 'pages/example/rise_deep/lesson_content.md')
            self.assertEqual((original / 'lesson_content.md').read_text(encoding='utf-8'), 'better evidence')
            found = json.loads((original / 'lesson_blocks.json').read_text(encoding='utf-8'))
            self.assertEqual(found['blocks'][0]['states'][0]['screenshot'], 'pages/example/rise_deep/screenshots/new.png')
            backup = list((folder / 'rise_deep_prev').glob('*'))
            self.assertEqual(len(backup), 1)
            self.assertEqual((backup[0] / 'lesson_content.md').read_text(encoding='utf-8'), 'old evidence')

    def test_audit_writes_csv_with_utf8_and_json(self):
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            data = {'https://www.skills.google/lessons/a': _lesson()}
            (tmp_path / 'rise_deep_manifest.json').write_text(json.dumps(data), encoding='utf-8')
            report = auditor.write_audit(tmp_path)
            self.assertEqual(report['summary']['unpictured_states'], 5)
            self.assertTrue((tmp_path / 'rise_deep_gap_audit.json').exists())
            self.assertIn('high_visual_gap', (tmp_path / 'rise_deep_gap_priority.csv').read_text(encoding='utf-8-sig'))


if __name__ == '__main__':
    unittest.main()
