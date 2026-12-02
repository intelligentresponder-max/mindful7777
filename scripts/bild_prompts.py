#!/usr/bin/env python3
"""mindful7777 · Bild-Auftrag (Prompt-Generator)

Liest assets/bilder.json und docs/buch/gliederung.md und schreibt docs/bild-auftrag.md:
pro Bild ein Block mit KI-Prompt, Seitenverhältnis/Pixeln, kostenlosen Stock-Suchlinks
und Prüfpunkten zum Abhaken.

    python3 scripts/bild_prompts.py

docs/bild-auftrag.md nicht von Hand ändern – Motive, Alt-Texte und Suchbegriffe in
assets/bilder.json pflegen, Stil-Bausteine (STYLE, NEGATIVE) in scripts/bild_slots.py.
"""
import json
import os
import re
import sys
from urllib.parse import quote, quote_plus

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bild_slots import NEGATIVE, ROOT, STYLE  # noqa: E402

MANIFEST = json.load(open(os.path.join(ROOT, 'assets', 'bilder.json'), encoding='utf-8'))
WEB_PX = {'16:9': '1600 × 900', '4:3': '1600 × 1200', '3:2': '1600 × 1067', '1:1': '1600 × 1600'}
BUCH_RATIO = {'Kapitelauftakt': '3:2', 'Hochformat': '5:6', 'Klein': '1:1', 'Diagramm': '19:10'}

# Lizenzhinweise – live prüfen und mit Datum aktualisieren (Stand siehe docs/icons.md)
LIZENZ_HINWEIS = (
    'Unsplash, Pexels und Pixabay erlauben in der Regel kommerzielle Nutzung ohne Namensnennung, aber keinen '
    'unveränderten Weiterverkauf des Bildes. Das Buch ist kein Weiterverkauf. Trotzdem vor jeder Nutzung die aktuelle '
    'Lizenz des Anbieters lesen und mit Datum in assets/bilder.json eintragen (abgerufen_am). Openverse zeigt '
    'CC-Bilder: Lizenz je Bild prüfen, CC BY verlangt Namensnennung. Wikimedia Commons nur für Sachmotive, Lizenz je Bild. '
    'Fürs Cover lieber ein KI-Bild oder ein eigenes Foto, damit niemand anderes dasselbe Motiv nutzt.')


def kapitel_titel():
    txt = open(os.path.join(ROOT, 'docs', 'buch', 'gliederung.md'), encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'^\|[^|]*\| (\d+) \| ([^|]+)\|', txt, re.M):
        out[int(m.group(1))] = m.group(2).strip()
    return out


def stock_links(terms):
    if not terms:
        return []
    q = ' '.join(terms[0].split())
    slug = '-'.join(q.split())
    return [
        f'[Unsplash](https://unsplash.com/s/photos/{quote(slug)})',
        f'[Pexels](https://www.pexels.com/search/{quote(q)}/)',
        f'[Pixabay](https://pixabay.com/images/search/{quote(q)}/)',
        f'[Openverse](https://openverse.org/search/image?q={quote_plus(q)}&license_type=commercial)',
    ]


def prompt(b, style):
    if style == 'buch-sw' or b['format'] not in WEB_PX:
        ratio = BUCH_RATIO.get((b.get('buch') or {}).get('rolle', ''), '3:2')
    else:
        ratio = b['format']
    return f'{b["prompt"]} {STYLE[style]} Aspect ratio {ratio}.\nNegative: {NEGATIVE}'


def block(b, kap):
    out = [f'### `{b["id"]}` · {b.get("typ", "")} · {b["bereich"]}', '']
    buch = b.get('buch')
    if b['bereich'] in ('web', 'beides') and b['format'] in WEB_PX:
        out.append(f'- **Web:** `{b["datei"]}` · {b["format"]} · {WEB_PX[b["format"]]} px (dazu `{b["id"]}-800.webp` für srcset)')
    if buch:
        k = ', '.join('Umschlag' if n == 0 else f'Kap. {n} „{kap.get(n, "")}“' for n in buch['kapitel'])
        out.append(f'- **Buch:** `{buch["datei"]}` · {buch["rolle"]} · {buch["pixel"]}{" px" if buch["pixel"][:1].isdigit() else ""} bei 300 dpi · {buch.get("farbe", "Graustufen")} · {k}')
    out += [f'- **Alt DE:** {b["alt_de"]}', f'- **Alt EN:** {b["alt_en"]}']
    if b.get('hinweis'):
        out.append(f'- **Hinweis:** {b["hinweis"]}')
    out.append('')
    if b.get('als_svg_bauen'):
        out += ['**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. '
                'Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.', '']
    elif not b.get('prompt'):
        out += ['**Motiv wählt André** (eigenes Foto bevorzugt). Danach Datei hochladen und die ID nennen.', '']
    else:
        if b['bereich'] in ('web', 'beides'):
            out += ['KI-Prompt (Web):', '```text', prompt(b, b.get('style', 'm7')), '```']
        if buch:
            out += ['KI-Prompt (Buch, Schwarz-Weiß-Druck):', '```text', prompt(b, 'buch-sw'), '```']
        terms = b.get('stock_suche', [])
        if terms:
            out += ['', f'Stock kostenlos – Suchbegriffe: {" · ".join(terms)}', '',
                    ' · '.join(stock_links(terms)) + (' · Wikimedia Commons nur für Sachmotive' if 'anatom' in b['prompt'] else '')]
    out += ['', 'Prüfpunkte:',
            '- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)',
            '- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)',
            '- [ ] Keine fremden Logos oder Marken im Bild']
    if buch:
        out.append('- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)')
    out += ['- [ ] Alt-Text DE/EN passt zum fertigen Bild',
            '- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)', '']
    return out


