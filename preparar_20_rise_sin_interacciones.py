"""Export only existing Rise lesson evidence for independent static-page audit.

No browser, no cookies, no credentials, no hidden content and no writes to the
original export. The zip contains the *already saved* lesson evidence and text.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import zipfile
from pathlib import Path

PAGE_RE = re.compile(r'https://www\.skills\.google/paths/16/course_templates/(\d+)/(documents|html_bundles)/(\d+)\Z')


def collect(out: Path, target: Path) -> list[dict]:
    out = out.resolve()
    entries = json.loads((out / 'rise_deep_manifest.json').read_text(encoding='utf-8'))
    selected = []
    with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for url, item in sorted(entries.items()):
            match = PAGE_RE.fullmatch(url)
            if not match or item.get('kind') not in ('document', 'html_bundle'):
                continue
            if not item.get('lesson_mapping_verified') or int(item.get('controls_activated') or 0) != 0:
                continue
            course, kind, item_id = match.groups()
            slug = f'paths__16__course_templates__{course}__{kind}__{item_id}'
            expected = Path('pages') / slug / 'rise_deep'
            proof_rel = expected / 'lesson_blocks.json'
            if item.get('evidence_file', '').replace('\\', '/') != proof_rel.as_posix():
                continue
            proof = out / proof_rel
            if not proof.is_file() or not proof.resolve().is_relative_to(out):
                continue
            data = json.loads(proof.read_text(encoding='utf-8'))
            if data.get('source_url') != url:
                continue
            for filename in ('lesson_blocks.json', 'lesson_content.md'):
                source = out / expected / filename
                if source.is_file() and source.resolve().is_relative_to(out):
                    archive.write(source, f'lecciones/{slug}/{filename}')
            selected.append({'url':url,'title':data.get('lesson_title') or '',
                             'blocks':len(data.get('blocks', [])),
                             'controls_detected':data.get('controls_detected', 0),
                             'controls_safe':data.get('controls_safe', 0),
                             'zero_text_blocks':sum(b.get('visible_initial_text_characters') == 0
                                                    for b in data.get('blocks', [])),
                             'images_failed':data.get('images_failed', 0)})
        csvbuf = io.StringIO()
        fields=['url','title','blocks','controls_detected','controls_safe','zero_text_blocks','images_failed']
        writer = csv.DictWriter(csvbuf, fieldnames=fields)
        writer.writeheader(); writer.writerows(selected)
        archive.writestr('indice_20_lecciones.csv', csvbuf.getvalue())
        archive.writestr('INSTRUCCIONES.txt',
            'Archivos ya guardados de lecciones con cero controles activados.\n'
            'No contiene cookies ni perfiles de navegador. No demuestra que sean estaticas.\n')
    return selected


def main():
    ap=argparse.ArgumentParser(description='ZIP de evidencia Rise con cero controles activados')
    ap.add_argument('--out', type=Path, default=Path('export_pde'))
    ap.add_argument('--zip', type=Path, default=Path('RISE_PATH16_20_LECCIONES_SIN_INTERACCIONES.zip'))
    args=ap.parse_args()
    found=collect(args.out, args.zip)
    print(f'[LISTO] {len(found)} lecciones con cero controles activados en {args.zip}')
    if len(found)!=20:
        print('[AVISO] El recuento difiere de 20; comprueba si el manifiesto cambió.')

if __name__=='__main__':
    main()
