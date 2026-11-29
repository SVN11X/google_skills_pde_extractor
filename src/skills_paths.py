"""Shared rules for Google Skills learning-path URLs and the certifications registry.

Both Google Skills (www.skills.google) and Google Skills for Partners
(partner.skills.google) use the same /paths/<id> layout. Every export lives
under one parent folder, certifications/, with one subfolder per certification
so exports never mix.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlparse

ALLOWED_SKILLS_HOSTS = frozenset({'www.skills.google', 'partner.skills.google'})
DEFAULT_HOST = 'www.skills.google'
REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = REPO_ROOT / 'config' / 'certifications.json'
DEFAULT_PATHS_TXT = REPO_ROOT / 'config' / 'paths.txt'
LEGACY_PDE_URL = 'https://www.skills.google/paths/16'
EXPORTS_DIR = Path('certifications')
DEFAULT_OUT_DIR = EXPORTS_DIR / 'pde_path_16'
SLUG_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{0,31}$')


def is_skills_host(host: str | None) -> bool:
    """True when the host is a supported Google Skills site."""
    return host in ALLOWED_SKILLS_HOSTS


def is_skills_netloc(netloc: str | None) -> bool:
    """Stricter than is_skills_host: rejects explicit ports and user info."""
    return netloc in ALLOWED_SKILLS_HOSTS


def parse_path_url(value: str) -> tuple[str, str, str]:
    """Return (host, path_id, canonical_url) for a path URL or a bare numeric id."""
    text = str(value or '').strip()
    if not text or text.startswith('#'):
        raise ValueError('vacío')
    if text.isdecimal():
        return DEFAULT_HOST, text, f'https://{DEFAULT_HOST}/paths/{text}'
    url = urlparse(text)
    if url.scheme != 'https' or not is_skills_netloc(url.netloc):
        raise ValueError('Solo admite https://www.skills.google/paths/NUMERO o https://partner.skills.google/paths/NUMERO')
    match = re.fullmatch(r'/paths/(\d+)/?', url.path)
    if not match or url.query or url.fragment:
        raise ValueError('URL de ruta inválida; formato esperado: /paths/NUMERO')
    path_id = match.group(1)
    return url.hostname, path_id, f'https://{url.hostname}/paths/{path_id}'


def default_out_dir(path_url: str, slug: str | None = None) -> Path:
    """Pick an isolated output folder so two certifications never share files."""
    _, path_id, canonical = parse_path_url(path_url)
    if not slug and canonical == LEGACY_PDE_URL:
        slug = 'pde'
    return EXPORTS_DIR / (f'{slug}_path_{path_id}' if slug else f'path_{path_id}')


def _read_registry(registry_path: Path) -> dict:
    if not registry_path.is_file():
        return {'certifications': []}
    data = json.loads(registry_path.read_text(encoding='utf-8'))
    if not isinstance(data, dict) or not isinstance(data.get('certifications'), list):
        raise ValueError(f'Registro inválido: {registry_path}')
    return data


def load_certifications(registry_path: Path = DEFAULT_REGISTRY) -> list[dict]:
    """List every registered certification in registry order."""
    return list(_read_registry(Path(registry_path))['certifications'])


def get_certification(slug: str, registry_path: Path = DEFAULT_REGISTRY) -> dict:
    """Find one certification by slug, ignoring case."""
    wanted = str(slug or '').strip().lower()
    for cert in load_certifications(registry_path):
        if str(cert.get('slug', '')).lower() == wanted:
            return cert
    raise KeyError(f'Certificación no registrada: {slug}')


def find_certification_by_url(path_url: str, registry_path: Path = DEFAULT_REGISTRY) -> dict | None:
    """Return the registered certification for a path URL, if any."""
    try:
        _, _, canonical = parse_path_url(path_url)
    except ValueError:
        return None
    for cert in load_certifications(registry_path):
        try:
            if parse_path_url(cert.get('path_url', ''))[2] == canonical:
                return cert
        except ValueError:
            continue
    return None


def add_certification(slug: str, name: str, path_url: str, out_dir: str | None = None,
                      registry_path: Path = DEFAULT_REGISTRY,
                      paths_txt: Path | None = DEFAULT_PATHS_TXT) -> dict:
    """Register or update a certification and list its URL in paths.txt."""
    slug = str(slug or '').strip().lower()
    if not SLUG_RE.fullmatch(slug):
        raise ValueError('slug inválido: usa minúsculas, números, - o _ (máximo 32)')
    name = str(name or '').strip()
    if not name:
        raise ValueError('name es obligatorio')
    _, _, canonical = parse_path_url(path_url)
    entry = {
        'slug': slug,
        'name': name,
        'path_url': canonical,
        'out_dir': (out_dir or default_out_dir(canonical, slug).as_posix()).replace('\\', '/'),
    }
    registry_path = Path(registry_path)
    data = _read_registry(registry_path)
    certs = [c for c in data['certifications'] if str(c.get('slug', '')).lower() != slug]
    certs.append(entry)
    data['certifications'] = certs
    registry_path.parent.mkdir(parents=True, exist_ok=True)
    registry_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    if paths_txt is not None:
        paths_txt = Path(paths_txt)
        existing = paths_txt.read_text(encoding='utf-8-sig').splitlines() if paths_txt.is_file() else []
        known = set()
        for line in existing:
            try:
                known.add(parse_path_url(line)[2])
            except ValueError:
                continue
        if canonical not in known:
            text = '\n'.join(existing).rstrip('\n')
            paths_txt.write_text((text + '\n' if text else '') + canonical + '\n', encoding='utf-8')
    return entry
