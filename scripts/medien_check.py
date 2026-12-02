#!/usr/bin/env python3
"""mindful7777 · Medien-Check (nur lesen, ändert nichts)

    python3 scripts/medien_check.py        # Exit 1 bei Fehlern, Warnungen nur zur Info

Läuft bei jedem Pull Request (.github/workflows/medien-check.yml). Prüft:
  Fehler
  - Überschriften (h1–h3) auf öffentlichen Seiten ohne Icon (Ausnahmen: AUSNAHMEN in icons_einsetzen.py)
  - Tabu-Icons (Esoterik-Motive, Liste in assets/icons/vokabular.json)
  - <img> ohne alt, ohne width/height oder mit fremder URL (Hotlink)
  - Bilder im Repo (assets/images/, buch/bilder/), die nicht in assets/bilder.json stehen
  - Manifest-Einträge ohne lizenz, ohne alt_de/alt_en (außer leeren Dateien), doppelte IDs, fehlende Dateien bei status fertig
  - Alt-Texte über 150 Zeichen oder mit „Bild von“ / „Foto von“ / „image of“ / „photo of“
  - Verbotswörter aus knowledge/verbotene_phrasen.md in Alt-Texten und Bildunterschriften
  Warnungen
  - Bilder mit lizenz_status „zu klären“, die auf öffentlichen Seiten verwendet werden
  - Alt-Texte über 125 Zeichen
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons_einsetzen import AUSNAHMEN, H_RX, ROOT, VOKABULAR, masked, public_pages, visible  # noqa: E402

MANIFEST = json.load(open(os.path.join(ROOT, 'assets', 'bilder.json'), encoding='utf-8'))
BILD_ORDNER = ['assets/images', 'buch/bilder']
BILD_EXT = ('.jpg', '.jpeg', '.png', '.webp', '.gif', '.svg', '.tif', '.tiff', '.avif')
ALT_SCHLECHT = re.compile(r'\b(bild von|foto von|grafik von|image of|photo of|picture of)\b', re.I)


def verbotswoerter():
    txt = open(os.path.join(ROOT, 'knowledge', 'verbotene_phrasen.md'), encoding='utf-8').read()
    m = re.search(r'grep -rniE "([^"]+)"', txt)
    words = m.group(1).split('|') if m else []
    # englische Entsprechungen aus der Tabelle (Text in Klammern)
    for en in re.findall(r'^\| [^|]*\(([^)]+)\)', txt, re.M):
        words += [w.strip() for w in en.split(',') if w.strip()]
    words += ['energie', 'energy', 'garantiert', 'guaranteed', 'aura', 'kosmisch', 'cosmic']
    return re.compile(r'(' + '|'.join(sorted({w.lower() for w in words}, key=len, reverse=True)) + r')', re.I)


VERBOTEN = verbotswoerter()


def alt_probleme(ort, alt, fehler, warn):
    if len(alt) > 150:
        fehler.append(f'{ort}: Alt-Text über 150 Zeichen ({len(alt)})')
    elif len(alt) > 125:
        warn.append(f'{ort}: Alt-Text über 125 Zeichen ({len(alt)})')
    if ALT_SCHLECHT.search(alt):
        fehler.append(f'{ort}: Alt-Text beginnt wie „Bild von …“ – beschreiben, was zu sehen ist')
    v = VERBOTEN.search(alt)
    if v:
        fehler.append(f'{ort}: Verbotswort „{v.group(1)}“ in Alt-Text/Bildunterschrift')


def check_seiten(fehler, warn):
    tabu = set(VOKABULAR['tabu'])
    n_h = n_icon = n_img = 0
    for page in public_pages():
        s = open(os.path.join(ROOT, page), encoding='utf-8').read()
        spans = masked(s)
        for m in H_RX.finditer(s):
            if any(a <= m.start() < e for a, e in spans) or page in AUSNAHMEN:
                continue
            n_h += 1
            icons = re.findall(r'<svg\b[^>]*class="m7-icon"[^>]*data-icon="([^"]+)"', m.group(3))
            if icons:
                n_icon += 1
            else:
                fehler.append(f'{page}: <{m.group(1)}> ohne Icon: {visible(m.group(3))[:60]}')
            for ic in icons:
                if ic in tabu:
                    fehler.append(f'{page}: Tabu-Icon „{ic}“ an „{visible(m.group(3))[:40]}“')
        for m in re.finditer(r'data-icon="([^"]+)"', s):
            if m.group(1) in tabu:
                fehler.append(f'{page}: Tabu-Icon „{m.group(1)}“')
        for m in re.finditer(r'<img\b[^>]*>', s, re.I):
            if any(a <= m.start() < e for a, e in spans):
                continue
            t = m.group(0)
            src = re.search(r'\ssrc="([^"]*)"', t)
            src = src.group(1) if src else ''
            if not src:            # wird per Script gesetzt (z. B. Quiz) – dort prüft das Script selbst
                continue
            n_img += 1
            ort = f'{page}: <img src="{src[:50]}">'
            alt = re.search(r'\salt="([^"]*)"', t)
            if alt is None:
                fehler.append(f'{ort} ohne alt')
            else:
                alt_probleme(ort, html.unescape(alt.group(1)), fehler, warn)
            if not (re.search(r'\swidth=', t) and re.search(r'\sheight=', t)):
                fehler.append(f'{ort} ohne width/height')
            if re.match(r'(https?:)?//', src):
                fehler.append(f'{ort} ist eine fremde/absolute URL – Bild selbst hosten, relativ einbinden')
        for m in re.finditer(r'data-alt-(de|en)="([^"]*)"', s):
            alt_probleme(f'{page}: Bild-Slot ({m.group(1)})', html.unescape(m.group(2)), fehler, warn)
    return n_h, n_icon, n_img


def check_manifest(fehler, warn):
    ids, known = set(), set()
    for b in MANIFEST['bilder']:
        i = b.get('id', '')
        if i in ids:
            fehler.append(f'bilder.json: doppelte ID {i}')
        ids.add(i)
        dateien = [b.get('datei', '')] + list((b.get('buch') or {}).get('dateien', []))
        if b.get('buch', {}).get('datei'):
            dateien.append(b['buch']['datei'])
        known.update(d for d in dateien if d)
        if not b.get('lizenz'):
            fehler.append(f'bilder.json: {i} ohne lizenz')
        if b.get('status') != 'leer':
            if not b.get('alt_de') or not b.get('alt_en'):
                fehler.append(f'bilder.json: {i} ohne alt_de/alt_en')
            for k in ('alt_de', 'alt_en'):
                if b.get(k):
                    alt_probleme(f'bilder.json: {i} {k}', b[k], fehler, warn)
            for k in ('bildunterschrift_de', 'bildunterschrift_en'):
                v = VERBOTEN.search(b.get(k, ''))
                if v:
                    fehler.append(f'bilder.json: {i} {k}: Verbotswort „{v.group(1)}“')
        if b.get('status') == 'fertig' and b.get('datei') and not os.path.exists(os.path.join(ROOT, b['datei'])):
            fehler.append(f'bilder.json: {i} ist fertig, aber {b["datei"]} fehlt')
        if b.get('lizenz_status') == 'zu klären' and b.get('seiten'):
            pub = [p for p in b['seiten'] if p in set(public_pages())]
            if pub:
                warn.append(f'Lizenz zu klären: {b["datei"]} (verwendet auf {", ".join(pub[:3])}'
                            f'{" …" if len(pub) > 3 else ""})')
    # Dateien im Repo ↔ Manifest
    n = 0
    for ordner in BILD_ORDNER:
        for d, _, fs in os.walk(os.path.join(ROOT, ordner)):
            for f in fs:
                if not f.lower().endswith(BILD_EXT):
                    continue
                n += 1
                rel = os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/')
                stem = re.sub(r'-800$', '', os.path.splitext(f)[0])
                if rel not in known and stem not in ids:
                    fehler.append(f'{rel}: nicht in assets/bilder.json')
    return len(ids), n


def main():
    fehler, warn = [], []
    n_h, n_icon, n_img = check_seiten(fehler, warn)
    n_ids, n_files = check_manifest(fehler, warn)
    for w in warn:
        print('?? WARNUNG', w)
    for f in fehler:
        print('!! FEHLER ', f)
    st = {}
    for b in MANIFEST['bilder']:
        st[b['status']] = st.get(b['status'], 0) + 1
    print(f'Überschriften: {n_icon}/{n_h} mit Icon · <img>: {n_img} geprüft · Manifest: {n_ids} Einträge '
          f'({", ".join(f"{v} {k}" for k, v in sorted(st.items()))}) · Bilddateien: {n_files}')
    print(f'{len(fehler)} Fehler, {len(warn)} Warnungen')
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
