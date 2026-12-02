#!/usr/bin/env python3
"""mindful7777 · Link-Vorschau für X (Twitter) und andere Netzwerke

Ergänzt auf allen öffentlichen Seiten die Angaben, die X für die große Bild-Vorschau braucht:

    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" …>        aus og:title, sonst <title>
    <meta name="twitter:description" …>  aus og:description, sonst meta description
    <meta name="twitter:image:alt" …>    Alt-Text des og:image aus assets/bilder.json (DE oder EN je nach <html lang>)
    <meta property="og:image:alt" …>     dasselbe für Facebook, LinkedIn, WhatsApp

    python3 scripts/social_meta.py          # einsetzen (idempotent, vorhandene Werte bleiben)
    python3 scripts/social_meta.py --check  # nur prüfen (Exit 1 bei Lücken)

Das Bild selbst kommt aus og:image (1200 × 630). X liest og:image mit, deshalb kein twitter:image.
Kein twitter:site, solange der X-Account nicht feststeht (dann SITE unten eintragen).
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons_einsetzen import ROOT, public_pages  # noqa: E402

SITE = ''  # z. B. '@mindful7777', sobald der X-Account feststeht
BASE = 'https://intelligentresponder-max.github.io/mindful7777/'
MANIFEST = json.load(open(os.path.join(ROOT, 'assets', 'bilder.json'), encoding='utf-8'))
ALT = {b['datei']: b for b in MANIFEST['bilder'] if b.get('datei')}


def meta(s, attr, key):
    m = re.search(r'<meta\b[^>]*\b' + attr + r'=["\']' + re.escape(key) + r'["\'][^>]*>', s, re.I)
    if not m:
        return None
    c = re.search(r'\bcontent=(["\'])(.*?)\1', m.group(0), re.S)
    return html.unescape(c.group(2)) if c else ''


def wanted(s):
    lang = (re.search(r'<html[^>]*\blang=["\']([a-z]+)', s, re.I) or [None, 'de'])[1].lower()
    title = meta(s, 'property', 'og:title') or html.unescape(
        re.sub(r'\s+', ' ', (re.search(r'<title[^>]*>(.*?)</title>', s, re.S | re.I) or [None, ''])[1]).strip())
    desc = meta(s, 'property', 'og:description') or meta(s, 'name', 'description') or ''
    img = meta(s, 'property', 'og:image') or ''
    b = ALT.get(img[len(BASE):] if img.startswith(BASE) else img)
    alt = (b.get('alt_en') if lang == 'en' else b.get('alt_de')) if b else ''
    out = [('name', 'twitter:card', 'summary_large_image')]
    if SITE:
        out.append(('name', 'twitter:site', SITE))
    if title:
        out.append(('name', 'twitter:title', title))
    if desc:
        out.append(('name', 'twitter:description', desc))
    if alt:
        out += [('name', 'twitter:image:alt', alt), ('property', 'og:image:alt', alt)]
    return out


def main():
    check = '--check' in sys.argv
    fehlt, n_add, n_pages = [], 0, 0
    for page in public_pages():
        p = os.path.join(ROOT, page)
        s = open(p, encoding='utf-8').read()
        add = [(a, k, v) for a, k, v in wanted(s) if meta(s, a, k) is None]
        if not add:
            continue
        if check:
            fehlt.append(f'{page}: fehlt {", ".join(k for _, k, _ in add)}')
            continue
        m = re.search(r'([ \t]*)<meta\b[^>]*property=["\']og:image["\'][^>]*>[ \t]*\n?', s, re.I)
        ind = m.group(1) if m else ''
        tags = ''.join(f'{ind}<meta {a}="{k}" content="{html.escape(v, quote=True)}">\n' for a, k, v in add)
        if m:
            s = s[:m.end()] + tags + s[m.end():]
        else:
            j = s.lower().find('</head>')
            s = s[:j] + tags + s[j:]
        open(p, 'w', encoding='utf-8').write(s)
        n_add += len(add)
        n_pages += 1
    if check:
        for f in fehlt:
            print('--', f)
        print(f'{len(fehlt)} Seiten mit fehlenden Social-Angaben')
        return 1 if fehlt else 0
    print(f'{n_add} Angaben auf {n_pages} Seiten ergänzt')
    return 0


if __name__ == '__main__':
    sys.exit(main())
