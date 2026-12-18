"""Offline tests for lab discovery, capture safety and lab guide building."""
from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import lab_guides as lg

FIXTURE = (ROOT / 'tests' / 'fixtures' / 'lab_instructions_sample.html').read_text(encoding='utf-8')
CHIPS = ['1 Credit', '1 hour 30 minutes', 'Intermediate', 'Updated 2 days ago', 'ID: ABC123']
PAGE = {'title': 'Sample lab', 'source_url': 'https://www.skills.google/focuses/1', 'chips': CHIPS,
        'captured_at': '2026-01-01T00:00:00+00:00'}


def build():
    return lg.build_guide(FIXTURE, PAGE, 'focus_1')


def blocks_of(guide, kind=None, title=None):
    for section in guide['sections']:
        if (kind and section['kind'] == kind) or (title and section['title'] == title):
            return section['blocks']
    raise AssertionError('section not found')


def write_page(root: Path, name: str, url: str, **extra) -> None:
    folder = root / 'pages' / name
    folder.mkdir(parents=True)
    (folder / 'metadata.json').write_text(json.dumps({'url': url, 'title': 'CODE1', **extra}), encoding='utf-8')


def write_hierarchy(root: Path, subs: list[dict], module_order: int = 2) -> None:
    folder = root / 'ai_library' / 'by_path' / 'path_9'
    folder.mkdir(parents=True)
    data = {'path_id': '9', 'path_title': 'P', 'modules': [
        {'order': module_order, 'id': 'm', 'title': 'Module Two', 'submodules': subs}]}
    (folder / 'hierarchy.json').write_text(json.dumps(data), encoding='utf-8')


class LabDiscoveryTests(unittest.TestCase):
    def test_lab_key_from_url(self):
        self.assertEqual(lg.lab_key_from_url('https://www.skills.google/paths/82/course_sessions/1/labs/652674'), 'lab_652674')
        self.assertEqual(lg.lab_key_from_url('https://www.skills.google/focuses/3473?parent=catalog'), 'focus_3473')
        self.assertEqual(lg.lab_key_from_url('https://partner.skills.google/course_templates/663/labs/592456'), 'lab_592456')
        self.assertIsNone(lg.lab_key_from_url('https://www.skills.google/focuses/3473/resume_on_desktop_email'))
        self.assertIsNone(lg.lab_key_from_url('https://www.skills.google/course_templates/663'))

    def test_find_labs_dedupes_and_uses_hierarchy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_page(root, 'a_page', 'https://www.skills.google/focuses/2')
            write_page(root, 'b_page', 'https://www.skills.google/paths/9/course_sessions/5/labs/7', fetched_url='https://www.skills.google/labs/7x')
            write_page(root, 'c_dup', 'https://www.skills.google/focuses/2?parent=catalog')
            write_page(root, 'd_other', 'https://www.skills.google/course_templates/1')
            write_hierarchy(root, [
                {'id': 'lab_7', 'kind': 'lab', 'title': 'Hierarchy title'},
                {'id': 'focuses_2', 'kind': 'lab', 'title': 'Second'},
            ])
            labs = lg.find_labs(root)
        self.assertEqual([lab['key'] for lab in labs], ['lab_7', 'focus_2'])
        self.assertEqual(labs[0]['title'], 'Hierarchy title')
        self.assertEqual(labs[0]['fetch_url'], 'https://www.skills.google/labs/7x')
        self.assertEqual(labs[0]['module_index'], 2)
        self.assertEqual(labs[0]['module_title'], 'Module Two')

    def test_lab_without_hierarchy_has_null_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_page(root, 'p', 'https://www.skills.google/focuses/5')
            lab = lg.find_labs(root)[0]
        self.assertIsNone(lab['module_index'])
        self.assertIsNone(lab['module_title'])
        self.assertEqual(lab['title'], 'CODE1')


