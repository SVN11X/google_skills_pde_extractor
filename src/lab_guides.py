"""Capture Google Skills lab instructions and build structured lab guides.

The format is specified in docs/specs/lab-guide.md. Capture only navigates and
reads the page. It never starts a lab, checks progress, answers a probe or types.
Build runs offline from the saved HTML.

Exit codes of main(): 0 success, 1 runtime error, 2 invalid arguments,
3 finished but some labs were not captured.
"""
from __future__ import annotations

import argparse
import json
import logging
import re
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

from extractor import detect_access_denial, detect_auth_redirect

LOG = logging.getLogger('lab-guides')

FORMAT_VERSION = 1
INSTRUCTIONS_SELECTOR = '#markdown-lab-instructions'
LAB_URL_RE = re.compile(r'/(labs|focuses)/(\d+)')
VARIABLE_RE = re.compile(r'\{\{\{\s*([\w.\-]+)\s*(?:\|\s*"?([^"}]*?)"?\s*)?\}\}\}')
TASK_RE = re.compile(r'^Task\s+(\d+)\.', re.IGNORECASE)
LAB_CODE_RE = re.compile(r'^[A-Z]{2,5}\d{2,5}$')
LEVELS = ('Introductory', 'Fundamental', 'Intermediate', 'Advanced')
NOTE_TONES = {'ql-infobox': 'info', 'ql-warningbox': 'warning', 'ql-callout': 'callout', 'aside': 'info'}
TRANSPARENT_BLOCKS = {'div', 'section', 'blockquote', 'article', 'main'}
TRANSPARENT_INLINE = {'span', 'u', 'sup', 'sub', 'kbd', 'small', 'mark', 'font', 'abbr', 'em', 'i', 's', 'del'}
IGNORED_TAGS = {'script', 'style', 'hr', 'ql-spinner', 'ql-hint'}
TEXT_BLOCKS = {'paragraph', 'step', 'bullet'}


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def read_json(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))


def lab_key_from_url(url: str) -> str | None:
    """Return lab_<id> or focus_<id> for a lab URL, or None when it is not a lab."""
    if 'resume_on_desktop' in (url or ''):
        return None
    match = LAB_URL_RE.search(urlparse(url or '').path)
    if not match:
        return None
    return ('lab_' if match.group(1) == 'labs' else 'focus_') + match.group(2)


def hierarchy_lookup(cert_dir: Path) -> dict[str, dict]:
    """Map lab keys to module and title from ai_library hierarchy.json, with curriculum order."""
    found: dict[str, dict] = {}
    order = 0
    for hierarchy in sorted(Path(cert_dir).glob('ai_library/by_path/path_*/hierarchy.json')):
        data = read_json(hierarchy)
        for module in data.get('modules', []):
            for sub in module.get('submodules', []):
                sub_id = str(sub.get('id', ''))
                match = re.fullmatch(r'(lab|focuses)_(\d+)', sub_id)
                if sub.get('kind') != 'lab' or not match:
                    continue
                key = ('lab_' if match.group(1) == 'lab' else 'focus_') + match.group(2)
                order += 1
                found.setdefault(key, {
                    'order': order,
                    'module_index': module.get('order'),
                    'module_title': module.get('title'),
                    'title': sub.get('title'),
                })
    return found


def find_labs(cert_dir: Path) -> list[dict]:
    """List the labs of an export in path order, one entry per lab id."""
    cert_dir = Path(cert_dir)
    lookup = hierarchy_lookup(cert_dir)
    labs = []
    for meta_path in sorted(cert_dir.glob('pages/*/metadata.json')):
        meta = read_json(meta_path)
        url = str(meta.get('url', ''))
        key = lab_key_from_url(url)
        if not key:
            continue
        info = lookup.get(key, {})
        labs.append({
            'key': key,
            'url': url,
            'fetch_url': str(meta.get('fetched_url') or url),
            'title': info.get('title') or str(meta.get('title') or ''),
            'module_index': info.get('module_index'),
            'module_title': info.get('module_title'),
            '_order': info.get('order', 10 ** 9),
            '_dir': meta_path.parent.name,
        })
    labs.sort(key=lambda lab: (lab['_order'], lab['_dir']))
    unique: dict[str, dict] = {}
    for lab in labs:
        unique.setdefault(lab['key'], lab)
    return [{k: v for k, v in lab.items() if not k.startswith('_')} for lab in unique.values()]


