from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import extractor
import yt_dlp_runner
from extractor import (
    canonical,
    extract_page,
    extract_youtube_ids,
    is_learning_url,
    is_public_article_url,
    norm_url,
    process_videos,
    seed_from_html,
)

BASE = 'https://www.skills.google/paths/16'


class ExtractorTests(unittest.TestCase):
    def test_seed_list(self):
        modules = [{'steps': [{'activities': [
            {'id': 1, 'title': 'Lab One', 'href': '/focuses/2794?parent=catalog&path=16', 'description': 'Prueba'},
            {'id': 2, 'title': 'Course One', 'href': '/paths/16/course_templates/1157', 'description': 'Curso de datos'},
        ]}]}]
        html = f"<html><main><h1>Ruta</h1><ql-contents-menu modules='{json.dumps(modules)}'></ql-contents-menu></main></html>"
        seed = seed_from_html(html)
        self.assertEqual(seed['activity_count'], 2)
        self.assertTrue(seed['activities'][0]['url'].startswith('https://www.skills.google/focuses/2794'))
        self.assertEqual(seed['activities'][1]['title'], 'Course One')

    def test_catalog_from_path_page(self):
        original = extractor.START
        try:
            extractor.START = 'https://partner.skills.google/paths/82'
            page = {'url': extractor.START, 'title': 'PCD', 'activities': [
                {'url': 'https://partner.skills.google/paths/82/course_templates/874', 'title': 'A'},
                {'url': 'https://partner.skills.google/paths/82/course_templates/874', 'title': 'dup'},
                {'title': 'no url'},
                {'url': 'https://partner.skills.google/paths/82/course_templates/465', 'title': 'B'},
            ]}
            catalog = extractor.catalog_from_path_page(page)
            self.assertEqual(catalog['activity_count'], 2)
            self.assertEqual([x['title'] for x in catalog['activities']], ['A', 'B'])
            self.assertEqual(catalog['source_url'], extractor.START)
            self.assertEqual(catalog['title'], 'PCD')
        finally:
            extractor.START = original

    def test_catalog_from_empty_path_page(self):
        self.assertEqual(extractor.catalog_from_path_page({'url': BASE, 'title': 'Vacía', 'activities': []}), {})

    def test_metadata_and_videos(self):
        page = '''<html><title>Lección</title><main><h1>Pipeline streaming</h1>
        <p>El procedimiento usa Dataflow y Apache Beam.</p>
        <a href='/focuses/123'>Laboratorio</a>
        <iframe src='https://www.youtube.com/embed/dQw4w9WgXcQ'></iframe>
        <img src='https://cdn.qwiklabs.com/image.png' alt='Diagrama'/>
        </main><script>var secret='should not enter saved page'</script></html>'''
        parsed = extract_page(page, BASE)
        self.assertEqual(len(parsed['activities']), 1)
        self.assertEqual(len(parsed['videos']), 1)
        self.assertEqual(len(parsed['images']), 1)
        self.assertIn('Apache Beam', parsed['markdown'])
        self.assertNotIn('secret', parsed['markdown'])

    def test_link_filters(self):
        self.assertEqual(
            canonical('https://www.skills.google/paths/16/course_templates/53'),
            canonical('https://www.skills.google/course_templates/53'),
        )
        self.assertFalse(is_learning_url('https://www.skills.google/my_account/payments'))
        self.assertIsNone(norm_url('javascript:alert(1)'))
        self.assertEqual(extract_youtube_ids('https://www.youtube.com/watch?v=dQw4w9WgXcQ', []), ['dQw4w9WgXcQ'])

    def test_public_article_url_accepts_docs_under_any_path(self):
        accepted = (
            'https://cloud.google.com/run/docs/quickstarts',
            'https://cloud.google.com/functions/docs/concepts/overview',
            'https://docs.cloud.google.com/workflows/docs/overview',
            'https://cloud.google.com/bigquery/pricing',
        )
        rejected = (
            'https://cloud.google.com/run',
            'https://example.com/docs/run',
            'https://cloud.google.com.evil.test/docs/x',
        )
        for address in accepted:
            with self.subTest(address=address):
                self.assertTrue(is_public_article_url(address))
        for address in rejected:
            with self.subTest(address=address):
                self.assertFalse(is_public_article_url(address))

    def test_saved_seed_is_13(self):
        path = Path(__file__).resolve().parents[1] / 'config' / 'seed_catalog.json'
        data = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(data['activity_count'], 13)
        self.assertEqual(len(data['activities']), 13)
        self.assertEqual(len({x['url'].split('?')[0] for x in data['activities']}), 13)

    def test_videos_transcription_and_frames_same_run(self):
        """One pass attempts subtitle fallback, Whisper and two-method frames."""
        vid = 'dQw4w9WgXcQ'
        events = []

        def no_api(video_id, folder):
            events.append('transcript-api')
            return 'Sin transcripcion directa'

        def no_subs(url, folder):
            events.append('yt-dlp-subtitles')
            return 'Sin subtitulos'

        def fake_download(url, folder, *, audio_only=False):
            events.append('download-video')
            source = folder / 'source.mp4'
            source.write_bytes(b'test')
            return source, None

        def fake_whisper(source, folder, model):
            events.append('whisper')
            (folder / 'transcript.txt').write_text('[0.0s] Hola mundo', encoding='utf-8')
            return None

        def fake_frames(source, folder, seconds, method):
            events.append('frames-' + method)
            subdirs = ('interval', 'scene') if method == 'both' else ('',)
            for sub in subdirs:
                target = folder / 'frames' / sub if sub else folder / 'frames'
                target.mkdir(parents=True, exist_ok=True)
                (target / 'frame_00001.jpg').write_bytes(b'test')
            return None

        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            with patch.object(extractor, 'yt_fetch_transcript', no_api), \
                 patch.object(extractor, 'run_yt_dlp_subtitles', no_subs), \
                 patch.object(extractor, 'download_video', fake_download), \
                 patch.object(extractor, 'run_whisper', fake_whisper), \
                 patch.object(extractor, 'extract_frames', fake_frames):
                pages = {'x': {'url': BASE, 'videos': [{'id': vid}]}}
                results = process_videos(pages, tmp_path, frames=True, whisper=True, frame_method='both')
                self.assertEqual(results[0]['transcript'], 'ok')
                self.assertEqual(results[0]['frames'], 2)
                self.assertEqual(events, ['transcript-api', 'yt-dlp-subtitles', 'download-video', 'whisper', 'frames-both'])
                self.assertFalse((tmp_path / 'videos' / vid / 'source.mp4').exists())

    def test_avoid_action_endpoints_but_keep_real_lessons(self):
        cases = {
            'https://www.skills.google/paths/16/course_templates/229/video/607609': True,
            'https://www.skills.google/paths/16/course_templates/229/labs/607613': True,
            'https://www.skills.google/paths/16/course_templates/229/video/607609/complete_button': False,
            'https://www.skills.google/paths/16/course_templates/229/enroll': False,
            'https://www.skills.google/paths/16/course_templates/229/quizzes/607615/start': False,
            'https://www.skills.google/paths/16/course_templates/229/course_surveys/0': False,
            'https://www.skills.google/focuses/607613/resume_on_desktop_email?parent=course_template': False,
            'https://www.skills.google/paths/16/course_templates/1157/labs/Limitations': False,
        }
        for address, expected in cases.items():
            with self.subTest(address=address):
                self.assertIs(is_learning_url(address), expected)

    def test_video_resume_does_not_redownload_completed_work(self):
        events = []
        vid = 'stj830n-1uE'
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            folder = tmp_path / 'videos' / vid
            (folder / 'frames' / 'interval').mkdir(parents=True)
            (folder / 'frames' / 'scene').mkdir(parents=True)
            (folder / 'transcript.txt').write_text('[0.0s] Ya descargado', encoding='utf-8')
            (folder / 'frames' / 'interval' / 'frame_00001.jpg').write_bytes(b'jpeg')
            (folder / 'frames' / 'scene' / 'frame_00001.jpg').write_bytes(b'jpeg')
            with patch.object(extractor, 'yt_fetch_transcript', lambda *a: events.append('api')), \
                 patch.object(extractor, 'download_video', lambda *a, **kw: events.append('media')):
                result = process_videos(
                    {'a': {'url': 'https://www.skills.google/paths/16/course_templates/1157/video/650769',
                           'videos': [{'id': vid}]}},
                    tmp_path, frames=True, whisper=True, frame_method='both',
                )
            self.assertEqual(events, [])
            self.assertEqual(result[0]['transcript'], 'ok')
            self.assertEqual(result[0]['frames'], 2)
            self.assertTrue((tmp_path / 'videos_manifest.json').exists())

    def test_yt_dlp_runner_accepts_project_local_deno_runtime(self):
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            tool = tmp_path / '.tools' / 'deno' / ('deno.exe' if yt_dlp_runner.os.name == 'nt' else 'deno')
            tool.parent.mkdir(parents=True)
            tool.write_bytes(b'mock')
            with patch.object(yt_dlp_runner, 'ROOT', tmp_path):
                cmd = yt_dlp_runner.yt_dlp_command(['--skip-download'])
            self.assertIn('deno:' + str(tool), cmd)

    def test_detect_access_denial_and_auth_redirect(self):
        denied_html = '<html><title>Dashboard | Google Skills for Partners</title><body>Sorry, access denied to this resource.</body></html>'
        self.assertIsNotNone(extractor.detect_access_denial(
            'https://partner.skills.google/paths/82/course_templates/663',
            'https://partner.skills.google/',
            denied_html,
        ))
        self.assertIsNotNone(extractor.detect_access_denial(
            'https://partner.skills.google/paths/82/course_templates/663',
            'https://partner.skills.google/dashboard',
            '<html><body>Dashboard</body></html>',
        ))
        self.assertIsNone(extractor.detect_access_denial(
            'https://www.skills.google/course_templates/663',
            'https://www.skills.google/course_templates/663',
            '<html><main><h1>Deploy Kubernetes Applications on Google Cloud</h1></main></html>',
        ))
        signin_html = '<html><title>Sign in | Google Skills</title><body>You need to sign in or sign up before continuing.</body></html>'
        self.assertIsNotNone(extractor.detect_auth_redirect(
            'https://www.skills.google/course_templates/663/labs/592456',
            'https://www.skills.google/users/sign_in',
            'Sign in | Google Skills',
            signin_html,
        ))
        self.assertIsNone(extractor.detect_auth_redirect(
            'https://www.skills.google/course_templates/663/labs/592456',
            'https://www.skills.google/course_templates/663/labs/592456',
            'Lab title',
            '<html><main><h1>Lab title</h1><p>Instructions</p></main></html>',
        ))

    def test_public_skills_fallback_url_maps_partner_courses_only(self):
        self.assertEqual(
            extractor.public_skills_fallback_url('https://partner.skills.google/paths/82/course_templates/663'),
            'https://www.skills.google/course_templates/663',
        )
        self.assertEqual(
            extractor.public_skills_fallback_url('https://partner.skills.google/paths/82/course_templates/663/labs/592456'),
            'https://www.skills.google/course_templates/663/labs/592456',
        )
        self.assertEqual(
            extractor.public_skills_fallback_url('https://partner.skills.google/course_templates/741'),
            'https://www.skills.google/course_templates/741',
        )
        self.assertIsNone(extractor.public_skills_fallback_url('https://partner.skills.google/paths/82'))
        self.assertIsNone(extractor.public_skills_fallback_url('https://www.skills.google/course_templates/663'))

    def test_write_page_records_fetched_url_when_different(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td)
            page = {
                'url': 'https://partner.skills.google/paths/82/course_templates/663',
                'fetched_url': 'https://www.skills.google/course_templates/663',
                'title': 'Deploy Kubernetes Applications on Google Cloud',
                'markdown': 'Lab list',
            }
            folder = extractor.write_page(out, page)
            md = (folder / 'content.md').read_text(encoding='utf-8')
            self.assertIn('Origen: https://partner.skills.google/paths/82/course_templates/663', md)
            self.assertIn('Fuente recuperada: https://www.skills.google/course_templates/663', md)
            meta = json.loads((folder / 'metadata.json').read_text(encoding='utf-8'))
            self.assertEqual(meta['fetched_url'], 'https://www.skills.google/course_templates/663')


if __name__ == '__main__':
    unittest.main()
