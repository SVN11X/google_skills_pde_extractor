"""Only recover referenced, public Rise SVGs; do not open courses or quizzes.

Inputs come from prior verified lesson_blocks.json evidence. Does not touch
lesson_blocks.json, lesson_content.md, rise_deep_manifest.json or transcripts.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from rise_svg_asset import is_safe_svg_document

MAX_BYTES = 4 * 1024 * 1024
PAGE_RE = re.compile(r'https://www\.skills\.google/paths/16/course_templates/(\d+)/(documents|html_bundles)/(\d+)\Z')


def page_directory(url: str) -> str | None:
    match = PAGE_RE.fullmatch(url)
    if not match:
        return None
    course, kind, item = match.groups()
    return f'paths__16__course_templates__{course}__{kind}__{item}'


def allowed_svg_url(url: str) -> bool:
    if not isinstance(url, str):
        return False
    p = urlparse(url)
    return (p.scheme == 'https' and p.hostname == 'storage.googleapis.com' and
            not p.username and not p.password and not p.query and not p.fragment and
            p.path.startswith('/cloud-training/cls-html5-courses/') and
            p.path.lower().endswith('.svg'))


def inventory(out: Path) -> list[dict]:
    manifest_file = out / 'rise_deep_manifest.json'
    manifest = json.loads(manifest_file.read_text(encoding='utf-8'))
    result = []
    for url, item in manifest.items():
        directory = page_directory(url)
        if not directory or not isinstance(item, dict) or not item.get('lesson_mapping_verified'):
            continue
        expected_rel = Path('pages') / directory / 'rise_deep' / 'lesson_blocks.json'
        if item.get('evidence_file', '').replace('\\', '/') != expected_rel.as_posix():
            continue
        evidence_file = out / expected_rel
        if not evidence_file.is_file() or not evidence_file.resolve().is_relative_to(out.resolve()):
            continue
        evidence = json.loads(evidence_file.read_text(encoding='utf-8'))
        if evidence.get('source_url') != url or evidence.get('rise_lesson_id') != item.get('lesson_id'):
            continue
        if int(evidence.get('images_failed') or 0) == 0:
            continue
        assets = sorted({src for block in evidence.get('blocks', [])
                         for src in block.get('images', []) if allowed_svg_url(src)})
        for source in assets:
            result.append({'lesson_url': url, 'source_url': source,
                           'lesson_title': evidence.get('lesson_title') or '',
                           'folder': (out / 'pages' / directory / 'rise_deep')})
    return result


def fetch_svg(url: str) -> bytes:
    if not allowed_svg_url(url):
        raise ValueError('URL_de_SVG_fuera_de_lista_permitida')
    request = urllib.request.Request(url, headers={'Accept': 'image/svg+xml'})
    class NoRedirects(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None  # Never follow to another host, including private IPs.
    opener = urllib.request.build_opener(NoRedirects())
    with opener.open(request, timeout=18) as response:
        mime = (response.headers.get('content-type') or '').split(';', 1)[0].strip().lower()
        if response.status != 200 or mime not in ('image/svg+xml', 'application/xml', 'text/xml', 'application/octet-stream'):
            raise ValueError(f'respuesta_imagen_invalida:{response.status}:{mime}')
        raw = response.read(MAX_BYTES + 1)
    if not is_safe_svg_document(raw):
        raise ValueError('svg_xml_no_seguro_o_invalido')
    return raw


def repair(out: Path, *, audit_only: bool = False) -> dict:
    out = out.resolve()
    tasks = inventory(out)
    report = {'generated_at': datetime.now(timezone.utc).isoformat(),
              'source': 'verified lesson_blocks.json SVG references only',
              'lessons': len({task['lesson_url'] for task in tasks}),
              'svg_candidates': len(tasks), 'downloaded': 0, 'already_present': 0,
              'failed': 0, 'audit_only': audit_only, 'assets': []}
    for idx, task in enumerate(tasks, 1):
        entry = {k: v for k, v in task.items() if k != 'folder'}
        entry['status'] = 'candidate' if audit_only else 'failed'
        if not audit_only:
            try:
                raw = fetch_svg(task['source_url'])
                digest = hashlib.sha256(raw).hexdigest()[:16]
                dest = task['folder'] / 'images' / (digest + '.svg')
                if dest.is_file() and dest.read_bytes() == raw:
                    report['already_present'] += 1
                    entry['status'] = 'already_present'
                else:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    temp = dest.with_suffix('.svg.tmp')
                    temp.write_bytes(raw)
                    temp.replace(dest)
                    report['downloaded'] += 1
                    entry['status'] = 'downloaded'
                entry['local_file'] = dest.relative_to(out).as_posix()
            except Exception as exc:
                report['failed'] += 1
                entry['error'] = f'{type(exc).__name__}: {exc}'[:180]
        report['assets'].append(entry)
        print(f'[{idx}/{len(tasks)}] {task["lesson_url"].rsplit("/", 1)[-1]} '
              f'{entry["status"]}', flush=True)
    report_path = out / 'rise_svg_repair_report.json'
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='assets'}, indent=2), flush=True)
    return report


def main():
    parser = argparse.ArgumentParser(description='Recupera únicamente SVG públicos referenciados en Rise Path 16')
    parser.add_argument('--out', type=Path, default=Path('export_pde'))
    parser.add_argument('--audit-only', action='store_true')
    args = parser.parse_args()
    repair(args.out, audit_only=args.audit_only)


if __name__ == '__main__':
    main()