def lab_dir(labs_dir: Path, key: str) -> Path:
    return Path(labs_dir) / key


def capture_lab(page, lab: dict, labs_dir: Path) -> str | None:
    """Open one lab page and save its instructions. Returns None, or the reason it failed.

    Only navigates and reads. Never clicks, types or presses anything.
    """
    response = page.goto(lab['fetch_url'], wait_until='domcontentloaded', timeout=60000)
    status = response.status if response else 0
    if status >= 400:
        return f'HTTP {status}'
    page.wait_for_timeout(1500)
    final_url = page.url
    title = page.title()
    html = page.content()
    issue = detect_auth_redirect(lab['fetch_url'], final_url, title, html) \
        or detect_access_denial(lab['fetch_url'], final_url, html)
    if issue:
        return issue
    target = page.locator(INSTRUCTIONS_SELECTOR)
    try:
        target.wait_for(state='attached', timeout=20000)
    except Exception as exc:
        return f'instructions not found: {type(exc).__name__}'
    instructions = target.evaluate('(el) => el.outerHTML')
    chips = page.locator('ql-lab-header').first.get_attribute('chips', timeout=3000) \
        if page.locator('ql-lab-header').count() else None
    folder = lab_dir(labs_dir, lab['key'])
    write_json(folder / 'page.json', {
        'key': lab['key'],
        'source_url': lab['url'],
        'fetched_url': lab['fetch_url'],
        'final_url': final_url,
        'title': re.sub(r'\s*\|\s*Google Skills\s*$', '', title or '').strip(),
        'chips': json.loads(chips) if chips else [],
        'captured_at': now_iso(),
    })
    (folder / 'instructions.html').write_text(instructions, encoding='utf-8', newline='\n')
    return None


def capture_labs(page, labs: list[dict], labs_dir: Path, *, force: bool = False,
                 pause: float = 3.0, sleep=time.sleep) -> dict:
    """Capture every lab that has no instructions yet. A failed lab never stops the run."""
    result = {'captured': [], 'skipped': [], 'failed': {}}
    for position, lab in enumerate(labs, 1):
        key = lab['key']
        if not force and (lab_dir(labs_dir, key) / 'instructions.html').is_file():
            result['skipped'].append(key)
            continue
        LOG.info('Lab %d/%d: %s', position, len(labs), key)
        try:
            reason = capture_lab(page, lab, labs_dir)
        except Exception as exc:
            reason = f'{type(exc).__name__}: {exc}'
        if reason:
            LOG.warning('Could not capture %s: %s', key, reason)
            result['failed'][key] = reason
        else:
            result['captured'].append(key)
        sleep(pause)
    return result


def run_capture(cert_dir: Path, *, profile_dir: str, headless: bool, force: bool, pause: float) -> dict:
    """Open the persistent browser profile and capture the labs of one export."""
    from playwright.sync_api import sync_playwright

    labs = find_labs(cert_dir)
    labs_dir = Path(cert_dir) / 'labs'
    with sync_playwright() as pw:
        context = pw.chromium.launch_persistent_context(
            profile_dir, headless=headless, viewport={'width': 1365, 'height': 900},
            accept_downloads=False, locale='en-US')
        try:
            page = context.pages[0] if context.pages else context.new_page()
            page.set_default_timeout(15000)
            result = capture_labs(page, labs, labs_dir, force=force, pause=pause)
        finally:
            context.close()
    write_index(cert_dir)
    return result


# --- Build -----------------------------------------------------------------

