"""Build source-grounded, timestamped study data from local Google Skills archives.

No AI model, network, credentials or browser access required. The corpus is
machine-readable JSONL + Markdown, suitable for upload or embedding/indexing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import tempfile
import unicodedata
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse, urlunparse

from package_security import redact_signed_urls
from skills_paths import DEFAULT_OUT_DIR, find_certification_by_url, is_skills_host


KIND_PRIORITY = {
    'page': 0,
    'recovered_document': 1,
    'recovered_html_bundle': 2,
    'recovered_quiz': 3,
    'rise_deep_observation': 4,
    'quiz_visible_preview': 5,
    'video_transcript': 6,
}

SUB_KIND_MAP = {
    'video': 'video',
    'html_bundles': 'html_bundle',
    'documents': 'document',
    'labs': 'lab',
    'quizzes': 'quiz',
    'course_surveys': 'survey',
}


def slugify(text: str, max_len: int = 56) -> str:
    """Convert a title or identifier into a safe, ASCII filesystem slug."""
    normalized = unicodedata.normalize('NFKD', str(text or ''))
    ascii_text = normalized.encode('ascii', 'ignore').decode('ascii').lower()
    slug = re.sub(r'[^a-z0-9]+', '-', ascii_text).strip('-')
    if len(slug) > max_len:
        slug = slug[:max_len].rstrip('-')
    return slug or 'item'


def _canonical_skills_url(url: str) -> str:
    parsed = urlparse(str(url or ''))
    if not is_skills_host(parsed.hostname):
        return str(url or '')
    clean_path = parsed.path.rstrip('/') or '/'
    return urlunparse(('https', parsed.hostname, clean_path, '', '', ''))


def _parse_skills_route(url: str) -> dict | None:
    parsed = urlparse(str(url or ''))
    if not is_skills_host(parsed.hostname):
        return None
    path = parsed.path.rstrip('/')
    if m := re.fullmatch(r'/paths/(\d+)', path):
        return {'kind': 'path_overview', 'path_id': m.group(1)}
    if m := re.fullmatch(r'(?:/paths/\d+)?/course_templates/(\d+)', path):
        return {'kind': 'course_overview', 'course_id': m.group(1)}
    if m := re.fullmatch(
        r'(?:/paths/\d+)?/course_templates/(\d+)/(video|html_bundles|documents|labs|quizzes|course_surveys)/([^/]+)',
        path,
    ):
        return {
            'kind': 'submodule',
            'course_id': m.group(1),
            'sub_kind': SUB_KIND_MAP[m.group(2)],
            'item_id': m.group(3),
        }
    if m := re.fullmatch(r'(?:/paths/\d+)?/course_templates/(\d+)/badge', path):
        return {'kind': 'submodule', 'course_id': m.group(1), 'sub_kind': 'badge', 'item_id': 'badge'}
    if m := re.fullmatch(r'/focuses/(\d+)', path):
        return {'kind': 'focus', 'focus_id': m.group(1)}
    if m := re.fullmatch(r'(?:/paths/\d+)?/course_sessions/(\d+)/labs/([^/]+)', path):
        return {'kind': 'session_lab', 'session_id': m.group(1), 'item_id': m.group(2)}
    return {'kind': 'other_skills', 'path': path}


def build_curriculum(out: Path, path_id: str) -> dict:
    """Build ordered module and submodule lookup tables from local export metadata."""
    catalog = read_json(out / 'initial_catalog.json', {})
    path_meta = read_json(out / 'pages' / f'paths__{path_id}' / 'metadata.json', {})
    coverage = read_json(out / 'coverage_report.json', {})
    registered = find_certification_by_url(str(coverage.get('path', ''))) if isinstance(coverage, dict) else None
    path_title = (
        (catalog.get('title') if isinstance(catalog, dict) else None)
        or (path_meta.get('title') if isinstance(path_meta, dict) else None)
        or (registered.get('name') if registered else None)
        or f'Path {path_id}'
    )

    page_meta_by_course: dict[str, dict] = {}
    if (out / 'pages').is_dir():
        for meta_path in sorted((out / 'pages').glob('*/metadata.json')):
            meta = read_json(meta_path, {})
            if not isinstance(meta, dict) or not meta.get('url'):
                continue
            route = _parse_skills_route(meta['url'])
            if route and route['kind'] == 'course_overview':
                cid = route['course_id']
                # Prefer path-scoped metadata over un-scoped duplicate if both exist.
                if cid not in page_meta_by_course or f'/paths/{path_id}/' in meta['url']:
                    page_meta_by_course[cid] = meta

    top_activities: list[dict] = []
    seen_top: set[tuple[str, str]] = set()
    for source in (catalog, path_meta):
        if not isinstance(source, dict):
            continue
        for act in source.get('activities', []) or []:
            if not isinstance(act, dict) or not act.get('url'):
                continue
            route = _parse_skills_route(act['url'])
            if not route:
                continue
            if route['kind'] == 'course_overview':
                key = ('course', route['course_id'])
            elif route['kind'] == 'focus':
                key = ('focus', route['focus_id'])
            else:
                continue
            if key in seen_top:
                continue
            seen_top.add(key)
            top_activities.append({'key': key, 'title': act.get('title') or '', 'url': act['url']})

    for cid, meta in sorted(page_meta_by_course.items(), key=lambda kv: int(kv[0])):
        key = ('course', cid)
        if key not in seen_top:
            seen_top.add(key)
            top_activities.append({'key': key, 'title': meta.get('title') or f'Course {cid}', 'url': meta['url']})

    courses: dict[str, dict] = {}
    focuses: dict[str, dict] = {}
    submodules_by_url: dict[str, dict] = {}
    submodules_by_key: dict[tuple[str, str, str], dict] = {}

    for order, item in enumerate(top_activities, 1):
        kind_key, ident = item['key']
        title = item['title'].strip()
        if kind_key == 'course':
            course_meta = page_meta_by_course.get(ident, {})
            if not title:
                title = (course_meta.get('title') or f'Course {ident}').strip()
            mod_id = f'course_templates_{ident}'
            mod_dir = f'{order:02d}_{slugify(title)}'
            course_entry = {
                'module_order': order,
                'module_id': mod_id,
                'module_title': title,
                'module_dir': mod_dir,
                'course_id': ident,
            }
            courses[ident] = course_entry
            seen_subs: set[tuple[str, str]] = set()
            sub_order = 0
            for act in course_meta.get('activities', []) or []:
                if not isinstance(act, dict) or not act.get('url'):
                    continue
                sub_route = _parse_skills_route(act['url'])
                if not sub_route or sub_route['kind'] != 'submodule' or sub_route['course_id'] != ident:
                    continue
                sub_key = (sub_route['sub_kind'], sub_route['item_id'])
                if sub_key in seen_subs:
                    continue
                seen_subs.add(sub_key)
                sub_order += 1
                sub_title = (act.get('title') or f"{sub_route['sub_kind']} {sub_route['item_id']}").strip()
                if sub_route['sub_kind'] == 'badge':
                    sub_file = f'{sub_order:02d}_badge.md'
                else:
                    sub_file = (
                        f"{sub_order:02d}_{sub_route['sub_kind']}_"
                        f"{slugify(sub_route['item_id'], 20)}_{slugify(sub_title, 44)}.md"
                    )
                sub_info = {
                    'module_order': order,
                    'module_id': mod_id,
                    'module_title': title,
                    'module_dir': mod_dir,
                    'submodule_order': sub_order,
                    'submodule_id': f"{sub_route['sub_kind']}_{sub_route['item_id']}",
                    'submodule_kind': sub_route['sub_kind'],
                    'submodule_title': sub_title,
                    'submodule_file': sub_file,
                }
                submodules_by_url[_canonical_skills_url(act['url'])] = sub_info
                submodules_by_key[(ident, sub_route['sub_kind'], sub_route['item_id'])] = sub_info
        else:
            title = title or f'Focus {ident}'
            focuses[ident] = {
                'module_order': order,
                'module_id': f'focuses_{ident}',
                'module_title': title,
                'module_dir': f'{order:02d}_{slugify(title)}',
            }

    return {
        'path_title': path_title,
        'courses': courses,
        'focuses': focuses,
        'submodules_by_url': submodules_by_url,
        'submodules_by_key': submodules_by_key,
    }


def classify_chunk(chunk: dict, curriculum: dict, path_id: str) -> dict:
    """Map a corpus chunk to its hierarchical path -> module -> submodule coordinates."""
    ref_url = chunk.get('source_url', '')
    if chunk.get('kind') == 'video_transcript':
        skills_sources = [
            u for u in (chunk.get('source_pages') or [])
            if is_skills_host(urlparse(str(u)).hostname)
        ]
        if skills_sources:
            ref_url = next(
                (u for u in skills_sources if _canonical_skills_url(u) in curriculum['submodules_by_url']),
                next((u for u in skills_sources if '/course_templates/' in urlparse(str(u)).path), skills_sources[0]),
            )

    parsed = urlparse(str(ref_url))
    if chunk.get('source_scope') == 'reference_external' or not is_skills_host(parsed.hostname):
        parts = [seg for seg in parsed.path.split('/') if seg]
        section = slugify(parts[0], 32) if parts else 'general'
        info = {
            'module_order': 99,
            'module_id': 'external_references',
            'module_title': 'External Documentation References',
            'module_dir': '99_external_references',
            'submodule_order': 1,
            'submodule_id': f'ext_{section}',
            'submodule_kind': 'external_doc',
            'submodule_title': section,
            'submodule_file': f'{section}.md',
        }
    else:
        canon = _canonical_skills_url(ref_url)
        route = _parse_skills_route(ref_url)
        if canon in curriculum['submodules_by_url']:
            info = dict(curriculum['submodules_by_url'][canon])
        elif route and route['kind'] == 'submodule' and (
            route['course_id'], route['sub_kind'], route['item_id']
        ) in curriculum['submodules_by_key']:
            info = dict(curriculum['submodules_by_key'][(route['course_id'], route['sub_kind'], route['item_id'])])
        elif route and route['kind'] == 'path_overview':
            info = {
                'module_order': 0,
                'module_id': 'path_overview',
                'module_title': curriculum['path_title'],
                'module_dir': '00_path_overview',
                'submodule_order': 0,
                'submodule_id': 'overview',
                'submodule_kind': 'overview',
                'submodule_title': curriculum['path_title'],
                'submodule_file': '00_overview.md',
            }
        elif route and route['kind'] == 'course_overview' and route['course_id'] in curriculum['courses']:
            course = curriculum['courses'][route['course_id']]
            info = {
                'module_order': course['module_order'],
                'module_id': course['module_id'],
                'module_title': course['module_title'],
                'module_dir': course['module_dir'],
                'submodule_order': 0,
                'submodule_id': f"course_{route['course_id']}_overview",
                'submodule_kind': 'overview',
                'submodule_title': course['module_title'],
                'submodule_file': '00_module_overview.md',
            }
        elif route and route['kind'] == 'submodule' and route['course_id'] in curriculum['courses']:
            course = curriculum['courses'][route['course_id']]
            title = chunk.get('title') or f"{route['sub_kind']} {route['item_id']}"
            info = {
                'module_order': course['module_order'],
                'module_id': course['module_id'],
                'module_title': course['module_title'],
                'module_dir': course['module_dir'],
                'submodule_order': 99,
                'submodule_id': f"{route['sub_kind']}_{route['item_id']}",
                'submodule_kind': route['sub_kind'],
                'submodule_title': title,
                'submodule_file': f"99_{route['sub_kind']}_{slugify(route['item_id'], 20)}_{slugify(title, 40)}.md",
            }
        elif route and route['kind'] == 'focus' and route['focus_id'] in curriculum['focuses']:
            focus = curriculum['focuses'][route['focus_id']]
            info = {
                'module_order': focus['module_order'],
                'module_id': focus['module_id'],
                'module_title': focus['module_title'],
                'module_dir': focus['module_dir'],
                'submodule_order': 0,
                'submodule_id': focus['module_id'],
                'submodule_kind': 'lab',
                'submodule_title': focus['module_title'],
                'submodule_file': '00_activity.md',
            }
        else:
            fallback_name = chunk.get('video_id') or chunk.get('title') or parsed.path.rsplit('/', 1)[-1] or 'item'
            slug = slugify(fallback_name, 48)
            info = {
                'module_order': 98,
                'module_id': 'unmapped_path_items',
                'module_title': 'Unmapped Path Items',
                'module_dir': '98_unmapped_path_items',
                'submodule_order': 99,
                'submodule_id': slug,
                'submodule_kind': chunk.get('kind', 'page'),
                'submodule_title': chunk.get('title') or ref_url,
                'submodule_file': f'{slug}.md',
            }

    info['hierarchy_file'] = f"by_path/path_{path_id}/{info['module_dir']}/{info['submodule_file']}"
    return info


def write_hierarchical_library(ai: Path, path_id: str, curriculum: dict, corpus: list[dict]) -> dict:
    """Write path -> module -> submodule Markdown files, INDEX.md, and hierarchy.json."""
    by_path_dir = ai / 'by_path' / f'path_{path_id}'
    shutil.rmtree(by_path_dir, ignore_errors=True)
    by_path_dir.mkdir(parents=True, exist_ok=True)

    grouped: dict[tuple[int, str, str, str], dict[tuple[int, str, str, str, str], list[dict]]] = {}
    for item in corpus:
        mod_key = (
            item['module_order'],
            item['_module_dir'],
            item['module_id'],
            item['module_title'],
        )
        sub_key = (
            item['submodule_order'],
            item['_submodule_file'],
            item['submodule_id'],
            item['submodule_kind'],
            item['submodule_title'],
        )
        grouped.setdefault(mod_key, {}).setdefault(sub_key, []).append(item)

    generated_rel_paths: list[str] = []
    hierarchy_modules: list[dict] = []
    index_lines = [
        f"# {curriculum['path_title']} (Path {path_id})",
        '',
        'Hierarchical index ordered by curriculum module and submodule.',
        '',
    ]

    for mod_key in sorted(grouped):
        mod_order, mod_dir, mod_id, mod_title = mod_key
        mod_path = by_path_dir / mod_dir
        mod_path.mkdir(parents=True, exist_ok=True)
        full_mod_rel = f'{mod_dir}/00_FULL_MODULE.md'
        full_mod_ai = f'by_path/path_{path_id}/{full_mod_rel}'
        index_lines.append(f'## {mod_order:02d}. {mod_title} (`{mod_id}`)')
        index_lines.append('')
        index_lines.append(f'- [Archivo consolidado del módulo]({full_mod_rel}) (`00_FULL_MODULE.md`)')
        sub_entries: list[dict] = []
        mod_toc: list[str] = []
        mod_sections: list[str] = []
        total_mod_chunks = 0

        for sub_key in sorted(grouped[mod_key]):
            sub_order, sub_file, sub_id, sub_kind, sub_title = sub_key
            items = grouped[mod_key][sub_key]
            total_mod_chunks += len(items)
            target = mod_path / sub_file
            rel_from_by_path = f'{mod_dir}/{sub_file}'
            rel_from_ai = f'by_path/path_{path_id}/{rel_from_by_path}'
            source_urls = sorted({it['source_url'] for it in items if it.get('source_url')})
            kinds = sorted({it['kind'] for it in items})

            lines = [
                f'# {sub_title}',
                '',
                f'- Module: {mod_title} (`{mod_id}`)',
                f'- Submodule: `{sub_id}` (kind: `{sub_kind}`, order: {sub_order})',
                f'- Chunks: {len(items)} | Kinds: {", ".join(kinds)}',
            ]
            if source_urls:
                lines.append(f'- Sources: {", ".join(source_urls[:5])}')
            lines.append('')

            mod_toc.append(f'- {sub_order:02d}. {sub_title} (`{sub_kind}`, {len(items)} chunks)')
            mod_sections.append(f'## {sub_order:02d}. {sub_title} (`{sub_kind}`)')
            if source_urls:
                mod_sections.append(f'Sources: {", ".join(source_urls[:5])}')
            mod_sections.append('')

            for it in items:
                header = f"## [{it['kind']}] {it['title']}"
                lines.append(header)
                lines.append(f"Source: {it['source_url']}")
                if 'timestamp_url' in it:
                    lines.append(f"Time: {it['start_seconds']}-{it['end_seconds']}s | {it['timestamp_url']}")
                lines.append(f"ID: `{it['id']}` | Provenance: `{it['provenance']}`")
                lines.extend(['', it['text'], ''])

                mod_sections.append(f"### [{it['kind']}] {it['title']}")
                mod_sections.append(f"Source: {it['source_url']}")
                if 'timestamp_url' in it:
                    mod_sections.append(f"Time: {it['start_seconds']}-{it['end_seconds']}s | {it['timestamp_url']}")
                mod_sections.append(f"ID: `{it['id']}` | Provenance: `{it['provenance']}`")
                mod_sections.extend(['', it['text'], ''])

            target.write_text('\n'.join(lines) + '\n', encoding='utf-8')
            generated_rel_paths.append(rel_from_ai)
            index_lines.append(
                f"- [{sub_title}]({rel_from_by_path}) (`{sub_kind}`, {len(items)} chunks)"
            )
            sub_entries.append({
                'order': sub_order,
                'id': sub_id,
                'kind': sub_kind,
                'title': sub_title,
                'file': rel_from_ai,
                'chunks': len(items),
                'kinds': kinds,
            })

        full_mod_lines = [
            f'# {mod_order:02d}. {mod_title}',
            '',
            f'- Path: `{path_id}` | Module ID: `{mod_id}`',
            f'- Submodules: {len(sub_entries)} | Total chunks: {total_mod_chunks}',
            '',
            '## Tabla de contenidos',
            '',
            *mod_toc,
            '',
            *mod_sections,
        ]
        (mod_path / '00_FULL_MODULE.md').write_text('\n'.join(full_mod_lines) + '\n', encoding='utf-8')
        generated_rel_paths.append(full_mod_ai)

        index_lines.append('')
        hierarchy_modules.append({
            'order': mod_order,
            'id': mod_id,
            'title': mod_title,
            'dir': f'by_path/path_{path_id}/{mod_dir}',
            'full_module_file': full_mod_ai,
            'submodules': sub_entries,
        })

    index_md = by_path_dir / 'INDEX.md'
    index_md.write_text('\n'.join(index_lines) + '\n', encoding='utf-8')
    generated_rel_paths.append(f'by_path/path_{path_id}/INDEX.md')

    hierarchy_json = by_path_dir / 'hierarchy.json'
    hierarchy_data = {
        'path_id': path_id,
        'path_title': curriculum['path_title'],
        'modules': hierarchy_modules,
    }
    hierarchy_json.write_text(json.dumps(hierarchy_data, ensure_ascii=False, indent=2), encoding='utf-8')
    generated_rel_paths.append(f'by_path/path_{path_id}/hierarchy.json')

    return {
        'hierarchy_index': f'by_path/path_{path_id}/INDEX.md',
        'hierarchy_json': f'by_path/path_{path_id}/hierarchy.json',
        'modules_count': len(hierarchy_modules),
        'submodule_files_count': len(generated_rel_paths) - 2,
        'archive_files': generated_rel_paths,
    }


def read_json(path, fallback):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


def sha(text: str):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


def safe_relative(path: Path, base: Path) -> str:
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        return ''


def path_id_for(out: Path) -> str:
    report = read_json(out / 'coverage_report.json', {})
    match = re.search(r'/paths/(\d+)', str(report.get('path', '')))
    if match:
        return match.group(1)
    catalog = read_json(out / 'initial_catalog.json', {})
    match = re.search(r'/paths/(\d+)', str(catalog.get('source_url', '')))
    if match:
        return match.group(1)
    match = re.search(r'(?:path_|paths_)(\d+)', out.name)
    return match.group(1) if match else 'unknown'


def split_paragraphs(content: str, max_chars=1800):
    """Bound chunk sizes while retaining paragraph boundaries when possible."""
    paragraphs = re.split(r'\n\s*\n', content)
    pieces, current = [], ''
    for paragraph in paragraphs:
        paragraph = paragraph.strip()
        if not paragraph:
            continue
        # Split unusually long paragraphs deterministically, without dropping text.
        while len(paragraph) > max_chars:
            if current:
                pieces.append(current.strip()); current = ''
            cutoff = paragraph.rfind(' ', 1, max_chars)
            if cutoff < max_chars // 2:
                cutoff = max_chars
            pieces.append(paragraph[:cutoff].strip())
            paragraph = paragraph[cutoff:].strip()
        if paragraph and current and len(current) + len(paragraph) + 2 > max_chars:
            pieces.append(current.strip()); current = ''
        if paragraph:
            current = f'{current}\n\n{paragraph}' if current else paragraph
    if current:
        pieces.append(current.strip())
    return pieces


def video_chunks(data: dict, max_chars=1800):
    """Group contiguous subtitle segments. Start/end always come from source."""
    spans = []
    segments = data.get('segments', []) if isinstance(data, dict) else []
    current = []
    length = 0
    for segment in segments:
        if not isinstance(segment, dict):
            continue
        text = str(segment.get('text', '')).strip()
        if not text:
            continue
        try:
            start = float(segment['start'])
            duration = max(0.0, float(segment.get('duration', 0)))
        except (ValueError, TypeError, KeyError):
            continue
        entry = {'text': text, 'start': start, 'end': start + duration}
        if current and length + len(text) > max_chars:
            spans.append(current)
            current = []
            length = 0
        current.append(entry)
        length += len(text) + 1
    if current:
        spans.append(current)
    return spans


def frames_for(folder: Path, out: Path, max_items=8):
    frames = []
    for img in sorted(folder.rglob('*.jpg')) + sorted(folder.rglob('*.png')):
        if 'frames' in img.parts or 'frame' in img.name.lower() or 'scene' in img.name.lower():
            relative = safe_relative(img, out)
            if relative:
                frames.append(relative)
        if len(frames) >= max_items:
            break
    return frames


STUDY_MODULE_EXCLUDE = ('path_overview', 'unmapped_path_items', 'external_references')

STUDY_KIND_LABELS = {
    'video': 'videos',
    'lab': 'labs',
    'quiz': 'quizzes',
    'document': 'documentos',
    'html_bundle': 'lecciones interactivas',
    'survey': 'encuestas',
    'badge': 'insignias',
}

STUDY_KIND_SINGULAR = {
    'video': 'video',
    'lab': 'lab',
    'quiz': 'quiz',
    'document': 'documento',
    'html_bundle': 'lección interactiva',
    'survey': 'encuesta',
    'badge': 'insignia',
}


def write_study_readme(ai: Path, hierarchy: dict, descriptions: dict) -> str:
    """Write ai_library/README.md, a study guide that walks the learner through each module in order."""
    path_id = str(hierarchy.get('path_id') or '')
    path_title = str(hierarchy.get('path_title') or f'Path {path_id}')
    modules = [m for m in hierarchy.get('modules', []) or [] if isinstance(m, dict)]
    study_modules = [m for m in modules if m.get('id') not in STUDY_MODULE_EXCLUDE]

    def submodules_of(module: dict) -> list[dict]:
        return [s for s in module.get('submodules', []) or [] if isinstance(s, dict)]

    def kind_counts(submodules: list[dict]) -> dict:
        counts: dict[str, int] = {}
        for sub in submodules:
            kind = sub.get('kind')
            if kind == 'overview':
                continue
            counts[kind] = counts.get(kind, 0) + 1
        return counts

    def module_order(module: dict) -> int:
        return int(module.get('order') or 0)

    lines = [
        f'# {path_title}: guía de estudio por módulos',
        '',
        f'Este paquete reúne el material de la ruta {path_title} (Path {path_id}) en el orden del temario oficial. '
        'Avanza un módulo a la vez. Cada módulo tiene un archivo completo (`00_FULL_MODULE.md`) y un archivo por lección.',
        '',
        '## Cómo estudiar con esta guía',
        '',
        '1. Lee la descripción del módulo y la lista de lecciones antes de empezar.',
        '2. Estudia las lecciones en el orden indicado. Las transcripciones de video tienen marcas de tiempo '
        'para volver al minuto exacto.',
        f'3. Si estudias con una IA, sigue `INSTRUCCIONES_IA.md`: primero `by_path/path_{path_id}/INDEX.md`, '
        'después un módulo o una lección por vez.',
        '4. Al terminar cada módulo, responde sus quizzes sin mirar el material y repasa lo que fallaste.',
        '',
        '## Ruta de módulos',
        '',
        '| # | Módulo | Lecciones | Videos | Labs | Quizzes | Documentos |',
        '| --- | --- | --- | --- | --- | --- | --- |',
    ]
    for module in study_modules:
        submodules = submodules_of(module)
        lessons = [s for s in submodules if s.get('kind') != 'overview']
        counts = kind_counts(submodules)
        lines.append(
            f"| {module_order(module):02d} | {module.get('title') or ''} | {len(lessons)} | "
            f"{counts.get('video', 0)} | {counts.get('lab', 0)} | {counts.get('quiz', 0)} | "
            f"{counts.get('document', 0)} |"
        )

    for module in study_modules:
        submodules = submodules_of(module)
        lessons = [s for s in submodules if s.get('kind') != 'overview']
        lines.extend(['', f"## Módulo {module_order(module):02d}: {module.get('title') or ''}", ''])
        description = str(descriptions.get(module.get('id')) or '').strip()
        if description:
            lines.extend([description, ''])
        lines.append(f"Archivo completo: `{module.get('full_module_file') or ''}`")
        counts = kind_counts(submodules)
        content = ', '.join(
            f'{count} {(STUDY_KIND_SINGULAR if count == 1 else STUDY_KIND_LABELS).get(kind, kind)}'
            for kind, count in counts.items() if count
        )
        if content:
            lines.append(f'Contenido: {content}')
        if lessons:
            lines.extend(['', 'Lecciones en orden:', ''])
            for index, sub in enumerate(lessons, 1):
                lines.append(
                    f"{index}. {sub.get('title') or ''} ({sub.get('kind') or ''}): `{sub.get('file') or ''}`"
                )
        else:
            lines.extend([
                '',
                'Este módulo todavía no tiene lecciones capturadas. '
                'Vuelve a correr el crawl de esta certificación para completarlo.',
            ])

    extra_modules = [m for m in modules if m.get('id') in STUDY_MODULE_EXCLUDE]
    if extra_modules:
        lines.extend(['', '## Material complementario', ''])
        for module in extra_modules:
            lines.append(f"- {module.get('title') or ''}: `{module.get('full_module_file') or ''}`")

    (ai / 'README.md').write_text('\n'.join(lines).rstrip('\n') + '\n', encoding='utf-8')
    return 'README.md'


def build(out: Path) -> dict:
    out = out.resolve()
    if not (out / 'pages').is_dir() and not (out / 'videos_manifest.json').is_file():
        raise RuntimeError(f'No se encontraron páginas ni videos en {out}')
    path_id = path_id_for(out)
    corpus = []
    page_count = 0
    for meta_path in sorted((out / 'pages').glob('*/metadata.json')):
        meta = read_json(meta_path, {})
        if not isinstance(meta, dict) or not meta.get('url'):
            continue
        source_file = meta_path.parent / 'content.md'
        if not source_file.is_file():
            continue
        raw = redact_signed_urls(source_file.read_text(encoding='utf-8')).strip()
        if not raw:
            continue
        page_count += 1
        for index, chunk in enumerate(split_paragraphs(raw), 1):
            corpus.append({'id': sha(f'{path_id}|{meta["url"]}|{index}|{chunk}'),
                           'path_id': path_id, 'kind': 'page',
                           'source_scope': 'path_content' if is_skills_host(urlparse(meta['url']).hostname) else 'reference_external',
                           'title': meta.get('title') or meta['url'],
                           'source_url': meta['url'], 'source_file': safe_relative(source_file, out),
                           'chunk_number': index, 'text': chunk,
                           'provenance': 'extracted_page', 'ai_verified': False})

    video_count = 0
    hq_video_count = 0
    fallback_original_count = 0
    fallback_video_ids = []
    videos = read_json(out / 'videos_manifest.json', [])
    for entry in videos if isinstance(videos, list) else []:
        video_id = entry.get('id', '')
        if not re.fullmatch(r'[A-Za-z0-9_-]{11}', str(video_id)):
            continue
        folder = out / 'videos' / video_id
        enhanced = folder / 'transcript_hq.json'
        transcript = read_json(enhanced, {})
        chunks = video_chunks(transcript)
        if (chunks and transcript.get('model') == 'large-v3' and
                (folder / 'transcript_hq.txt').is_file() and
                (folder / 'transcript_hq.txt').stat().st_size > 3):
            source_file = enhanced
        else:
            source_file = folder / 'transcript.json'
            transcript = read_json(source_file, {})
            chunks = video_chunks(transcript)
            if not chunks:
                continue
        video_count += 1
        if source_file == enhanced:
            hq_video_count += 1
        else:
            fallback_original_count += 1
            fallback_video_ids.append(video_id)
        original_url = entry.get('url') or f'https://www.youtube.com/watch?v={video_id}'
        source_pages = entry.get('sources') or []
        frames = frames_for(folder, out)
        for index, span in enumerate(chunks, 1):
            start, end = span[0]['start'], span[-1]['end']
            text = ' '.join(s['text'] for s in span)
            timed_url = original_url + ('&' if '?' in original_url else '?') + f't={int(start)}s'
            corpus.append({'id': sha(f'{path_id}|{video_id}|{index}|{text}'),
                           'path_id': path_id, 'kind': 'video_transcript',
                           'title': f'Video {video_id}', 'video_id': video_id,
                           'source_url': original_url, 'timestamp_url': timed_url,
                           'source_pages': source_pages, 'source_file': safe_relative(source_file, out),
                           'start_seconds': round(start, 2), 'end_seconds': round(end, 2),
                           'language': transcript.get('language'),
                           'model': transcript.get('model'),
                           'provenance': 'whisper_hq' if source_file == enhanced else 'original_transcript',
                           'frame_files_sample': frames, 'chunk_number': index,
                           'text': text, 'ai_verified': False})

    # Extra resources are an explicit, separately-audited layer. Never present a
    # quiz landing page or incomplete iframe as fully extracted teaching text.
    resource_manifest = read_json(out / 'resources_manifest.json', {})
    resource_count = 0
    for url, resource in sorted(resource_manifest.items()):
        if not isinstance(resource, dict):
            continue
        kind = resource.get('kind', '')
        file_path = resource.get('content_file') or resource.get('text_file')
        if kind not in ('quiz', 'html_bundle', 'document') or not file_path:
            continue
        actual = out / file_path
        try:
            # A manifest may refer to an interrupted/invalid resource; don't
            # treat it as evidence unless the file still exists inside out.
            if not actual.resolve().is_relative_to(out) or not actual.is_file():
                continue
            text = redact_signed_urls(actual.read_text(encoding='utf-8'))
        except (OSError, UnicodeError):
            continue
        for index, chunk in enumerate(split_paragraphs(text), 1):
            corpus.append({'id': sha(f'{path_id}|resource|{url}|{index}|{chunk}'),
                           'path_id': path_id, 'kind': 'recovered_' + kind,
                           'resource_status': resource.get('status', 'unknown'),
                           'source_scope': 'path_content',
                           'title': f'{kind}: {urlparse(url).path.rsplit("/", 1)[-1]}',
                           'source_url': url, 'source_file': file_path,
                           'chunk_number': index, 'text': chunk,
                           'provenance': 'recovered_local_resource', 'ai_verified': False})
            resource_count += 1

    # Deep Rise observations are a separate, partial provenance layer. Preserve
    # the original extraction and its source links; never label this complete.
    deep_manifest = read_json(out / 'rise_deep_manifest.json', {})
    deep_chunks = 0
    for url, evidence in sorted(deep_manifest.items() if isinstance(deep_manifest, dict) else []):
        if not isinstance(evidence, dict):
            continue
        rel = evidence.get('content_file')
        if not isinstance(rel, str) or not rel:
            continue
        actual = (out / rel).resolve()
        if not actual.is_relative_to(out) or not actual.is_file() or actual.suffix != '.md':
            continue
        content = redact_signed_urls(actual.read_text(encoding='utf-8', errors='replace')).strip()
        if not content:
            continue
        kind = 'rise_deep_observation' if evidence.get('kind') != 'quiz' else 'quiz_visible_preview'
        for index, chunk in enumerate(split_paragraphs(content), 1):
            corpus.append({'id': sha(f'{path_id}|deep|{url}|{index}|{chunk}'),
                           'path_id': path_id, 'kind': kind,
                           'source_scope': 'path_content',
                           'title': f'Observación: {urlparse(url).path.rsplit("/", 1)[-1]}',
                           'source_url': url, 'source_file': safe_relative(actual, out),
                           'chunk_number': index, 'text': chunk,
                           'resource_status': 'partial', 'verified_full_coverage': False,
                           'provenance': 'visible_rise_state_not_full_coverage',
                           'ai_verified': False})
            deep_chunks += 1

    # Mark rather than delete cross-URL duplicate text: a learner or auditing
    # tool may need both source URLs even when content is identical.
    duplicate_first = {}
    duplicate_count = 0
    for chunk in corpus:
        if chunk.get('kind') not in ('page', 'recovered_html_bundle', 'recovered_quiz', 'recovered_document',
                                    'rise_deep_observation', 'quiz_visible_preview'):
            continue
        normalized = re.sub(r'\s+', ' ', chunk.get('text', '')).strip()
        if len(normalized) < 50:
            continue
        fingerprint = sha(normalized)
        if fingerprint in duplicate_first:
            chunk['duplicate_of'] = duplicate_first[fingerprint]
            duplicate_count += 1
        else:
            duplicate_first[fingerprint] = chunk['id']

    curriculum = build_curriculum(out, path_id)
    for item in corpus:
        info = classify_chunk(item, curriculum, path_id)
        item.update({
            'module_order': info['module_order'],
            'module_id': info['module_id'],
            'module_title': info['module_title'],
            'submodule_order': info['submodule_order'],
            'submodule_id': info['submodule_id'],
            'submodule_kind': info['submodule_kind'],
            'submodule_title': info['submodule_title'],
            'hierarchy_file': info['hierarchy_file'],
            '_module_dir': info['module_dir'],
            '_submodule_file': info['submodule_file'],
        })

    corpus.sort(key=lambda c: (
        c['module_order'],
        c['submodule_order'],
        c.get('source_url', ''),
        KIND_PRIORITY.get(c.get('kind', ''), 99),
        int(c.get('chunk_number') or 0),
    ))

    ai = out / 'ai_library'
    ai.mkdir(parents=True, exist_ok=True)
    hierarchy_stats = write_hierarchical_library(ai, path_id, curriculum, corpus)

    descriptions: dict[str, str] = {}
    for source in (
        read_json(out / 'initial_catalog.json', {}),
        read_json(out / 'pages' / f'paths__{path_id}' / 'metadata.json', {}),
    ):
        if not isinstance(source, dict):
            continue
        for act in source.get('activities', []) or []:
            if not isinstance(act, dict) or not act.get('url'):
                continue
            route = _parse_skills_route(act['url'])
            if not route or route['kind'] != 'course_overview':
                continue
            key = f"course_templates_{route['course_id']}"
            if descriptions.get(key):
                continue
            descriptions[key] = act.get('description') or ''
    hierarchy_data = read_json(ai / 'by_path' / f'path_{path_id}' / 'hierarchy.json', {})
    write_study_readme(ai, hierarchy_data, descriptions)

    for item in corpus:
        item.pop('_module_dir', None)
        item.pop('_submodule_file', None)

    index_jsonl = ai / 'study_corpus.jsonl'
    index_jsonl.write_text(''.join(json.dumps(item, ensure_ascii=False) + '\n' for item in corpus),
                           encoding='utf-8')
    md_lines = ['# Google Skills - biblioteca de estudio verificable', '',
                f'Ruta: `{path_id}`',
                'Contenido extraído automáticamente; cotejar cifras, términos y respuestas con la fuente original.',
                'Usa los enlaces y segundos indicados para comprobar cada afirmación.', '']
    for item in corpus:
        md_lines.append(f"## {item['kind']} | {item['title']}")
        md_lines.append(f"Módulo: {item['module_title']} | Submódulo: {item['submodule_title']}")
        md_lines.append(f"Fuente: {item['source_url']}")
        if 'timestamp_url' in item:
            md_lines.append(f"Tiempo: {item['start_seconds']}–{item['end_seconds']} s | {item['timestamp_url']}")
        md_lines.append(f"Identificador: `{item['id']}` | Calidad: {item['provenance']}")
        md_lines.extend(['', item['text'], ''])
    (ai / 'study_corpus.md').write_text('\n'.join(md_lines) + '\n', encoding='utf-8')
    stats = {'path_id': path_id, 'pages_with_text': page_count, 'videos_with_transcript': video_count,
             'videos_in_manifest': len(videos) if isinstance(videos, list) else 0,
             'hq_videos': hq_video_count,
             'fallback_original_videos': fallback_original_count,
             'fallback_original_video_ids': fallback_video_ids,
             'hq_status': 'complete' if hq_video_count == len(videos) and videos else 'partial',
             'chunks': len(corpus), 'exact_duplicate_text_chunks': duplicate_count,
             'recovered_resource_chunks': resource_count,
             'rise_deep_observation_chunks': deep_chunks,
             'rise_deep_coverage': read_json(out / 'rise_deep_coverage_report.json', {}),
             'resource_coverage': read_json(out / 'resource_coverage_report.json', {}).get('resource_totals', {}),
             'hq_video_chunks': sum(c['provenance']=='whisper_hq' for c in corpus),
             'hierarchy_index': hierarchy_stats['hierarchy_index'],
             'hierarchy_json': hierarchy_stats['hierarchy_json'],
             'modules_count': hierarchy_stats['modules_count'],
             'submodule_files_count': hierarchy_stats['submodule_files_count'],
             'note': 'La calidad de ASR no se valida automáticamente. Conservar referencias al material original.'}
    (ai / 'index.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding='utf-8')
    (ai / 'INSTRUCCIONES_IA.md').write_text(f'''# Guía paso a paso para alimentar una IA (archivo por archivo)

Esta biblioteca está organizada en `by_path/path_{path_id}/` siguiendo el orden del temario oficial:

- `by_path/path_{path_id}/INDEX.md`: mapa completo de módulos y submódulos.
- `by_path/path_{path_id}/<NN_modulo>/00_FULL_MODULE.md`: archivo único por módulo completo (ideal cuando la IA limita la cantidad de adjuntos o quieres procesar un curso entero en 1 turno).
- `by_path/path_{path_id}/<NN_modulo>/<NN_submodulo>.md`: archivo individual por lección, video, laboratorio o quiz (ideal para cargar uno por uno sin saturar la ventana de contexto).
- `study_corpus.md` / `study_corpus.jsonl`: corpus plano completo (útil solo para herramientas RAG o chats con contexto muy grande).

## Flujo recomendado para alimentar archivos uno en uno

Sigue este orden dentro de una misma conversación con tu IA (ChatGPT, Claude, Gemini, NotebookLM):

1. **Paso 1 (Mapa inicial):** Adjunta `by_path/path_{path_id}/INDEX.md` y dile a la IA cuál es el objetivo final (por ejemplo, estudiar el path o crear una presentación por módulos). Pídele que confirme el plan y espere los archivos siguientes sin inventar contenido.
2. **Paso 2 (Carga secuencial):**
   - **Opción A (por módulo):** Sube `00_FULL_MODULE.md` de un módulo a la vez (`01_...`, luego `02_...`, etc.).
   - **Opción B (por submódulo, archivo por archivo):** Sube los `.md` individuales de ese módulo en orden (`01_...`, `02_...`).
3. **Paso 3 (Memoria acumulada entre archivos):** Después de cada archivo, pide a la IA que genere un resumen breve acumulado con conceptos clave, servicios de Google Cloud y citas (`URL` y `&t=Xs` para videos). Así no pierdes precisión cuando el chat crece.
4. **Paso 4 (Entregable final):** Una vez procesados los archivos del módulo (o todos los módulos), pide la presentación, guía o banco de preguntas usando únicamente los resúmenes verificados y los archivos adjuntos.

## Plantilla 1: Iniciar el chat con `INDEX.md`

```text
Te adjunto el índice oficial del path (`INDEX.md`). Vamos a procesar el material archivo por archivo en orden.
Reglas estrictas:
1. Usa exclusivamente la información de los archivos que te vaya adjuntando.
2. Cita siempre la URL fuente y, en videos, el minuto/segundo exacto (`&t=Xs`).
3. Si algo no aparece en los archivos entregados todavía, indícalo como "no cubierto aún".
4. Explica en español, conservando los nombres oficiales de servicios y conceptos de Google Cloud en inglés.
Confirma que entendiste estas reglas y espera el primer módulo o submódulo.
```

## Plantilla 2: Cargar cada archivo uno en uno

```text
Te adjunto el siguiente archivo del temario: [NOMBRE DEL ARCHIVO].
Extrae y organiza:
1. Resumen estructurado de conceptos clave y arquitectura en Google Cloud.
2. Servicios, comandos, límites o casos de uso mencionados literalmente.
3. Citas verificables (URL exacta y `&t=Xs` si es video).
4. Actualiza la "Memoria acumulada del módulo" en máximo 10 viñetas para usarla en el siguiente archivo.
```

## Plantilla 3: Generar presentaciones (guion de diapositivas)

Úsala al terminar un submódulo, un `00_FULL_MODULE.md` o varios módulos:

```text
Con base exclusiva en los archivos cargados hasta ahora, genera una presentación de [N] diapositivas sobre [NOMBRE DEL MÓDULO].
Para cada diapositiva entrega:
- Título claro y objetivo de aprendizaje.
- 3 a 5 viñetas concisas (sin texto de relleno).
- Diagrama sugerido (en formato Mermaid o esquema visual simple) si aplica arquitectura o flujo.
- Notas del orador en español (2 a 4 oraciones claras, manteniendo términos técnicos en inglés).
- Fuentes exactas al pie de la diapositiva (URL y `&t=Xs` para videos).
Al final, agrega 3 preguntas tipo certificación Professional Data Engineer con la respuesta correcta y explicación basada en el material.
```

## Plantilla 4: Tutoría y repaso de certificación

```text
Eres mi tutor para Google Cloud Professional Data Engineer. Responde usando exclusivamente el material adjunto.
Distingue información literal, interpretación y dudas. No inventes citas ni estadísticas.
Prepara preguntas de opción múltiple de dificultad de examen explicando cada alternativa y citando URL y segundo del video.
```

## Advertencias de precisión

- Las transcripciones automáticas (`transcript.json` o `transcript_hq.json`) pueden contener errores de reconocimiento de nombres propios o comandos.
- Los archivos marcados `partial` o `verified_full_coverage: false` indican que la plataforma no expuso todo el contenido sin iniciar una evaluación o laboratorio.
- Antes de compartir o publicar presentaciones derivadas, verifica cifras, cuotas y arquitectura contra la fuente oficial enlazada.
''', encoding='utf-8')
    # The compact IA ZIP remains textual by design. Its index now states
    # clearly which original PDF/visual binaries require the complete archive.
    resource_index = []
    for url, resource in sorted(resource_manifest.items()):
        if not isinstance(resource, dict):
            continue
        resource_index.append({'source_url': url, 'kind': resource.get('kind'),
                               'status': resource.get('status'),
                               'file': resource.get('file'),
                               'content_file': resource.get('content_file'),
                               'text_file': resource.get('text_file'),
                               'sha256': resource.get('sha256'),
                               'reason': resource.get('reason')})
    (ai / 'resource_index.json').write_text(json.dumps(resource_index, ensure_ascii=False, indent=2), encoding='utf-8')
    package = ai / f'study_pack_path_{path_id}.zip'
    contents = (
        'study_corpus.jsonl',
        'study_corpus.md',
        'index.json',
        'INSTRUCCIONES_IA.md',
        'README.md',
        'resource_index.json',
        *hierarchy_stats['archive_files'],
    )
    # On Windows, Explorer, antivirus and cloud-sync tools can temporarily lock
    # an existing ZIP. Never open that ZIP with mode="w" or destroy a good pack.
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(prefix=f'.study_pack_{path_id}_',
                                         suffix='.zip.tmp', dir=ai, delete=False) as f:
            temp_name = Path(f.name)
        with zipfile.ZipFile(temp_name, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            for name in contents:
                z.write(ai / name, name)
        # Reject accidentally empty or truncated packages before publishing.
        with zipfile.ZipFile(temp_name) as z:
            if z.testzip() is not None or set(z.namelist()) != set(contents):
                raise RuntimeError('El ZIP para IA no superó la comprobación de integridad')
        try:
            os.replace(temp_name, package)
            destination = package
            reason = 'updated'
        except PermissionError:
            # In-use ZIP cannot be replaced on Windows. Publish this result
            # under a unique name instead of reporting a false success.
            stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
            destination = ai / f'study_pack_path_{path_id}_new_{stamp}.zip'
            os.replace(temp_name, destination)
            reason = 'original_zip_locked_new_copy_created'
        stats['ai_pack_path'] = str(destination)
        stats['ai_pack_status'] = reason
        (ai / 'latest_pack.json').write_text(json.dumps({
            'path_id': path_id, 'file': destination.name, 'status': reason,
            'note': 'This is the current verified archive; older study_pack ZIPs may be stale.'
        }, ensure_ascii=False, indent=2), encoding='utf-8')
    finally:
        if temp_name is not None:
            temp_name.unlink(missing_ok=True)
    return stats


def combine(root: Path, legacy: Path | None = None) -> dict:
    root = root.resolve()
    paths = sorted(root.glob('*path_*/ai_library/study_corpus.jsonl'))
    if legacy and (legacy / 'ai_library' / 'study_corpus.jsonl').is_file():
        paths.insert(0, (legacy / 'ai_library' / 'study_corpus.jsonl').resolve())
    if not paths:
        raise RuntimeError('No hay bibliotecas path_*/ai_library bajo ' + str(root))
    dest = root / 'combined_ai_library'
    dest.mkdir(parents=True, exist_ok=True)
    seen = set()
    n = 0
    with (dest / 'study_corpus.jsonl').open('w', encoding='utf-8') as target:
        for source in paths:
            for line in source.read_text(encoding='utf-8').splitlines():
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if obj.get('id') in seen:
                    continue
                seen.add(obj.get('id'))
                target.write(json.dumps(obj, ensure_ascii=False) + '\n')
                n += 1
    stats = {'paths': len(paths), 'chunks': n, 'source_libraries': [str(x.parent) for x in paths]}
    (dest / 'index.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding='utf-8')
    return stats


def main():
    parser = argparse.ArgumentParser(description='Convertir exportaciones locales a biblioteca para IA')
    parser.add_argument('--out', type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument('--combine', type=Path)
    parser.add_argument('--legacy-out', type=Path, help='Opcional: incluir una exportación que está fuera de la carpeta combinada')
    args = parser.parse_args()
    try:
        stats = combine(args.combine, args.legacy_out) if args.combine else build(args.out)
    except RuntimeError as exc:
        parser.error(str(exc))
    print(json.dumps(stats, ensure_ascii=False, indent=2), flush=True)


if __name__ == '__main__':
    main()
