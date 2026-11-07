"""Small, offline-safe validation for public Google Skills SVG assets.

SVG is XML, not a raster image. Preserve the original byte stream only when it
is an inert SVG graphic without XML entities, scripts or external references.
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET

_SVG_ROOT = '{http://www.w3.org/2000/svg}svg'
_DANGEROUS = {'script', 'foreignobject', 'iframe', 'object', 'embed'}


def is_safe_svg_document(raw: bytes) -> bool:
    if not isinstance(raw, bytes) or not raw or len(raw) > 4 * 1024 * 1024:
        return False
    lowered = raw.lower()
    if b'<!doctype' in lowered or b'<!entity' in lowered or b'javascript:' in lowered or b'@import' in lowered:
        return False
    try:
        root = ET.fromstring(raw)
    except (ET.ParseError, TypeError, ValueError):
        return False
    if root.tag not in (_SVG_ROOT, 'svg'):
        return False
    for element in root.iter():
        tag = element.tag.rsplit('}', 1)[-1].lower() if isinstance(element.tag, str) else ''
        if tag in _DANGEROUS:
            return False
        if tag == 'style' and element.text:
            style = element.text.lower()
            if re.search(r'url\s*\(\s*[\'\"]?\s*(?:https?:|//|data:)', style):
                return False
        for attr, value in element.attrib.items():
            name = attr.rsplit('}', 1)[-1].lower()
            val = str(value).strip().lower()
            if name.startswith('on') or 'javascript:' in val:
                return False
            if name in ('href', 'src') and val and not val.startswith('#'):
                # Referenced remote resources, including data: URLs, would make
                # the asset non-self-contained or potentially active.
                return False
            if name == 'style' and re.search(r'url\s*\(\s*[\'\"]?\s*(?:https?:|//|data:)', val):
                return False
    return True