class GuideBuilder:
    """Turns the instructions HTML of one lab into guide sections."""

    def __init__(self) -> None:
        self.sections: list[dict] = []
        self.variables: dict[str, dict] = {}
        self.checkpoints: list[dict] = []
        self.skipped: Counter = Counter()
        self.lab_code: str | None = None

    def variable(self, key: str, label: str | None) -> str:
        label = (label or '').strip() or key.split('.')[-1]
        self.variables.setdefault(key, {'key': key, 'label': label, 'secret': 'password' in key.lower()})
        return '{{' + key + '}}'

    def normalize(self, text: str) -> str:
        return VARIABLE_RE.sub(lambda m: self.variable(m.group(1), m.group(2)), text)

    def inline(self, node) -> str:
        """Render inline content in the markdown subset: code, bold and links."""
        if isinstance(node, Comment):
            return ''
        if isinstance(node, NavigableString):
            return re.sub(r'\s+', ' ', str(node))
        if not isinstance(node, Tag):
            return ''
        name = node.name
        inner = ''.join(self.inline(child) for child in node.children)
        if name in ('strong', 'b'):
            if not inner.strip():
                return inner
            lead = ' ' if inner[:1].isspace() else ''
            trail = ' ' if inner[-1:].isspace() else ''
            return f'{lead}**{inner.strip()}**{trail}'
        if name == 'code':
            return f'`{node.get_text()}`' if node.get_text().strip() else ''
        if name == 'ql-code-block':
            text = self.code_text(node)
            return f'`{text}`' if text else ''
        if name == 'a':
            href = node.get('href')
            return f'[{inner.strip()}]({href})' if href and inner.strip() else inner
        if name == 'br':
            return ' '
        if name == 'ql-variable':
            return self.variable(str(node.get('key', '')), node.get('placeholder'))
        if name in TRANSPARENT_INLINE:
            return inner
        self.skipped[name] += 1
        return ''

    def clean(self, text: str) -> str:
        return self.normalize(re.sub(r'\s+', ' ', text).strip())

    def code_text(self, node: Tag) -> str:
        text = node.get_text()
        text = re.sub(r'^\n', '', text)
        text = re.sub(r'\n[ \t]*$', '', text)
        if '\n' not in text:
            text = text.strip()
        return self.normalize(text)

    def cell_text(self, cell: Tag) -> str:
        """Render the text of a table cell, including content wrapped in block elements."""
        parts: list[str] = []
        for child in cell.children:
            if isinstance(child, Tag) and child.name == 'img':
                parts.append(child.get('alt') or '')
            elif isinstance(child, Tag) and child.name in ('p', 'div', 'ul', 'ol', 'li', 'button'):
                parts.append(f' {self.cell_text(child)} ')
            else:
                parts.append(self.inline(child))
        return self.clean(''.join(parts))

    def table_block(self, node: Tag) -> dict | None:
        """Read a table into a th header row and td rows, or None when it has no cells."""
        header: list[str] = []
        rows: list[list[str]] = []
        first = True
        for row in node.find_all('tr'):
            if row.find_parent('table') is not node:
                continue
            cells = row.find_all(['th', 'td'], recursive=False)
            if not cells:
                continue
            if len(cells) == 1:
                nested = cells[0].find('table', recursive=False)
                if nested is not None:
                    block = self.table_block(nested)
                    if block:
                        if block['header']:
                            rows.append(block['header'])
                        rows.extend(block['rows'])
                    first = False
                    continue
            texts = [self.cell_text(cell) for cell in cells]
            if not any(texts):
                continue
            if first and any(cell.name == 'th' for cell in cells):
                header = [text for cell, text in zip(cells, texts) if cell.name == 'th']
            elif first and all(re.fullmatch(r'\*\*[^*]+\*\*', text) for text in texts if text):
                header = [text[2:-2] if text else '' for text in texts]
            else:
                rows.append(texts)
            first = False
        if not header and not rows:
            return None
        return {'type': 'table', 'header': header, 'rows': rows}

    def quiz(self, node: Tag) -> dict:
        if node.name == 'ql-true-false-probe':
            options = ['True', 'False']
            answer = str(node.get('answer', '')).strip().lower()
            index = {'true': 0, 'false': 1}.get(answer)
        else:
            try:
                options = [str(o) for o in json.loads(node.get('optiontitles') or '[]')]
            except ValueError:
                options = []
            raw = str(node.get('answerindex', '')).strip()
            index = int(raw) if raw.isdecimal() else None
        return {'type': 'quiz', 'stem': self.clean(node.get('stem') or ''), 'options': options, 'answer_index': index}

    def walk(self, parent: Tag, blocks: list[dict], mode: str = 'paragraph', number: int = 0) -> None:
        """Append blocks for the children of parent. The first text of a list item becomes a step or bullet."""
        buffer: list[str] = []
        state = {'mode': mode}

        def flush() -> None:
            text = self.clean(''.join(buffer))
            buffer.clear()
            if not text:
                return
            if state['mode'] == 'step':
                blocks.append({'type': 'step', 'number': number, 'text': text})
                state['mode'] = 'paragraph'
            elif state['mode'] == 'bullet':
                blocks.append({'type': 'bullet', 'text': text})
                state['mode'] = 'paragraph'
            else:
                blocks.append({'type': 'paragraph', 'text': text})

        for child in parent.children:
            if isinstance(child, NavigableString):
                if not isinstance(child, Comment):
                    buffer.append(str(child))
                continue
            name = child.name
            if name in ('p', 'li') or name in TRANSPARENT_BLOCKS:
                flush()
                before = len(blocks)
                self.walk(child, blocks, state['mode'], number)
                if len(blocks) > before:
                    state['mode'] = 'paragraph'
            elif name in ('ol', 'ul'):
                flush()
                self.list_blocks(child, blocks)
            elif name in ('h3', 'h4', 'h5', 'h6', 'h2', 'h1'):
                flush()
                text = self.clean(child.get_text())
                if text:
                    blocks.append({'type': 'heading', 'level': int(name[1]), 'text': text})
            elif name == 'ql-code-block':
                flush()
                blocks.append({
                    'type': 'code',
                    'role': 'output' if child.has_attr('output') else 'command',
                    'language': child.get('language') or 'plaintext',
                    'text': self.code_text(child),
                })
            elif name == 'img':
                flush()
                blocks.append({'type': 'image', 'alt': child.get('alt') or '', 'src': child.get('src') or ''})
            elif name == 'table':
                flush()
                block = self.table_block(child)
                if block:
                    blocks.append(block)
            elif name == 'button' and child.find('img'):
                flush()
                self.walk(child, blocks)
            elif name in NOTE_TONES:
                flush()
                inner: list[dict] = []
                self.walk(child, inner)
                text = '\n'.join(b['text'] for b in inner if b['type'] in TEXT_BLOCKS)
                blocks.append({'type': 'note', 'tone': NOTE_TONES[name], 'text': text})
                blocks.extend(b for b in inner if b['type'] not in TEXT_BLOCKS)
            elif name == 'ql-activity-tracking':
                flush()
                step_raw = str(child.get('step', '')).strip()
                step = int(step_raw) if step_raw.isdecimal() else None
                title = self.clean(child.get_text())
                blocks.append({'type': 'checkpoint', 'step': step, 'title': title})
            elif name in ('ql-multiple-choice-probe', 'ql-true-false-probe'):
                flush()
                blocks.append(self.quiz(child))
            elif name in IGNORED_TAGS:
                continue
            elif name in ('strong', 'b', 'code', 'a', 'br', 'ql-variable') or name in TRANSPARENT_INLINE:
                buffer.append(self.inline(child))
            else:
                flush()
                self.skipped[name] += 1
        flush()

    def list_blocks(self, node: Tag, blocks: list[dict]) -> None:
        ordered = node.name == 'ol'
        start = str(node.get('start', '1')).strip()
        counter = int(start) if start.isdecimal() else 1
        for item in node.find_all('li', recursive=False):
            self.walk(item, blocks, 'step' if ordered else 'bullet', counter)
            counter += 1

    def build(self, html: str) -> None:
        soup = BeautifulSoup(html, 'html.parser')
        root = soup.find(id='markdown-lab-instructions') or soup
        current: dict | None = None
        pending: list = []
        in_lab_code = False

        def finish() -> None:
            nonlocal current
            if current is not None:
                self.walk(_wrap(pending), current['blocks'])
                pending.clear()
                self.sections.append(current)

        for child in list(root.children):
            if isinstance(child, Tag) and child.name == 'h2':
                title = self.clean(child.get_text())
                if LAB_CODE_RE.match(title) and current is None and not self.sections:
                    self.lab_code = title
                    in_lab_code = True
                    continue
                in_lab_code = False
                finish()
                current = {'kind': 'intro', 'title': title, 'blocks': []}
                task = TASK_RE.match(title)
                if task:
                    current['kind'] = 'task'
                    current['task_number'] = int(task.group(1))
                elif 'setup' in title.lower():
                    current['kind'] = 'setup'
                continue
            if in_lab_code:
                continue
            if current is None:
                if isinstance(child, Tag) or str(child).strip():
                    current = {'kind': 'intro', 'title': 'Introduction', 'blocks': []}
                else:
                    continue
            pending.append(child)
        finish()
        self.classify()
        self.collect_checkpoints()

    def classify(self) -> None:
        tasks = [i for i, s in enumerate(self.sections) if s['kind'] == 'task']
        if not tasks:
            return
        for index, section in enumerate(self.sections):
            if index > tasks[-1] and section['kind'] != 'task':
                section['kind'] = 'wrap_up'
            elif index < tasks[0] and section['kind'] != 'setup':
                section['kind'] = 'intro'
            elif section['kind'] not in ('task', 'setup', 'wrap_up'):
                section['kind'] = 'task'

    def collect_checkpoints(self) -> None:
        for index, section in enumerate(self.sections):
            for block in section['blocks']:
                if block['type'] == 'checkpoint':
                    self.checkpoints.append({'step': block['step'], 'title': block['title'], 'section_index': index})


