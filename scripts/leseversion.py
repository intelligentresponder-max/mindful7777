#!/usr/bin/env python3
"""Leseversion des Buchs „Reset on Demand“ als eine HTML-Seite (zum Durchlesen und Teilen).

Liest die Kapitel aus docs/buch/manuskript/ (Reihenfolge wie scripts/buch_zusammenbauen.py),
setzt Icons (Lucide, Gold) vor jede Überschrift und die fertigen Buchbilder (buch/bilder/*.png)
an ihre Plätze. Kommentare im Manuskript (Herkunft, Entwurfsvermerke) erscheinen nicht.

    python3 scripts/leseversion.py            # → build/leseversion/index.html + img/
Braucht: pip install markdown --break-system-packages
"""
import html, json, os, re, shutil, sys
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from buch_zusammenbauen import ORDNUNG  # noqa: E402

MS = os.path.join(ROOT, 'docs', 'buch', 'manuskript')
OUT = os.path.join(ROOT, 'build', 'leseversion')
ICONS = os.path.join(ROOT, 'assets', 'icons')
BUCH_ICONS = os.path.join(ROOT, 'buch', 'icons')
BILDER = json.load(open(os.path.join(ROOT, 'assets', 'bilder.json'), encoding='utf-8'))['bilder']
BILD = {b['id']: b for b in BILDER}


def icon_svg(name):
    for d in (ICONS, BUCH_ICONS):
        p = os.path.join(d, name + '.svg')
        if os.path.exists(p):
            raw = open(p, encoding='utf-8').read()
            inner = re.search(r'<svg\b[^>]*>(.*)</svg>', raw, re.S).group(1)
            inner = re.sub(r'<!--.*?-->', '', inner, flags=re.S).strip()
            return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{inner}</svg>'
    return ''


def bild(id_, n):
    b = BILD.get(id_)
    png = os.path.join(ROOT, 'buch', 'bilder', id_ + '.png')
    if not b or not os.path.exists(png):
        return ''
    shutil.copy(png, os.path.join(OUT, 'img', id_ + '.png'))
    cap = b.get('bildunterschrift_de') or ''
    cap_html = f'<figcaption>{html.escape(cap)}</figcaption>' if cap else ''
    lazy = '' if n < 2 else ' loading="lazy"'
    return (f'<figure class="fig"><img src="img/{id_}.png" alt="{html.escape(b.get("alt_de", ""))}"'
            f' decoding="async"{lazy}>{cap_html}</figure>')


def kapitel(text, nr, zaehler):
    # Icons und Bilder als Platzhalter merken, alle übrigen Kommentare entfernen
    text = re.sub(r'<!--\s*icon:\s*([\w-]+)\s*-->\s*\n(#+ )', lambda m: f'{m.group(2)}@@ICON:{m.group(1)}@@ ', text)
    bilder = []

    def merk(m):
        bilder.append(m.group(1))
        return f'\n\n@@BILD{len(bilder) - 1}@@\n\n'
    text = re.sub(r'<!--\s*bild:\s*([\w-]+)\s*-->', merk, text)
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = re.sub(r'^- \[ \] ', '- ☐ ', text, flags=re.M)
    h = markdown.markdown(text, extensions=['tables', 'sane_lists'])
    h = re.sub(r'@@ICON:([\w-]+)@@ ', lambda m: icon_svg(m.group(1)), h)
    h = re.sub(r'<p>@@BILD(\d+)@@</p>', lambda m: bild(bilder[int(m.group(1))], next(zaehler)), h)
    h = h.replace('<table>', '<div class="scroll"><table>').replace('</table>', '</table></div>')
    titel = []

    def anker(m):
        titel.append(re.sub('<[^>]+>', '', re.sub(r'<svg.*?</svg>', '', m.group(1), flags=re.S)).strip())
        return f'<h1 id="k{nr}-{len(titel)}">{m.group(1)}</h1>'
    h = re.sub(r'<h1>(.*?)</h1>', anker, h, flags=re.S)
    return f'<section class="chap">{h}</section>', [(f'k{nr}-{i + 1}', t) for i, t in enumerate(titel)]


CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leseversion.css'), encoding='utf-8').read()


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'img'))
    import itertools
    zaehler = itertools.count()
    teile, toc = [], []
    for i, f in enumerate(ORDNUNG):
        body, titel = kapitel(open(os.path.join(MS, f), encoding='utf-8').read(), i, zaehler)
        teile.append(body)
        for anker, t in titel:
            cls = ' class="teil"' if t.startswith('Teil ') else ''
            toc.append(f'<li{cls}><a href="#{anker}">{html.escape(t)}</a></li>')
    worte = sum(len(re.sub(r'<!--.*?-->', '', open(os.path.join(MS, f), encoding='utf-8').read(), flags=re.S).split())
                for f in ORDNUNG)
    seite = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Buch Leseversion</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="top"><div class="w">
<h1>Reset on Demand</h1>
<p>Das Hypnose-Protokoll für High-Performer – von Beta zu Theta in 10 Minuten.</p>
<div class="meta"><span>André Schwarz · mindful7777</span><span>Vorwort, Prolog, 18 Kapitel, Anhang</span><span>ca. {round(worte, -2):,} Wörter</span></div>
</div></header>
<div class="layout">
<nav class="toc" aria-label="Inhalt"><h2>Inhalt</h2><ol>{"".join(toc)}</ol></nav>
<main>{"".join(teile)}</main>
</div>
<footer class="foot">Zur Entspannung und Information. Kein Ersatz für ärztliche oder therapeutische Behandlung. · WHY NOT? BE THE CHANGE.</footer>
</body></html>
'''
    seite = seite.replace(f'{round(worte, -2):,}', f'{round(worte, -2):,}'.replace(',', '.'))
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(seite)
    print(OUT, len(os.listdir(os.path.join(OUT, 'img'))), 'Bilder')


if __name__ == '__main__':
    main()