def main():
    kap = kapitel_titel()
    bilder = MANIFEST['bilder']
    geplant = [b for b in bilder if b['status'] == 'geplant']
    klaeren = [b for b in bilder if b.get('lizenz_status') == 'zu klären']
    fertig = [b for b in bilder if b['status'] == 'fertig']
    buch_first = sorted(geplant, key=lambda b: (min((b.get('buch') or {}).get('kapitel', [99])), b['id']))
    blick = [b for b in buch_first if min((b.get('buch') or {}).get('kapitel', [99])) <= 3]
    rest_buch = [b for b in buch_first if 3 < min((b.get('buch') or {}).get('kapitel', [99])) < 99]
    web = [b for b in geplant if not b.get('buch')]
    out = [
        '# Bild-Auftrag mindful7777',
        '',
        '_Automatisch erzeugt von `scripts/bild_prompts.py` aus `assets/bilder.json` – nicht von Hand ändern._',
        '',
        '## So trägst du ein fertiges Bild ein',
        '',
        '1. Bild erzeugen (KI-Prompt unten) oder Foto machen bzw. kostenlos herunterladen (Suchlinks unten).',
        '2. Datei hochladen und die **ID** nennen (z. B. „blog05-glocke“). Den Rest erledigt Claude: WebP 1600/800 px, '
        'Graustufen-Fassung fürs Buch, Eintrag in `assets/bilder.json` und `assets/bild-slots.js`.',
        '3. Bei Stock-Fotos: Link zur Bildseite mitschicken (für Lizenz und Fotograf).',
        '',
        '## Stand',
        '',
        f'- **{len(fertig)}** Bilder fertig, **{len(geplant)}** warten auf ein KI-Bild, Foto oder SVG, '
        f'**{len(klaeren)}** vorhandene Bilder mit ungeklärter Herkunft.',
        f'- Buch: **{sum(1 for b in bilder if b.get("buch"))}** Bilder geplant oder fertig, davon '
        f'**{sum(1 for b in bilder if b.get("buch") and b["status"] == "fertig")}** fertig (Diagramme).',
        '',
        '## Lizenzen (vor jeder Nutzung live prüfen)',
        '',
        LIZENZ_HINWEIS,
        '',
        '---',
        '',
        '## 1. Buch: „Blick ins Buch“ (Kapitel 1–3) – zuerst',
        '',
        'Diese Seiten (und das Cover) sehen Käufer bei Amazon vor dem Kauf. Hier bringen Bilder die meisten Verkäufe.',
        '',
        'Schon fertig: ' + ', '.join(f'`{b["id"]}` (Kap. {"/".join(map(str, b["buch"]["kapitel"]))})' for b in fertig
                                    if b.get('buch') and min(b['buch']['kapitel']) <= 3) + '. Noch offen:',
        '',
    ]
    for b in blick:
        out += block(b, kap)
    out += ['## 2. Buch: weitere Kapitel', '']
    for b in rest_buch:
        out += block(b, kap)
    out += ['## 3. Website', '']
    for b in web:
        out += block(b, kap)
    out += ['## 4. Vorhandene Bilder mit ungeklärter Herkunft', '',
            'Herkunft nachtragen (Quelle, Lizenz) oder durch ein eigenes Bild ersetzen. Bis dahin nicht neu verwenden.', '',
            '| ID | Datei | verwendet auf | Hinweis |', '|---|---|---|---|']
    for b in klaeren:
        out.append(f'| `{b["id"]}` | `{b["datei"]}` | {", ".join(b.get("seiten", [])[:3]) or "—"} | {b.get("hinweis", "") or b["quelle"]} |')
    out += ['', '## 5. Fertig', '', '| ID | Datei | Lizenz | Alt DE |', '|---|---|---|---|']
    for b in fertig:
        out.append(f'| `{b["id"]}` | `{b["datei"]}` | {b["lizenz"]} | {b["alt_de"]} |')
    out.append('')
    open(os.path.join(ROOT, 'docs', 'bild-auftrag.md'), 'w', encoding='utf-8').write('\n'.join(out))
    print(f'docs/bild-auftrag.md geschrieben · {len(geplant)} Blöcke zu erstellen ({len(blick)} Blick ins Buch) · '
          f'{len(klaeren)} zu klären · {len(fertig)} fertig')


if __name__ == '__main__':
    main()