def _wrap(nodes: list) -> Tag:
    wrapper = BeautifulSoup('<div></div>', 'html.parser').div
    for node in nodes:
        wrapper.append(node.extract() if hasattr(node, 'extract') else NavigableString(str(node)))
    return wrapper


def parse_chips(chips: list[str]) -> dict:
    """Read duration, level and lab code from the lab header chips."""
    facts: dict = {'duration_minutes': None, 'level': None, 'code': None}
    for chip in chips or []:
        text = str(chip).strip()
        if text in LEVELS:
            facts['level'] = text
        elif text.startswith('ID:'):
            facts['code'] = text[3:].strip() or None
        elif text.lower().startswith('updated'):
            continue
        elif re.search(r'\b(hour|minute)s?\b', text, re.IGNORECASE):
            hours = re.search(r'(\d+)\s*hours?', text, re.IGNORECASE)
            minutes = re.search(r'(\d+)\s*minutes?', text, re.IGNORECASE)
            facts['duration_minutes'] = (int(hours.group(1)) * 60 if hours else 0) + (int(minutes.group(1)) if minutes else 0)
    return facts


def build_guide(html: str, page: dict, key: str, fallback_title: str = '') -> tuple[dict, Counter]:
    """Build the guide of one lab from its saved HTML and page.json. Returns the guide and skipped tags."""
    builder = GuideBuilder()
    builder.build(html)
    facts = parse_chips(page.get('chips', []))
    guide = {
        'format_version': FORMAT_VERSION,
        'key': key,
        'title': page.get('title') or fallback_title,
        'code': facts['code'] or builder.lab_code,
        'source_url': page.get('source_url'),
        'captured_at': page.get('captured_at'),
        'duration_minutes': facts['duration_minutes'],
        'level': facts['level'],
        'variables': list(builder.variables.values()),
        'checkpoints': builder.checkpoints,
        'sections': builder.sections,
    }
    return guide, builder.skipped


