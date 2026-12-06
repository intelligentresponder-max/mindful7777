#!/usr/bin/env python3
"""mindful7777 · Icons an Überschriften

Dauerregel: Jede Überschrift (h1–h3) auf einer öffentlichen Seite bekommt ein Icon,
das zeigt, worum es im Abschnitt geht. Gleiches Thema = immer dasselbe Icon.

    python3 scripts/icons_einsetzen.py            # Icons einsetzen (idempotent)
    python3 scripts/icons_einsetzen.py --check    # nur prüfen, nichts schreiben (Exit 1 bei Lücken)
    python3 scripts/icons_einsetzen.py --liste    # zeigt je Überschrift das gewählte Icon
    python3 scripts/icons_einsetzen.py --icons-aus PFAD/lucide-static/icons
                                                  # kopiert alle Icons aus dem Vokabular nach assets/icons/

Quellen:
  assets/icons/vokabular.json   Themen → Icon, Stichworte, Standard-Thema je Seite, Tabu-Liste
  assets/icons/<name>.svg       selbst gehostete Lucide-Icons (ISC, assets/icons/LICENSE-lucide.txt)

Umsetzung: Inline-SVG direkt vor dem Überschriftentext, aria-hidden + focusable=false
(die Überschrift trägt die Bedeutung, der Screenreader liest das Icon nicht vor).
Überschriften, deren Inhalt ein Script austauscht (data-i18n oder per id), bekommen einen
inneren <span>, auf den data-i18n bzw. die id umzieht, damit das Icon beim Sprachwechsel bleibt.
Ein Icon von Hand ändern: data-icon="..." am <svg class="m7-icon"> anpassen und den
SVG-Inhalt tauschen – oder das SVG löschen und das Script neu laufen lassen.
"""
import html
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON_DIR = os.path.join(ROOT, 'assets', 'icons')
VOKABULAR = json.load(open(os.path.join(ICON_DIR, 'vokabular.json'), encoding='utf-8'))

# Seiten ohne Icon-Pflicht (reine Rechtstexte)
AUSNAHMEN = {'impressum.html', 'impressum-en.html', 'datenschutz.html', 'datenschutz-en.html'}
# Ordner, die nicht öffentlich sind oder eigene Regeln haben
SKIP_DIRS = {'build', '.git', 'archiv', 'intern', 'sessions', 'tools', 'vip', 'h', 'agents', 'node_modules',
             'docs', 'content', 'outreach', 'stripe-api', 'knowledge', 'reports', 'bonus', 'buch'}
ARES = ('ares-transformation',)

CSS_ID = 'm7-icon-css'
CSS = ('.m7-icon{display:inline-block;width:1em;height:1em;vertical-align:-.125em;margin-right:.4em;'
       'flex:none;stroke:var(--m7-icon,#D4A574);fill:none;overflow:visible}'
       # width/height an <img> (gegen Springen beim Laden) dürfen das Bild nie verzerren:
       ':where(img[width][height]){height:auto}')
CSS_ARES = ':root{--m7-icon:#FF4D00}'


def public_pages():
    out = []
    for d, dirs, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        dirs[:] = [x for x in dirs if not (rel == '.' and x in SKIP_DIRS) and not x.startswith('.')]
        for f in fs:
            if not f.endswith('.html') or f.startswith(('google', 'ck_', '_')):
                continue
            p = os.path.normpath(os.path.join(rel, f)).replace(os.sep, '/')
            s = open(os.path.join(ROOT, p), encoding='utf-8', errors='ignore').read()
            if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', s, re.I):
                continue
            out.append(p)
    return sorted(out)


def masked(s):
    spans = [(m.start(), m.end()) for m in re.finditer(r'<(script|style|template)\b[^>]*>.*?</\1>', s, re.S | re.I)]
    b = re.search(r'<body\b', s, re.I)
    if b:
        spans.append((0, b.start()))
    return spans


def visible(x):
    x = re.sub(r'<svg\b.*?</svg>', ' ', x, flags=re.S | re.I)
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x))
    return re.sub(r'\s+', ' ', x).strip()


_RX = [(k, [re.compile(w) for w in v['stichworte']]) for k, v in VOKABULAR['themen'].items()]


def thema_fuer(text, page):
    t = re.sub(r'^[\d★.\s]+', '', text.lower())
    for k, rxs in _RX:
        if any(r.search(t) for r in rxs):
            return k
    seiten = VOKABULAR['seiten']
    return seiten.get(page, seiten['_standard'])


_svg_cache = {}


