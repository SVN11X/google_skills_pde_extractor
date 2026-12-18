"""Offline unit tests for hierarchical path -> module -> submodule AI corpus."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from build_ai_corpus import build, classify_chunk, write_study_readme


def _write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')


class AiHierarchyTests(unittest.TestCase):
    def _fixture(self, out: Path) -> None:
        _write_json(out / 'coverage_report.json', {'path': 'https://www.skills.google/paths/16'})
        _write_json(out / 'initial_catalog.json', {
            'source_url': 'https://www.skills.google/paths/16',
            'title': 'Professional Data Engineer Certification',
            'activities': [
                {
                    'id': 1,
                    'title': 'A Tour of Google Cloud Hands-on Labs',
                    'url': 'https://www.skills.google/focuses/2794?parent=catalog&path=16',
                },
                {
                    'id': 2,
                    'title': 'Build Streaming Data Pipelines on Google Cloud',
                    'url': 'https://www.skills.google/paths/16/course_templates/52',
                },
            ],
        })

        # Path overview page
        p0 = out / 'pages' / 'paths__16'
        _write_json(p0 / 'metadata.json', {
            'title': 'Professional Data Engineer Certification',
            'url': 'https://www.skills.google/paths/16',
        })
        (p0 / 'content.md').write_text('Path overview text for PDE.', encoding='utf-8')

        # Focus activity
        pf = out / 'pages' / 'focuses__2794'
        _write_json(pf / 'metadata.json', {
            'title': 'A Tour of Google Cloud Hands-on Labs',
            'url': 'https://www.skills.google/focuses/2794?parent=catalog&path=16',
        })
        (pf / 'content.md').write_text('Hands-on lab tour instructions.', encoding='utf-8')

        # Course 52 overview with ordered submodules
        c52_url = 'https://www.skills.google/paths/16/course_templates/52'
        pc = out / 'pages' / 'paths__16__course_templates__52'
        _write_json(pc / 'metadata.json', {
            'title': 'Build Streaming Data Pipelines on Google Cloud',
            'url': c52_url,
            'activities': [
                {'title': 'Streaming Intro', 'url': f'{c52_url}/html_bundles/592746'},
                {'title': 'PubSub Video Lesson', 'url': f'{c52_url}/video/592747'},
                {'title': 'Module Quiz', 'url': f'{c52_url}/quizzes/592748'},
            ],
        })
        (pc / 'content.md').write_text('Course 52 overview.', encoding='utf-8')

        # Submodule 1: HTML bundle + recovered document + rise_deep
        lesson_url = f'{c52_url}/html_bundles/592746'
        pl = out / 'pages' / 'paths__16__course_templates__52__html_bundles__592746'
        _write_json(pl / 'metadata.json', {'title': 'Streaming Intro', 'url': lesson_url})
        (pl / 'content.md').write_text('Outer lesson shell.', encoding='utf-8')
        (pl / 'recovered_bundle.md').write_text('Recovered Rise iframe intro text.', encoding='utf-8')
        (pl / 'rise_deep').mkdir(parents=True, exist_ok=True)
        (pl / 'rise_deep' / 'lesson_content.md').write_text('Expanded accordion details on Pub/Sub.', encoding='utf-8')
        _write_json(out / 'resources_manifest.json', {
            lesson_url: {
                'kind': 'html_bundle',
                'status': 'complete',
                'content_file': 'pages/paths__16__course_templates__52__html_bundles__592746/recovered_bundle.md',
            },
        })
        _write_json(out / 'rise_deep_manifest.json', {
            lesson_url: {
                'kind': 'html_bundle',
                'status': 'partial',
                'content_file': 'pages/paths__16__course_templates__52__html_bundles__592746/rise_deep/lesson_content.md',
            },
        })

        # Submodule 2: Video page + video transcript
        vid_url = f'{c52_url}/video/592747'
        pv = out / 'pages' / 'paths__16__course_templates__52__video__592747'
        _write_json(pv / 'metadata.json', {'title': 'PubSub Video Lesson', 'url': vid_url})
        (pv / 'content.md').write_text('Video lesson landing text.', encoding='utf-8')
        vid = 'abcdefghijk'
        _write_json(out / 'videos_manifest.json', [
            {'id': vid, 'url': f'https://www.youtube.com/watch?v={vid}', 'sources': [vid_url]},
        ])
        vf = out / 'videos' / vid
        _write_json(vf / 'transcript_hq.json', {
            'model': 'large-v3',
            'language': 'en',
            'segments': [{'text': 'Pub/Sub decouples producers and consumers.', 'start': 12.0, 'duration': 4.0}],
        })
        (vf / 'transcript_hq.txt').write_text('[12.0s] Pub/Sub decouples producers and consumers.', encoding='utf-8')

        # External doc
        pe = out / 'pages' / 'bigquery__docs__overview'
        _write_json(pe / 'metadata.json', {
            'title': 'BigQuery Overview',
            'url': 'https://cloud.google.com/bigquery/docs/overview',
        })
        (pe / 'content.md').write_text('BigQuery serverless data warehouse.', encoding='utf-8')

    def test_hierarchical_layout_index_and_merged_submodules(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / 'export_pde'
            self._fixture(out)
            stats = build(out)

            by_path = out / 'ai_library' / 'by_path' / 'path_16'
            self.assertTrue((by_path / 'INDEX.md').is_file())
            self.assertTrue((by_path / 'hierarchy.json').is_file())
            self.assertEqual(stats['hierarchy_index'], 'by_path/path_16/INDEX.md')
            self.assertEqual(stats['hierarchy_json'], 'by_path/path_16/hierarchy.json')

            hierarchy = json.loads((by_path / 'hierarchy.json').read_text(encoding='utf-8'))
            mod_ids = [m['id'] for m in hierarchy['modules']]
            self.assertEqual(
                mod_ids,
                ['path_overview', 'focuses_2794', 'course_templates_52', 'external_references'],
            )

            # Lesson HTML + recovered bundle + rise_deep live together in submodule 01
            mod2 = next(m for m in hierarchy['modules'] if m['id'] == 'course_templates_52')
            self.assertIn('full_module_file', mod2)
            full_mod_path = out / 'ai_library' / mod2['full_module_file']
            self.assertTrue(full_mod_path.is_file())
            full_mod_text = full_mod_path.read_text(encoding='utf-8')
            self.assertIn('Recovered Rise iframe intro text.', full_mod_text)
            self.assertIn('Pub/Sub decouples producers and consumers.', full_mod_text)
            self.assertIn('&t=12s', full_mod_text)

            index_md_text = (by_path / 'INDEX.md').read_text(encoding='utf-8')
            self.assertIn('00_FULL_MODULE.md', index_md_text)

            guide_text = (out / 'ai_library' / 'INSTRUCCIONES_IA.md').read_text(encoding='utf-8')
            self.assertIn('archivo por archivo', guide_text)
            self.assertIn('presentaciones', guide_text)
            self.assertIn('00_FULL_MODULE.md', guide_text)

            readme_path = out / 'ai_library' / 'README.md'
            self.assertTrue(readme_path.is_file())
            readme_text = readme_path.read_text(encoding='utf-8')
            self.assertIn('## Ruta de módulos', readme_text)
            study_titles = [
                m['title'] for m in hierarchy['modules']
                if m['id'] not in ('path_overview', 'unmapped_path_items', 'external_references')
            ]
            positions = [readme_text.index(title) for title in study_titles]
            self.assertEqual(positions, sorted(positions))

            sub1 = next(s for s in mod2['submodules'] if s['id'] == 'html_bundle_592746')
            sub1_text = (out / 'ai_library' / sub1['file']).read_text(encoding='utf-8')
            self.assertIn('Outer lesson shell.', sub1_text)
            self.assertIn('Recovered Rise iframe intro text.', sub1_text)
            self.assertIn('Expanded accordion details on Pub/Sub.', sub1_text)

            # Video page + video transcript merge into submodule 02
            sub2 = next(s for s in mod2['submodules'] if s['id'] == 'video_592747')
            sub2_text = (out / 'ai_library' / sub2['file']).read_text(encoding='utf-8')
            self.assertIn('Video lesson landing text.', sub2_text)
            self.assertIn('Pub/Sub decouples producers and consumers.', sub2_text)
            self.assertIn('&t=12s', sub2_text)

            # External docs grouped by section
            ext_mod = next(m for m in hierarchy['modules'] if m['id'] == 'external_references')
            self.assertTrue(ext_mod['submodules'][0]['file'].endswith('/bigquery.md'))

            # JSONL chunks are sorted and enriched with module/submodule metadata
            chunks = [
                json.loads(line)
                for line in (out / 'ai_library' / 'study_corpus.jsonl').read_text(encoding='utf-8').splitlines()
            ]
            self.assertEqual(chunks[0]['module_id'], 'path_overview')
            video_chunk = next(c for c in chunks if c['kind'] == 'video_transcript')
            self.assertEqual(video_chunk['module_id'], 'course_templates_52')
            self.assertEqual(video_chunk['submodule_id'], 'video_592747')
            self.assertEqual(video_chunk['hierarchy_file'], sub2['file'])

            # ZIP includes both flat files and hierarchical by_path files
            zip_path = out / 'ai_library' / 'study_pack_path_16.zip'
            with zipfile.ZipFile(zip_path) as zf:
                names = set(zf.namelist())
                self.assertIn('study_corpus.jsonl', names)
                self.assertIn('by_path/path_16/INDEX.md', names)
                self.assertIn('by_path/path_16/hierarchy.json', names)
                self.assertIn(mod2['full_module_file'], names)
                self.assertIn(sub2['file'], names)
                self.assertIn('README.md', names)

    def test_write_study_readme_uses_hierarchy_and_descriptions(self):
        def sub(order, kind, title, file):
            return {'order': order, 'id': f'{kind}_{order}', 'kind': kind, 'title': title,
                    'file': file, 'chunks': 1, 'kinds': ['page']}

        hierarchy = {
            'path_id': '16',
            'path_title': 'Ruta de prueba',
            'modules': [
                {
                    'order': 0,
                    'id': 'path_overview',
                    'title': 'Vista general',
                    'dir': 'by_path/path_16/00_path_overview',
                    'full_module_file': 'by_path/path_16/00_path_overview/00_FULL_MODULE.md',
                    'submodules': [sub(0, 'overview', 'Vista general', 'by_path/path_16/00_path_overview/00_overview.md')],
                },
                {
                    'order': 1,
                    'id': 'course_templates_100',
                    'title': 'Curso de videos',
                    'dir': 'by_path/path_16/01_curso-de-videos',
                    'full_module_file': 'by_path/path_16/01_curso-de-videos/00_FULL_MODULE.md',
                    'submodules': [
                        sub(0, 'overview', 'Curso de videos', 'by_path/path_16/01_curso-de-videos/00_module_overview.md'),
                        sub(1, 'video', 'Primera lección', 'by_path/path_16/01_curso-de-videos/01_video.md'),
                        sub(2, 'lab', 'Primer lab', 'by_path/path_16/01_curso-de-videos/02_lab.md'),
                        sub(3, 'quiz', 'Primer quiz', 'by_path/path_16/01_curso-de-videos/03_quiz.md'),
                    ],
                },
                {
                    'order': 2,
                    'id': 'course_templates_200',
                    'title': 'Curso de documentos',
                    'dir': 'by_path/path_16/02_curso-de-documentos',
                    'full_module_file': 'by_path/path_16/02_curso-de-documentos/00_FULL_MODULE.md',
                    'submodules': [
                        sub(0, 'overview', 'Curso de documentos',
                            'by_path/path_16/02_curso-de-documentos/00_module_overview.md'),
                        sub(1, 'document', 'Primer documento', 'by_path/path_16/02_curso-de-documentos/01_document.md'),
                        sub(2, 'quiz', 'Segundo quiz', 'by_path/path_16/02_curso-de-documentos/02_quiz.md'),
                    ],
                },
                {
                    'order': 3,
                    'id': 'course_templates_300',
                    'title': 'Curso vacío',
                    'dir': 'by_path/path_16/03_curso-vacio',
                    'full_module_file': 'by_path/path_16/03_curso-vacio/00_FULL_MODULE.md',
                    'submodules': [
                        sub(0, 'overview', 'Curso vacío', 'by_path/path_16/03_curso-vacio/00_module_overview.md'),
                    ],
                },
                {
                    'order': 98,
                    'id': 'unmapped_path_items',
                    'title': 'Elementos sin mapear',
                    'dir': 'by_path/path_16/98_unmapped_path_items',
                    'full_module_file': 'by_path/path_16/98_unmapped_path_items/00_FULL_MODULE.md',
                    'submodules': [],
                },
            ],
        }
        descriptions = {'course_templates_100': 'Descripción del curso de videos.'}
        with tempfile.TemporaryDirectory() as td:
            ai = Path(td)
            name = write_study_readme(ai, hierarchy, descriptions)
            self.assertEqual(name, 'README.md')
            text = (ai / 'README.md').read_text(encoding='utf-8')

        self.assertIn('## Ruta de módulos', text)
        self.assertIn('| 01 | Curso de videos | 3 | 1 | 1 | 1 | 0 |', text)
        self.assertIn('| 02 | Curso de documentos | 2 | 0 | 0 | 1 | 1 |', text)
        self.assertIn('| 03 | Curso vacío | 0 | 0 | 0 | 0 | 0 |', text)
        table_rows = [
            line for line in text.splitlines()
            if line.startswith('| ') and not line.startswith('| #') and not line.startswith('| ---')
        ]
        self.assertEqual(len(table_rows), 3)

        self.assertIn('Descripción del curso de videos.', text)
        self.assertIn('Contenido: 1 video, 1 lab, 1 quiz', text)
        self.assertIn('Contenido: 1 documento, 1 quiz', text)
        self.assertIn('1. Primera lección (video): `by_path/path_16/01_curso-de-videos/01_video.md`', text)
        self.assertNotIn('00_module_overview.md', text)

        empty_section = text.split('## Módulo 03: Curso vacío', 1)[1].split('\n## ', 1)[0]
        self.assertIn(
            'Este módulo todavía no tiene lecciones capturadas. '
            'Vuelve a correr el crawl de esta certificación para completarlo.',
            empty_section,
        )
        self.assertNotIn('Lecciones en orden:', empty_section)

        self.assertIn('## Material complementario', text)
        self.assertIn('Vista general: `by_path/path_16/00_path_overview/00_FULL_MODULE.md`', text)
        self.assertIn('Elementos sin mapear: `by_path/path_16/98_unmapped_path_items/00_FULL_MODULE.md`', text)

    def test_video_transcript_prefers_course_template_source_page(self):
        curriculum = {
            'path_title': 'PCD',
            'courses': {
                '559': {
                    'module_order': 5,
                    'module_id': 'course_templates_559',
                    'module_title': 'Cloud Run',
                    'module_dir': '05_cloud-run',
                    'course_id': '559',
                },
            },
            'focuses': {},
            'submodules_by_url': {},
            'submodules_by_key': {},
        }
        chunk = {
            'kind': 'video_transcript',
            'video_id': 's2TIWIzCftM',
            'title': 'Lab video',
            'source_url': 'https://www.youtube.com/watch?v=s2TIWIzCftM',
            'source_pages': [
                'https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964',
                'https://partner.skills.google/paths/82/course_templates/559/labs/564964',
            ],
        }
        info = classify_chunk(chunk, curriculum, '82')
        self.assertEqual(info['module_id'], 'course_templates_559')


if __name__ == '__main__':
    unittest.main()