def build_labs(cert_dir: Path) -> dict:
    """Build lab_guide.json for every captured lab, then rewrite index.json."""
    labs_dir = Path(cert_dir) / 'labs'
    result = {'built': [], 'missing': [], 'failed': {}}
    for lab in find_labs(cert_dir):
        folder = lab_dir(labs_dir, lab['key'])
        html_path, page_path = folder / 'instructions.html', folder / 'page.json'
        if not html_path.is_file() or not page_path.is_file():
            result['missing'].append(lab['key'])
            continue
        try:
            guide, skipped = build_guide(html_path.read_text(encoding='utf-8'), read_json(page_path),
                                         lab['key'], lab['title'])
        except (OSError, ValueError) as exc:
            LOG.error('Could not build %s: %s', lab['key'], exc)
            result['failed'][lab['key']] = str(exc)
            continue
        write_json(folder / 'lab_guide.json', guide)
        if skipped:
            LOG.info('%s: skipped unknown elements %s', lab['key'], dict(skipped))
        result['built'].append(lab['key'])
    write_index(cert_dir)
    return result


def write_index(cert_dir: Path) -> dict:
    """Write labs/index.json with the state of every lab: missing, captured or built."""
    cert_dir = Path(cert_dir)
    labs_dir = cert_dir / 'labs'
    entries = []
    for lab in find_labs(cert_dir):
        folder = lab_dir(labs_dir, lab['key'])
        if (folder / 'lab_guide.json').is_file():
            state = 'built'
        elif (folder / 'instructions.html').is_file():
            state = 'captured'
        else:
            state = 'missing'
        title = lab['title']
        if (folder / 'page.json').is_file():
            title = read_json(folder / 'page.json').get('title') or title
        entries.append({
            'key': lab['key'],
            'title': title,
            'source_url': lab['url'],
            'module_index': lab['module_index'],
            'module_title': lab['module_title'],
            'state': state,
            'guide': f"{lab['key']}/lab_guide.json" if state == 'built' else None,
        })
    index = {'format_version': FORMAT_VERSION, 'certification': cert_dir.name,
             'generated_at': now_iso(), 'labs': entries}
    write_json(labs_dir / 'index.json', index)
    return index


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='lab_guides',
        description=('Capture lab instructions without starting any lab, and build lab guides. '
                     'Exit codes: 0=success, 1=runtime error, 2=invalid arguments, 3=some labs not captured.'),
    )
    parser.add_argument('action', choices=['capture', 'build'])
    parser.add_argument('--out', required=True, help='Certification export directory')
    parser.add_argument('--force', action='store_true', help='Capture again labs that already have instructions.html')
    parser.add_argument('--profile-dir', default='.google_skills_browser', help='Local Playwright profile directory')
    parser.add_argument('--headless', action='store_true')
    parser.add_argument('--delay', type=float, default=3.0, help='Pause in seconds between lab pages')
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
    cert_dir = Path(args.out)
    if not cert_dir.is_dir():
        LOG.error('Export directory not found: %s', cert_dir)
        return 2
    try:
        if args.action == 'capture':
            result = run_capture(cert_dir, profile_dir=args.profile_dir, headless=args.headless,
                                 force=args.force, pause=args.delay)
            LOG.info('Captured %d, skipped %d, failed %d',
                     len(result['captured']), len(result['skipped']), len(result['failed']))
            for key, reason in result['failed'].items():
                LOG.warning('Not captured: %s (%s)', key, reason)
            return 3 if result['failed'] else 0
        result = build_labs(cert_dir)
        LOG.info('Built %d, missing capture %d, failed %d',
                 len(result['built']), len(result['missing']), len(result['failed']))
        if result['failed']:
            return 1
        return 3 if result['missing'] else 0
    except (OSError, ValueError) as exc:
        LOG.error('%s', exc)
        return 1


if __name__ == '__main__':
    sys.exit(main())