def svg(name):
    if name not in _svg_cache:
        p = os.path.join(ICON_DIR, name + '.svg')
        raw = open(p, encoding='utf-8').read()
        inner = re.search(r'<svg\b[^>]*>(.*)</svg>', raw, re.S).group(1)
        inner = re.sub(r'<!--.*?-->', '', inner, flags=re.S)
        inner = re.sub(r'\s*\n\s*', '', inner).strip()
        inner = re.sub(r'\s*/>', '/>', inner)
        _svg_cache[name] = (f'<svg class="m7-icon" data-icon="{name}" aria-hidden="true" focusable="false" '
                            f'xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
                            f'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                            f'stroke-linejoin="round">{inner}</svg>')
    return _svg_cache[name]


H_RX = re.compile(r'<(h[1-3])\b([^>]*)>(.*?)</\1>', re.S | re.I)


def process(page, write):
    p = os.path.join(ROOT, page)
    s = open(p, encoding='utf-8').read()
    orig = s
    scripts = ' '.join(re.findall(r'<script\b[^>]*>(.*?)</script>', s, re.S | re.I))
    rows = []
    out, last = [], 0
    spans = masked(s)
    for m in H_RX.finditer(s):
        if any(a <= m.start() < e for a, e in spans):
            continue
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        text = visible(inner)
        found = re.search(r'<svg\b[^>]*class="m7-icon"[^>]*data-icon="([^"]+)"', inner)
        if found:
            rows.append((tag, text, found.group(1), True))
            continue
        thema = thema_fuer(text, page)
        icon = VOKABULAR['themen'][thema]['icon']
        rows.append((tag, text, icon, False))
        # Inhalt, den ein Script austauscht, in einen eigenen span verlagern
        moved = []
        i18n = re.search(r'\sdata-i18n="[^"]*"', attrs)
        if i18n:
            moved.append(i18n.group(0).strip())
            attrs = attrs.replace(i18n.group(0), '')
        idm = re.search(r'\sid="([^"]+)"', attrs)
        if idm and re.search(r'[\'"#]' + re.escape(idm.group(1)) + r'[\'"]', scripts):
            moved.append(idm.group(0).strip())
            attrs = attrs.replace(idm.group(0), '')
        body = f'<span {" ".join(moved)}>{inner}</span>' if moved else inner
        out.append(s[last:m.start()])
        out.append(f'<{tag}{attrs}>{svg(icon)}{body}</{tag}>')
        last = m.end()
    out.append(s[last:])
    s = ''.join(out)
    if any(not r[3] for r in rows) or CSS_ID in s:
        css = CSS + (CSS_ARES if page.startswith(ARES) else '')
        block = f'<style id="{CSS_ID}">{css}</style>'
        if CSS_ID in s:
            s = re.sub(r'<style id="' + CSS_ID + r'">.*?</style>', block, s, flags=re.S)
        else:
            j = s.lower().find('</head>')
            s = s[:j] + block + '\n' + s[j:] if j != -1 else s
    if write and s != orig:
        open(p, 'w', encoding='utf-8').write(s)
    return rows


def copy_icons(src):
    names = {v['icon'] for v in VOKABULAR['themen'].values()} | set(VOKABULAR.get('zusatz', []))
    for n in sorted(names):
        shutil.copy(os.path.join(src, n + '.svg'), os.path.join(ICON_DIR, n + '.svg'))
    lic = os.path.join(os.path.dirname(os.path.normpath(src)), 'LICENSE')
    if os.path.exists(lic):
        shutil.copy(lic, os.path.join(ICON_DIR, 'LICENSE-lucide.txt'))
    print(f'{len(names)} Icons nach assets/icons/ kopiert')


def check_vokabular():
    probs = []
    tabu = set(VOKABULAR['tabu'])
    for k, v in VOKABULAR['themen'].items():
        if v['icon'] in tabu:
            probs.append(f'Tabu-Icon im Vokabular: {k} → {v["icon"]}')
        if not os.path.exists(os.path.join(ICON_DIR, v['icon'] + '.svg')):
            probs.append(f'Icon-Datei fehlt: assets/icons/{v["icon"]}.svg ({k})')
    return probs


def main():
    if '--icons-aus' in sys.argv:
        copy_icons(sys.argv[sys.argv.index('--icons-aus') + 1])
        return 0
    check = '--check' in sys.argv
    probs = check_vokabular()
    if probs:
        for x in probs:
            print('!!', x)
        return 1
    total = with_icon = 0
    missing, tabu_hits = [], []
    tabu = set(VOKABULAR['tabu'])
    pages = [p for p in public_pages() if p not in AUSNAHMEN]
    for page in pages:
        rows = process(page, write=not check)
        for tag, text, icon, had in rows:
            total += 1
            ok = had or not check
            with_icon += ok
            if not ok:
                missing.append(f'{page}: <{tag}> {text[:60]}')
            if icon in tabu:
                tabu_hits.append(f'{page}: <{tag}> {text[:60]} → {icon}')
            if '--liste' in sys.argv:
                print(f'{page:45} {tag} {icon:20} {text[:60]}')
    for x in tabu_hits:
        print('!! Tabu-Icon:', x)
    if check:
        for x in missing:
            print('-- ohne Icon:', x)
        print(f'{len(pages)} Seiten · {total} Überschriften · {with_icon} mit Icon · {len(missing)} ohne Icon'
              f' · Ausnahmen: {", ".join(sorted(AUSNAHMEN))}')
        return 1 if (missing or tabu_hits) else 0
    print(f'{len(pages)} Seiten · {total} Überschriften · alle mit Icon')
    return 1 if tabu_hits else 0


if __name__ == '__main__':
    sys.exit(main())