class GuideBuildTests(unittest.TestCase):
    def test_updated_chip_does_not_override_duration(self):
        facts = lg.parse_chips(['5 Credits', '45 minutes', 'Intermediate', 'Updated 12 hours ago', 'ID: GSP000'])
        self.assertEqual(facts['duration_minutes'], 45)

    def test_header_facts(self):
        guide, _ = build()
        self.assertEqual(guide['duration_minutes'], 90)
        self.assertEqual(guide['level'], 'Intermediate')
        self.assertEqual(guide['code'], 'ABC123')
        guide, _ = lg.build_guide(FIXTURE, {'title': 'x'}, 'focus_1')
        self.assertIsNone(guide['duration_minutes'])
        self.assertIsNone(guide['level'])
        self.assertEqual(guide['code'], 'ABC123')

    def test_section_kinds(self):
        guide, _ = build()
        kinds = [(s['kind'], s['title']) for s in guide['sections']]
        self.assertEqual(kinds, [
            ('intro', 'Overview'),
            ('setup', 'Setup and requirements'),
            ('task', 'Task 1. Configure the region'),
            ('task', 'Task 2. Write a file'),
            ('wrap_up', 'Test your understanding'),
            ('wrap_up', 'Congratulations!'),
        ])
        self.assertEqual([s.get('task_number') for s in guide['sections'] if s['kind'] == 'task'], [1, 2])

    def test_code_roles_and_language(self):
        guide, _ = build()
        codes = [b for b in blocks_of(guide, title='Task 1. Configure the region') if b['type'] == 'code']
        self.assertEqual([(c['role'], c['language']) for c in codes], [('command', 'bash'), ('output', 'plaintext')])

    def test_code_text_is_preserved(self):
        guide, _ = build()
        code = blocks_of(guide, title='Task 2. Write a file')[0]
        self.assertEqual(code['text'], '{\n    "name": "{{project_0.project_id}}-bucket",\n\t"tab": true\n}')

    def test_variables_are_normalized(self):
        guide, _ = build()
        text = json.dumps(guide)
        self.assertNotIn('{{{', text)
        self.assertIn('gcloud config set compute/region {{project_0.default_region}}', text)
        keys = [v['key'] for v in guide['variables']]
        self.assertEqual(keys, ['user_0.username', 'user_0.password', 'project_0.project_id', 'project_0.default_region'])
        self.assertEqual(len(keys), len(set(keys)))
        labels = {v['key']: v['label'] for v in guide['variables']}
        self.assertEqual(labels['project_0.project_id'], 'PROJECT_ID')
        self.assertEqual(labels['project_0.default_region'], 'REGION')
        prose = blocks_of(guide, kind='setup')[-1]['text']
        self.assertEqual(prose, 'Your project is {{project_0.project_id}}.')

    def test_secret_detection(self):
        guide, _ = build()
        secret = {v['key']: v['secret'] for v in guide['variables']}
        self.assertTrue(secret['user_0.password'])
        self.assertFalse(secret['user_0.username'])

    def test_checkpoints_point_to_their_section(self):
        guide, _ = build()
        self.assertEqual(guide['checkpoints'], [
            {'step': 1, 'title': 'Configure the region', 'section_index': 2},
            {'step': 2, 'title': 'Write the file', 'section_index': 3},
        ])
        for cp in guide['checkpoints']:
            blocks = guide['sections'][cp['section_index']]['blocks']
            self.assertIn({'type': 'checkpoint', 'step': cp['step'], 'title': cp['title']}, blocks)

    def test_quiz(self):
        guide, _ = build()
        quiz = blocks_of(guide, title='Test your understanding')[0]
        self.assertEqual(quiz, {'type': 'quiz', 'stem': 'Which color is the sky on a clear day?',
                                'options': ['Red', 'Green', 'Blue'], 'answer_index': 2})

    def test_note_tones(self):
        guide, _ = build()
        tones = [b['tone'] for s in guide['sections'] for b in s['blocks'] if b['type'] == 'note']
        self.assertEqual(tones, ['info', 'warning', 'callout'])
        note = blocks_of(guide, title='Overview')[1]
        self.assertEqual(note['text'], '**Note:** Plain information for the reader.')

    def test_markdown_subset_and_images(self):
        guide, _ = build()
        para = blocks_of(guide, title='Overview')[0]['text']
        self.assertEqual(para, 'This invented lab shows a **tiny** workflow with `widgets`. See the [sample docs](https://example.com/docs).')
        images = [b for b in blocks_of(guide, title='Task 1. Configure the region') if b['type'] == 'image']
        self.assertEqual(images, [{'type': 'image', 'alt': 'Region list', 'src': 'https://cdn.qwiklabs.com/region-sample'}])

    def test_steps_restart_in_nested_lists(self):
        guide, _ = build()
        blocks = blocks_of(guide, title='Task 1. Configure the region')
        steps = [(b['number'], b['text']) for b in blocks if b['type'] == 'step']
        self.assertEqual(steps, [(1, 'Run the following command:'), (1, 'Open the list:'),
                                 (1, 'Inner step one'), (2, 'Inner step two'), (2, 'Close the list.')])
        self.assertEqual([b['text'] for b in blocks if b['type'] == 'bullet'], ['First nested bullet', 'Second nested bullet'])
        self.assertEqual([b['text'] for b in blocks if b['type'] == 'heading'], ['Check the result'])

    def test_table_block(self):
        guide, _ = build()
        tables = [b for b in blocks_of(guide, title='Task 2. Write a file') if b['type'] == 'table']
        self.assertEqual(tables, [{
            'type': 'table',
            'header': ['Setting', 'Value'],
            'rows': [['Region', '{{project_0.default_region}}'], ['Bucket', 'demo-bucket']],
        }])

    def test_table_without_th_has_empty_header(self):
        html = ('<div id="markdown-lab-instructions"><h2>Task 1. X</h2>'
                '<table><tr><td>Only cell</td></tr></table></div>')
        guide, skipped = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'][0],
                         {'type': 'table', 'header': [], 'rows': [['Only cell']]})
        self.assertNotIn('table', skipped)

    def test_table_cells_with_block_content(self):
        html = ('<div id="markdown-lab-instructions"><h2>Task 1. X</h2>'
                '<table><tr>'
                '<td><p>Field text</p></td>'
                '<td><p><ql-variable key="project_0.x" placeholder="X"></ql-variable></p></td>'
                '</tr><tr>'
                '<td><button><img alt="Icon name"></button></td>'
                '<td><p>Plain</p></td>'
                '</tr></table></div>')
        guide, skipped = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'][0], {
            'type': 'table',
            'header': [],
            'rows': [['Field text', '{{project_0.x}}'], ['Icon name', 'Plain']],
        })
        self.assertEqual(dict(skipped), {})

    def test_table_with_bold_first_row_uses_it_as_header(self):
        html = ('<div id="markdown-lab-instructions"><h2>Task 1. X</h2>'
                '<table><tr><td><strong>FIELD</strong></td><td><strong>VALUE</strong></td></tr>'
                '<tr><td>Region</td><td>us-east1</td></tr></table></div>')
        guide, skipped = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'][0], {
            'type': 'table',
            'header': ['FIELD', 'VALUE'],
            'rows': [['Region', 'us-east1']],
        })
        self.assertEqual(dict(skipped), {})

    def test_aside_is_an_info_note(self):
        html = ('<div id="markdown-lab-instructions"><h2>Overview</h2>'
                '<aside>Remember the region.</aside></div>')
        guide, skipped = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'][0],
                         {'type': 'note', 'tone': 'info', 'text': 'Remember the region.'})
    def test_code_block_in_table_cell_becomes_inline_code(self):
        html = ('<div id="markdown-lab-instructions"><h2>Task 1. X</h2>'
                '<table><tr><th>Bucket</th></tr>'
                '<tr><td><ql-code-block language="ebnf" templated="">gcs-bucket-'
                '{{{project_0.project_id | Project ID}}}_eds</ql-code-block></td></tr>'
                '</table></div>')
        guide, skipped = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'][0], {
            'type': 'table', 'header': ['Bucket'],
            'rows': [['`gcs-bucket-{{project_0.project_id}}_eds`']],
        })
        self.assertIn({'key': 'project_0.project_id', 'label': 'Project ID', 'secret': False}, guide['variables'])
        self.assertNotIn('ql-code-block', skipped)

    def test_code_block_in_table_cell_accepts_unquoted_label(self):
        html = ('<div id="markdown-lab-instructions"><h2>Task 1. X</h2>'
                '<table><tr><th>Region</th></tr>'
                '<tr><td><ql-code-block language="ebnf" templated="">'
                '{{{project_0.default_region | Region}}}</ql-code-block></td></tr>'
                '</table></div>')
        guide, _ = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'][0]['rows'], [['`{{project_0.default_region}}`']])
        self.assertIn({'key': 'project_0.default_region', 'label': 'Region', 'secret': False}, guide['variables'])

    def test_nested_table_rows_are_flattened(self):
        html = ('<div id="markdown-lab-instructions"><h2>Task 1. X</h2>'
                '<table><tbody>'
                '<tr><td colspan="2"><table><tbody>'
                '<tr><th>Connection</th><th>Type</th></tr>'
                '<tr><td>Click <b>Connect</b></td><td>Peer</td></tr>'
                '</tbody></table></td></tr>'
                '<tr><td>Outer</td><td>Row</td></tr>'
                '</tbody></table></div>')
        guide, skipped = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'][0], {
            'type': 'table', 'header': [],
            'rows': [['Connection', 'Type'], ['Click **Connect**', 'Peer'], ['Outer', 'Row']],
        })
        self.assertEqual(dict(skipped), {})

    def test_ql_hint_is_ignored_not_skipped(self):
        html = ('<div id="markdown-lab-instructions"><h2>Task 1. X</h2>'
                '<p>Try the command.</p><ql-hint state="hidden"></ql-hint></div>')
        guide, skipped = lg.build_guide(html, {'title': 'x'}, 'focus_1')
        self.assertEqual(guide['sections'][0]['blocks'], [{'type': 'paragraph', 'text': 'Try the command.'}])
        self.assertEqual(dict(skipped), {})

    def test_unknown_elements_are_skipped_and_counted(self):
        guide, skipped = build()
        self.assertEqual(dict(skipped), {'ql-unknown-widget': 1})
        self.assertNotIn('Unsupported table', json.dumps(guide))

    def test_guide_text_has_only_the_markdown_subset(self):
        guide, _ = build()
        for section in guide['sections']:
            for block in section['blocks']:
                self.assertNotRegex(block.get('text', ''), r'<[a-z/]')


