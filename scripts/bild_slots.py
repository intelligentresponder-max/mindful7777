#!/usr/bin/env python3
"""mindful7777 · Bild-Slots

Eine Quelle für alle geplanten Bilder (KI-generiert oder selbst erstellt).

    python3 scripts/bild_slots.py          # Slots in die Seiten setzen + docs/bild-prompts.md schreiben
    python3 scripts/bild_slots.py --check  # nur prüfen, nichts schreiben

Jeder Slot wird als leeres, unsichtbares <figure class="m7-bild" data-bild="ID">
vor (oder nach) der Zeile eingesetzt, die den Suchtext enthält. assets/bild-slots.js
blendet ihn erst ein, wenn das Bild unter assets/images/ki/ID.<ext> liegt und die ID
dort in FERTIG eingetragen ist. Erneutes Ausführen ist idempotent.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Einzige Stelle für absolute URLs (og:image, JSON-LD, Sitemap). Domainwechsel = diese Zeile ändern.
BASE = 'https://intelligentresponder-max.github.io/mindful7777/'
MANIFEST_PATH = os.path.join(ROOT, 'assets', 'bilder.json')

STYLE = {
    'm7': ('Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) '
           'and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, '
           'generous negative space, no text, no logos.'),
    'ares': ('Style: high-contrast sports editorial, near-black background (#030303), accent colours signal '
             'orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos.'),
    'buch-sw': ('Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, '
                'clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, '
                'plain uncluttered background, no text, no logos.'),
    'diagramm': ('Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), '
                 'beige (#F7F4EE) accents, lots of negative space, scientific and precise.'),
}
NEGATIVE = ('mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, '
            'light beams, halo, text, watermark, logo, distorted hands, extra fingers')

FORMATE = {'16:9': '1600 × 900', '4:3': '1600 × 1200', '3:2': '1600 × 1067', '1:1': '1600 × 1600'}

# Platzierung der Web-Bild-Slots. Alle übrigen Angaben (Alt-Texte, Format, Prompt, Lizenz, Bildunterschrift)
# stehen in assets/bilder.json – dort pflegen, nicht hier.
# id: Liste von (Datei, Suchtext, 'before'|'after'|'inline_after')
#   before/after = eigene Zeile vor/nach der Trefferzeile, inline_after = direkt hinter der Überschrift
PLATZ = {
    # ---------------- Blog: Grundlagen (01–09) ----------------
    'blog01-wellen': [('blog/01-theta-zustand.html', 'class="lead"', 'after')],
    'blog01-praxis': [('blog/01-theta-zustand.html', 'Wie du Theta bewusst', 'before')],
    'blog02-abend': [('blog/02-beta-wellen-stress.html', 'class="lead"', 'after')],
    'blog02-ausweg': [('blog/02-beta-wellen-stress.html', 'Der Weg hinaus', 'before')],
    'blog03-vagus': [('blog/03-vagusnerv-atmung.html', 'class="lead"', 'after')],
    'blog03-atmung': [('blog/03-vagusnerv-atmung.html', 'Die 4-6-Atmung in der Praxis', 'before')],
    'blog04-rhythmus': [('blog/04-cortisol-stress.html', 'Warum der Rhythmus', 'before')],
    'blog04-abend': [('blog/04-cortisol-stress.html', 'Wie du gegensteuerst', 'before')],
    'blog05-glocke': [('blog/05-klassische-konditionierung-anker.html', 'class="lead"', 'after')],
    'blog05-anker': [('blog/05-klassische-konditionierung-anker.html', 'Der Sock-Anchor als Ruhe-Anker', 'before')],
    'blog06-modi': [('blog/06-parasympathikus-regeneration.html', 'class="lead"', 'after')],
    'blog06-umschalten': [('blog/06-parasympathikus-regeneration.html', 'Bewusst umschalten', 'before')],
    'blog07-flatlay': [('blog/07-sock-anchor-protokoll.html', 'class="lead"', 'after')],
    'blog07-schritte': [('blog/07-sock-anchor-protokoll.html', 'Die 5 Schritte', 'before')],
    'blog07-tracker': [('blog/07-sock-anchor-protokoll.html', 'Die Konditionierungsphase', 'before')],
    'blog08-zweites': [('blog/08-weisse-socke-modetrend.html', 'Der Generationen-Konflikt', 'before')],
    'blog09-profil': [('blog/09-trance-profil-onboarding.html', 'class="lead"', 'after')],
    'blog09-sinne': [('blog/09-trance-profil-onboarding.html', 'Warum der Sinneskanal', 'before')],
    'blog10-atem': [('blog/10-wenn-es-lange-schwer-ist.html', 'Eine Atemübung zum Abschalten', 'before')],
    'blog11-karte': [('blog/11-emotionale-flashbacks.html', '4. Die Notfallkarte', 'before')],
    # ---------------- Blog: DE/EN-Paare mit nur einem Bild ----------------
    'sportler-visualisierung': [('blog/hypnose-sportler-de.html', 'Die Wissenschaft hinter der Visualisierung', 'before'), ('blog/hypnose-sportler.html', 'The science behind visualization', 'before')],
    'recovery-zeitleiste': [('blog/recovery-training-de.html', 'Die Zeitleiste der Regeneration', 'before'), ('blog/recovery-training.html', 'The recovery timeline', 'before')],
    'socken-aufbau': [('blog/socken-anker-de.html', 'So baust du den Anker auf', 'before'), ('blog/socken-anker.html', 'How to build the anchor', 'before')],
    'stressreset-techniken': [('blog/stress-reset-de.html', 'Die drei Techniken', 'before'), ('blog/stress-reset.html', 'The three techniques', 'before')],
    'theta-regeneration': [('blog/theta-wellen-de.html', 'Warum Theta für die Regeneration', 'before'), ('blog/theta-wellen.html', 'Why theta matters for recovery', 'before')],
    'schlaf-ritual': [('funnel/blog-besser-schlafen.html', 'Dein Abend-Ritual in 5 Schritten', 'before'), ('funnel/blog-besser-schlafen-en.html', 'Your evening ritual in 5 steps', 'before')],
    # ---------------- Fernsitzungen ----------------
    'remote-session': [('blog/blog-remote-sessions-en.html', 'What happens in a remote session', 'before')],
    'remote-technik': [('blog/blog-remote-sessions-en.html', 'Technical requirements', 'before')],
    'fern-plattform': [('fernsitzungen.html', 'Plattformen — was', 'before'), ('fernsitzungen.html', 'Platforms — what', 'before'), ('blog/fernsitzungen.html', 'Plattformen — was', 'before'), ('blog/fernsitzungen.html', 'Platforms — what', 'before')],
    'fern-vorgespraech': [('fernsitzungen.html', 'Sicherheit — was', 'before'), ('fernsitzungen.html', 'Safety — what', 'before'), ('blog/fernsitzungen.html', 'Sicherheit — was', 'before'), ('blog/fernsitzungen.html', 'Safety — what', 'before')],
    'fern-reichweite': [('fernsitzungen.html', 'Globale Reichweite', 'before'), ('fernsitzungen.html', 'Global reach', 'before'), ('blog/fernsitzungen.html', 'Globale Reichweite', 'before'), ('blog/fernsitzungen.html', 'Global reach', 'before')],
    # ---------------- Funnel-Artikel ----------------
    'erfolg-athlet': [('funnel/blog-erfolg-hypnose.html', 'Welche Athleten Hypnose', 'before'), ('funnel/blog-erfolg-hypnose-en.html', 'Which athletes use hypnosis', 'before')],
    'erfolg-kreislauf': [('funnel/blog-erfolg-hypnose.html', 'Der Erfolgskreislauf', 'before'), ('funnel/blog-erfolg-hypnose-en.html', 'The success cycle', 'before')],
    'selbsthypnose-haltung': [('funnel/blog-selbsthypnose-lernen.html', 'Was Selbsthypnose eigentlich', 'before'), ('funnel/blog-selbsthypnose-lernen-en.html', 'What self-hypnosis actually', 'before')],
    'selbsthypnose-ablauf': [('funnel/blog-selbsthypnose-lernen.html', 'Deine erste Selbsthypnose', 'before'), ('funnel/blog-selbsthypnose-lernen-en.html', 'Your first self-hypnosis', 'before')],
    'hypnose-mythen': [('funnel/blog-was-ist-hypnose.html', 'Zuerst: Die Mythen', 'before'), ('funnel/blog-was-ist-hypnose-en.html', 'First: clearing the myths', 'before')],
    'hypnose-phasen': [('funnel/blog-was-ist-hypnose.html', 'Die 4 Phasen', 'before'), ('funnel/blog-was-ist-hypnose-en.html', 'The 4 phases', 'before')],
    # ---------------- Sporthypnose ----------------
    'sport-start': [('sporthypnose.html', 'Mentale Stärke ist trainierbar', 'before'), ('sporthypnose-en.html', 'Mental strength is trainable', 'before')],
    'sport-phasen': [('sporthypnose.html', '4 Phasen. Ein Ziel.', 'before'), ('sporthypnose-en.html', '4 phases. One goal.', 'before')],
    'sport-disziplinen': [('sporthypnose.html', 'Mentale Stärke kennt keine Disziplin', 'before'), ('sporthypnose-en.html', 'Mental strength knows no discipline', 'before')],
    'sport-plan': [('sporthypnose.html', 'Dein mentaler Trainingsplan', 'before'), ('sporthypnose-en.html', 'Your mental training plan', 'before')],
    # ---------------- Sock-Anchor-Seiten ----------------
    'sap-socke': [('sock-anchor-protocol.html', '<h3>Warum eine Socke?', 'before'), ('sock-anchor-protocol.html', '<h3>Why a sock?', 'before'), ('teaser-sock-anker.html', '<h3>Warum eine Socke?', 'before')],
    'sap-physiologie': [('sock-anchor-protocol.html', '<h3>Die Physiologie', 'before'), ('sock-anchor-protocol.html', '<h3>The physiology', 'before'), ('teaser-sock-anker.html', '<h3>Die Physiologie', 'before')],
    'lead-konditionierung': [('lead-magnet.html', 'Dein Nervensystem gezielt konditionieren', 'before'), ('lead-magnet.html', 'Deliberately conditioning your nervous system', 'before')],
    'lead-abend': [('lead-magnet.html', '90 Sekunden. Jeden Abend.', 'before'), ('lead-magnet.html', '90 seconds. Every evening.', 'before')],
    # ---------------- Buch, VIP, Glossar, Startseite ----------------
    'buch-mockup': [('buch.html', 'Worum es geht', 'before')],
    'buch-website': [('buch.html', 'Buch und Website', 'before')],
    'vip-werkzeuge': [('vip.html', 'Was dich drin erwartet', 'before')],
    'vip-messbar': [('vip.html', 'Klingt esoterisch?', 'before')],
    'glossar-baender': [('glossar.html', 'Grundbegriffe', 'before')],
    'glossar-messung': [('glossar.html', 'Körper & Messung', 'before')],
    'index-protokolle': [('index.html', '7 Protokolle. Ein System.', 'before')],
    # ---------------- Ares-Seiten (eigenes Design: Schwarz/Orange/Eisblau) ----------------
    'ares-beta': [('ares-transformation.html', 'BETA-MODUS', 'inline_after'), ('ares-transformation-en.html', 'BETA MODE', 'inline_after')],
    'ares-theta': [('ares-transformation.html', 'THETA-STASE', 'inline_after'), ('ares-transformation-en.html', 'THETA STASIS', 'inline_after')],
    'ares-sock': [('ares-transformation.html', '>SOCK<br>ANCHOR', 'after'), ('ares-transformation-en.html', '>SOCK<br>ANCHOR', 'after')],
    # ---------------- eBook (sock-anchor-ebook.html) ----------------
    'ebook-k1': [('sock-anchor-ebook.html', 'Was ist Hypnose?', 'before')],
    'ebook-k2': [('sock-anchor-ebook.html', 'Vorbereitung — bevor du beginnst', 'before')],
    'ebook-k3': [('sock-anchor-ebook.html', 'Das Induktions-Skript — zum Selbst-Lesen', 'before')],
    'ebook-k4': [('sock-anchor-ebook.html', 'Die Audio-Session — geführte Induktion', 'before')],
    'ebook-k5': [('sock-anchor-ebook.html', 'Das Bundle — PDF + Audio', 'before')],
}


def load_manifest():
    return json.load(open(MANIFEST_PATH, encoding='utf-8'))


MANIFEST = load_manifest()
SLOTS = [dict(m, platz=PLATZ[m['id']]) for m in MANIFEST['bilder'] if m['id'] in PLATZ]
_fehlt = set(PLATZ) - {s['id'] for s in SLOTS}
if _fehlt:
    sys.exit(f'!! In assets/bilder.json fehlen Einträge für: {", ".join(sorted(_fehlt))}')


def mask_regions(s):
    """Bereiche, in denen nichts eingesetzt werden darf (script/style/head)."""
    spans = [(m.start(), m.end()) for m in re.finditer(r'<(script|style)\b[^>]*>.*?</\1>', s, re.S | re.I)]
    b = re.search(r'<body\b', s, re.I)
    if b:
        spans.append((0, b.start()))
    return spans


def norm(x):
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x))
    return re.sub(r'\s+', ' ', x).strip()


def find_outside(s, needle, spans, start=0):
    """Zuerst: Überschrift (h1–h4), deren sichtbarer Text den Suchtext enthält. Sonst: Rohtext.
    Liefert (Anfang, Ende) des Treffers oder (-1, -1)."""
    want = norm(needle)
    if want and not needle.startswith(('<', '>', 'class=')):
        for m in re.finditer(r'<(h[1-4])\b[^>]*>(.*?)</\1>', s, re.S | re.I):
            if want in norm(m.group(2)) and not any(a <= m.start() < e for a, e in spans):
                return m.start(), m.end()
    i = s.find(needle, start)
    while i != -1:
        if not any(a <= i < e for a, e in spans):
            return i, i + len(needle)
        i = s.find(needle, i + 1)
    return -1, -1


def figure(slot, slot_key):
    a = lambda x: html.escape(x, quote=True)
    cap = ''
    if slot.get('bildunterschrift_de'):
        cap = (f' data-cap-de="{a(slot["bildunterschrift_de"])}"'
               f' data-cap-en="{a(slot.get("bildunterschrift_en") or slot["bildunterschrift_de"])}"')
    return (f'<!-- Bild-Slot {slot["id"]}: Prompt in docs/bild-prompts.md -->'
            f'<figure class="m7-bild" data-bild="{slot["id"]}" data-slot="{slot_key}" data-format="{slot["format"]}" '
            f'data-alt-de="{a(slot["alt_de"])}" data-alt-en="{a(slot["alt_en"])}"{cap} hidden style="display:none"></figure>')


SLOT_RX = r'(?:<!-- Bild-Slot [^>]*-->)?<figure class="m7-bild"[^>]*data-slot="{key}"[^>]*>(?:</figure>)?'


def apply(check_only=False):
    problems, inserted = [], 0
    by_file = {}
    for slot in SLOTS:
        for n, (f, needle, mode) in enumerate(slot['platz']):
            by_file.setdefault(f, []).append((slot, f'{slot["id"]}-{n}', needle, mode))
    for f, items in by_file.items():
        p = os.path.join(ROOT, f)
        s = open(p, encoding='utf-8').read()
        orig = s
        for slot, key, needle, mode in items:
            if f'data-slot="{key}"' in s:
                # vorhandenen Slot mit den aktuellen Angaben aus assets/bilder.json auffrischen
                s = re.sub(SLOT_RX.format(key=re.escape(key)), lambda m: figure(slot, key), s, count=1)
                continue
            spans = mask_regions(s)
            i, j = find_outside(s, needle, spans)
            if i == -1:
                problems.append(f'{f}: Suchtext nicht gefunden: {needle!r} ({slot["id"]})')
                continue
            ls = s.rfind('\n', 0, i) + 1
            indent = re.match(r'[ \t]*', s[ls:]).group(0)
            line = indent + figure(slot, key) + '\n'
            if mode == 'inline_after':
                s = s[:j] + figure(slot, key) + s[j:]
            elif mode == 'before':
                s = s[:ls] + line + s[ls:]
            else:
                le = s.find('\n', i)
                le = len(s) if le == -1 else le + 1
                s = s[:le] + line + s[le:]
            inserted += 1
        if 'bild-slots.js' not in s:
            depth = f.count('/')
            tag = f'<script src="{"../" * depth}assets/bild-slots.js" defer></script>\n'
            j = s.lower().rfind('</body>')
            if j == -1:
                problems.append(f'{f}: kein </body>')
            else:
                s = s[:j] + tag + s[j:]
        if s != orig and not check_only:
            open(p, 'w', encoding='utf-8').write(s)
    return inserted, problems


def count_images():
    """Bilder pro Seite: <img> (ohne QR) + Bild-Slots."""
    files = []
    for d, _, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        if rel.split(os.sep)[0] in ('archiv', 'intern', 'node_modules', 'h', 'tools', 'sessions', '.git'):
            continue
        files += [os.path.normpath(os.path.join(rel, x)) for x in fs if x.endswith('.html') and not x.startswith(('ck_', 'google'))]
    img = slots = 0
    for f in files:
        s = open(os.path.join(ROOT, f), encoding='utf-8', errors='ignore').read()
        body = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', s, flags=re.S | re.I)
        img += len([m for m in re.findall(r'<img\b[^>]*>', body, re.I) if 'qr' not in m.lower()])
        slots += len(re.findall(r'<figure class="m7-bild"', body))
    return img, slots, len(files)


def write_doc():
    img, slots, pages = count_images()
    ids = len(SLOTS)
    ebook = sum(len(s['platz']) for s in SLOTS if s['id'].startswith('ebook'))
    out = [
        '# Bild-Prompts mindful7777',
        '',
        '_Automatisch erzeugt von `scripts/bild_slots.py` – Änderungen dort vornehmen, nicht hier._',
        '',
        '## Bildquote',
        '',
        '| | Anzahl |',
        '|---|---|',
        f'| Bilder heute (`<img>`, ohne QR-Codes) | {img} |',
        f'| Neue Bild-Slots auf den Seiten | {slots} |',
        f'| Davon im eBook (`sock-anchor-ebook.html`) | {ebook} (vorher 0) |',
        f'| Verschiedene neue Motive | {ids} |',
        f'| Bilder gesamt, wenn alle Slots gefüllt sind | {img + slots} (**+{round(slots / img * 100)} %**) |',
        f'| Geprüfte Seiten | {pages} |',
        '',
        '## So kommt ein Bild online',
        '',
        '1. Bild nach Prompt erstellen (KI) oder selbst gestalten. Format siehe Tabelle.',
        '2. Als WebP exportieren (Qualität ~80, Ziel < 250 KB) und speichern unter `assets/images/ki/<ID>.webp`.',
        '3. In `assets/bild-slots.js` bei `FERTIG` eine Zeile ergänzen: `\'<ID>\': \'webp\',`',
        '4. Committen und pushen. Alle Seiten mit dieser ID zeigen das Bild jetzt automatisch – mit Alt-Text in DE/EN und 1-px-Goldrahmen.',
        '',
        'Solange ein Slot nicht in `FERTIG` steht, ist er unsichtbar: kein kaputtes Bild, keine 404-Fehler.',
        '',
        '## Einheitlicher Look',
        '',
        f'- **mindful7777 (Standard):** {STYLE["m7"]}',
        f'- **Diagramme/Illustrationen:** {STYLE["diagramm"]}',
        f'- **Ares-Seiten:** {STYLE["ares"]}',
        f'- **Negativ-Prompt (immer anhängen):** {NEGATIVE}',
        '- Keine erkennbaren Gesichter echter Personen, keine Marken/Logos, kein Text im KI-Bild (Beschriftung nachträglich setzen).',
        '- Markenregeln aus `CLAUDE.md` (Verbotsliste) gelten auch für Bilder: nichts Esoterisches (Auren, Chakren, Lichtstrahlen, Kosmos). Der Negativ-Prompt nennt diese Motive nur, damit die KI sie weglässt.',
        '',
        '## Formate',
        '',
        '| Format | Pixel |',
        '|---|---|',
    ] + [f'| {k} | {v} |' for k, v in FORMATE.items()] + ['', '## Alle Motive', '']
    for s in SLOTS:
        orte = ', '.join(sorted({f'`{p[0]}`' for p in s['platz']}))
        out += [
            f'### `{s["id"]}` · {s["typ"]} · {s["format"]} ({FORMATE[s["format"]]})',
            '',
            f'- **Datei:** `assets/images/ki/{s["id"]}.webp`',
            f'- **Seiten:** {orte} ({len(s["platz"])} Platzierung{"en" if len(s["platz"]) > 1 else ""})',
            f'- **Alt DE:** {s["alt_de"]}',
            f'- **Alt EN:** {s["alt_en"]}',
            f'- **Hinweis:** {s["hinweis"]}',
            '',
            '```text',
            f'{s["prompt"]} {STYLE[s["style"]]} Aspect ratio {s["format"]}.',
            f'Negative: {NEGATIVE}',
            '```',
            '',
        ]
    open(os.path.join(ROOT, 'docs', 'bild-prompts.md'), 'w', encoding='utf-8').write('\n'.join(out))
    return img, slots


def fertig_ids():
    js = open(os.path.join(ROOT, 'assets', 'bild-slots.js'), encoding='utf-8').read()
    block = re.search(r'var FERTIG = \{(.*?)\};', js, re.S).group(1)
    block = re.sub(r'//[^\n]*', '', block)
    return dict(re.findall(r"'([^']+)'\s*:\s*'([a-z]+)'", block))


def sitemap_bilder(check_only=False):
    """<image:image>-Einträge in sitemap.xml aus dem Manifest + fertigen Slots erzeugen (idempotent)."""
    p = os.path.join(ROOT, 'sitemap.xml')
    sm = open(p, encoding='utf-8').read()
    orig = sm
    if 'xmlns:image=' not in sm:
        sm = sm.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
                        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
                        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"', 1)
    fertig = fertig_ids()
    dateien = {b['datei']: b for b in MANIFEST['bilder'] if b.get('status') == 'fertig'}
    n = 0

    def fill(m):
        nonlocal n
        block = re.sub(r'\s*<image:image>.*?</image:image>', '', m.group(0), flags=re.S)
        loc = re.search(r'<loc>([^<]+)</loc>', block).group(1)
        page = loc[len(BASE):] if loc.startswith(BASE) else None
        if not page or not os.path.exists(os.path.join(ROOT, page)):
            return block
        src = open(os.path.join(ROOT, page), encoding='utf-8').read()
        body = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', src, flags=re.S | re.I)
        urls = []
        for im in re.findall(r'<img\b[^>]*\ssrc="([^"#?]+)"', body, re.I):
            rel = os.path.normpath(os.path.join(os.path.dirname(page), im)).replace(os.sep, '/')
            b = dateien.get(rel)
            if b and b.get('verwendung') == 'inhalt':
                urls.append(BASE + rel)
        for sid in re.findall(r'data-bild="([^"]+)"', body):
            if sid in fertig:
                urls.append(f'{BASE}assets/images/ki/{sid}.{fertig[sid]}')
        urls = list(dict.fromkeys(urls))
        if not urls:
            return block
        n += len(urls)
        add = ''.join(f'\n    <image:image><image:loc>{html.escape(u)}</image:loc></image:image>' for u in urls)
        return re.sub(r'\s*</url>$', '', block) + add + '\n  </url>'

    sm = re.sub(r'<url>.*?</url>', fill, sm, flags=re.S)
    if sm != orig and not check_only:
        open(p, 'w', encoding='utf-8').write(sm)
    return n


if __name__ == '__main__':
    check = '--check' in sys.argv
    n, probs = apply(check_only=check)
    for p in probs:
        print('!!', p)
    if check:
        print(f'{n} Slots würden eingesetzt, {len(probs)} Probleme')
    else:
        img, slots = write_doc()
        k = sitemap_bilder()
        print(f'{n} Slots eingesetzt · {img} Bilder + {slots} Slots · docs/bild-prompts.md geschrieben · '
              f'{k} Bilder in sitemap.xml')
    sys.exit(1 if probs else 0)
