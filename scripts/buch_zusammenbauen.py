#!/usr/bin/env python3
"""mindful7777 · Buch zusammenbauen und prüfen

Fügt die Manuskript-Dateien in docs/buch/manuskript/ zu einem Gesamtmanuskript zusammen
und prüft die Buchregeln.

    python3 scripts/buch_zusammenbauen.py          # schreibt docs/buch/manuskript/buch-komplett.md
    python3 scripts/buch_zusammenbauen.py --check  # nur prüfen (Exit 1 bei Fehlern)

Prüft:
  - jede Überschrift hat direkt darüber <!-- icon: name --> (Dauerregel), Icon existiert, kein Tabu-Icon
  - jede <!-- bild: ID --> steht in assets/bilder.json
  - Verbotswörter aus knowledge/verbotene_phrasen.md (gleiche Liste wie scripts/medien_check.py)
  - Wörter je Kapitel und gesamt
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from medien_check import VERBOTEN  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MS = os.path.join(ROOT, 'docs', 'buch', 'manuskript')
ORDNUNG = ['00-vorwort.md', '00b-prolog.md'] + [f'kapitel-{i:02d}.md' for i in range(1, 19)] + ['anhang.md']
VOK = json.load(open(os.path.join(ROOT, 'assets', 'icons', 'vokabular.json'), encoding='utf-8'))
IDS = {b['id'] for b in json.load(open(os.path.join(ROOT, 'assets', 'bilder.json'), encoding='utf-8'))['bilder']}


def woerter(t):
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    return len(re.findall(r'[\wÄÖÜäöüß][\wÄÖÜäöüß\'’-]*', t))


def pruefen(name, t, fehler):
    zeilen = t.split('\n')
    for i, z in enumerate(zeilen):
        if re.match(r'#{1,6} ', z):
            j = i - 1
            while j >= 0 and not zeilen[j].strip():
                j -= 1
            m = re.match(r'<!-- icon: ([a-z0-9-]+) -->', zeilen[j].strip()) if j >= 0 else None
            if not m:
                fehler.append(f'{name}:{i + 1}: Überschrift ohne Icon: {z[:60]}')
            else:
                ic = m.group(1)
                if ic in VOK['tabu']:
                    fehler.append(f'{name}:{i + 1}: Tabu-Icon {ic}')
                if not os.path.exists(os.path.join(ROOT, 'assets', 'icons', ic + '.svg')):
                    fehler.append(f'{name}:{i + 1}: Icon-Datei fehlt: {ic}')
    for bid in re.findall(r'<!-- bild: ([\w-]+) -->', t):
        if bid not in IDS:
            fehler.append(f'{name}: Bild-ID nicht in assets/bilder.json: {bid}')
    text = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    for m in VERBOTEN.finditer(text):
        # Wortgrenze prüfen, damit z. B. „Seele“ nicht in „Seelenruhe“ … trotzdem melden, Mensch entscheidet
        fehler.append(f'{name}: Verbotswort „{m.group(1)}“ … {text[max(0, m.start() - 30):m.end() + 30]!r}')


def main():
    check = '--check' in sys.argv
    fehler, teile, stat = [], [], []
    for f in ORDNUNG:
        p = os.path.join(MS, f)
        if not os.path.exists(p):
            fehler.append(f'{f}: Datei fehlt')
            continue
        t = open(p, encoding='utf-8').read()
        pruefen(f, t, fehler)
        stat.append((f, woerter(t)))
        teile.append(t.strip())
    for f, n in stat:
        print(f'{f:22} {n:6} Wörter')
    gesamt = sum(n for _, n in stat)
    print(f'{"gesamt":22} {gesamt:6} Wörter (≈ {round(gesamt / 250)} Buchseiten à 250 Wörter, ohne Bilder)')
    for x in fehler:
        print('!!', x)
    if not check and not fehler:
        kopf = ('<!-- Reset on Demand · Gesamtmanuskript · automatisch erzeugt von scripts/buch_zusammenbauen.py '
                '– nicht von Hand ändern, sondern die Einzeldateien in docs/buch/manuskript/ -->\n\n')
        open(os.path.join(MS, 'buch-komplett.md'), 'w', encoding='utf-8').write(
            kopf + '\n\n<!-- seitenumbruch -->\n\n'.join(teile) + '\n')
        print('docs/buch/manuskript/buch-komplett.md geschrieben')
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