class IndexTests(unittest.TestCase):
    def test_index_states(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'cert_x'
            for number in (1, 2, 3):
                write_page(root, f'p{number}', f'https://www.skills.google/focuses/{number}')
            labs_dir = root / 'labs'
            (labs_dir / 'focus_2').mkdir(parents=True)
            (labs_dir / 'focus_2' / 'instructions.html').write_text(FIXTURE, encoding='utf-8')
            (labs_dir / 'focus_2' / 'page.json').write_text(json.dumps(PAGE), encoding='utf-8')
            (labs_dir / 'focus_3').mkdir()
            (labs_dir / 'focus_3' / 'instructions.html').write_text(FIXTURE, encoding='utf-8')
            (labs_dir / 'focus_3' / 'page.json').write_text(json.dumps(PAGE), encoding='utf-8')
            states = {e['key']: e['state'] for e in lg.write_index(root)['labs']}
            self.assertEqual(states, {'focus_1': 'missing', 'focus_2': 'captured', 'focus_3': 'captured'})
            result = lg.build_labs(root)
            index = json.loads((labs_dir / 'index.json').read_text(encoding='utf-8'))
            self.assertEqual(result['missing'], ['focus_1'])
            by_key = {e['key']: e for e in index['labs']}
            self.assertEqual(by_key['focus_1']['state'], 'missing')
            self.assertIsNone(by_key['focus_1']['guide'])
            self.assertEqual(by_key['focus_2']['state'], 'built')
            self.assertEqual(by_key['focus_2']['guide'], 'focus_2/lab_guide.json')
            self.assertEqual(by_key['focus_2']['title'], 'Sample lab')
            self.assertEqual(index['certification'], 'cert_x')
            self.assertEqual(index['format_version'], 1)
            guide = json.loads((labs_dir / 'focus_2' / 'lab_guide.json').read_text(encoding='utf-8'))
            self.assertEqual(guide['key'], 'focus_2')


class FakeResponse:
    status = 200


class FakeLocator:
    def __init__(self, page, selector):
        self.page, self.selector = page, selector

    @property
    def first(self):
        return self

    def count(self):
        self.page.calls.append('locator.count')
        return 1 if self.selector == 'ql-lab-header' else 0

    def wait_for(self, **kwargs):
        self.page.calls.append('locator.wait_for')
        if self.page.fail_instructions:
            raise TimeoutError('not attached')

    def evaluate(self, script, *args, **kwargs):
        self.page.calls.append('locator.evaluate')
        return '<div id="markdown-lab-instructions"><h2>Task 1. X</h2></div>'

    def get_attribute(self, name, **kwargs):
        self.page.calls.append('locator.get_attribute')
        return json.dumps(CHIPS)


class FakePage:
    """Offers only read and navigation calls. Anything else raises AttributeError."""

    def __init__(self, html='<html></html>', url='https://www.skills.google/focuses/1', title='Sample lab | Google Skills',
                 fail_instructions=False):
        self.calls, self.html, self.url, self._title = [], html, url, title
        self.fail_instructions = fail_instructions

    def goto(self, url, **kwargs):
        self.calls.append('goto')
        return FakeResponse()

    def wait_for_timeout(self, ms):
        self.calls.append('wait_for_timeout')

    def title(self):
        self.calls.append('title')
        return self._title

    def content(self):
        self.calls.append('content')
        return self.html

    def locator(self, selector):
        self.calls.append(f'locator:{selector}')
        return FakeLocator(self, selector)


LAB = {'key': 'focus_1', 'url': 'https://www.skills.google/focuses/1', 'fetch_url': 'https://www.skills.google/focuses/1'}


class CaptureTests(unittest.TestCase):
    def test_capture_only_navigates_and_reads(self):
        page = FakePage()
        with tempfile.TemporaryDirectory() as tmp:
            result = lg.capture_labs(page, [LAB], Path(tmp), pause=0, sleep=lambda s: None)
            self.assertEqual(result['captured'], ['focus_1'])
            page_json = json.loads((Path(tmp) / 'focus_1' / 'page.json').read_text(encoding='utf-8'))
            self.assertTrue((Path(tmp) / 'focus_1' / 'instructions.html').is_file())
        self.assertEqual(page_json['title'], 'Sample lab')
        self.assertEqual(page_json['chips'], CHIPS)
        allowed = {'goto', 'wait_for_timeout', 'title', 'content', 'locator.count', 'locator.wait_for',
                   'locator.evaluate', 'locator.get_attribute'}
        self.assertTrue(all(call in allowed or call.startswith('locator:') for call in page.calls), page.calls)

    def test_capture_source_never_interacts(self):
        source = (ROOT / 'src' / 'lab_guides.py').read_text(encoding='utf-8')
        for verb in ('click', 'dblclick', 'fill', 'type', 'press', 'check', 'select_option', 'dispatch_event',
                     'set_input_files', 'hover', 'tap', 'keyboard', 'mouse'):
            self.assertIsNone(re.search(rf'\.{verb}\(', source), verb)

    def test_resume_skips_captured_labs_unless_forced(self):
        with tempfile.TemporaryDirectory() as tmp:
            lg.capture_labs(FakePage(), [LAB], Path(tmp), pause=0, sleep=lambda s: None)
            page = FakePage()
            result = lg.capture_labs(page, [LAB], Path(tmp), pause=0, sleep=lambda s: None)
            self.assertEqual(result['skipped'], ['focus_1'])
            self.assertEqual(page.calls, [])
            result = lg.capture_labs(page, [LAB], Path(tmp), force=True, pause=0, sleep=lambda s: None)
            self.assertEqual(result['captured'], ['focus_1'])

    def test_failures_are_reported_and_do_not_stop_the_run(self):
        second = dict(LAB, key='focus_2')
        with tempfile.TemporaryDirectory() as tmp:
            signed_out = FakePage(html='You need to sign in or sign up before continuing')
            result = lg.capture_labs(signed_out, [LAB, second], Path(tmp), pause=0, sleep=lambda s: None)
            self.assertEqual(sorted(result['failed']), ['focus_1', 'focus_2'])
            self.assertIn('inicio de sesión', result['failed']['focus_1'])
            self.assertFalse((Path(tmp) / 'focus_1' / 'instructions.html').exists())
            missing = FakePage(fail_instructions=True)
            result = lg.capture_labs(missing, [LAB], Path(tmp), pause=0, sleep=lambda s: None)
            self.assertIn('instructions not found', result['failed']['focus_1'])


if __name__ == '__main__':
    unittest.main()
