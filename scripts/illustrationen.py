#!/usr/bin/env python3
"""mindful7777 · Linien-Illustrationen aus Code (statt KI-Fotos)

Einheitlicher Stil für Buch und Website: klare Linien aus Lucide-Icons (ISC) und einfachen Formen.
Kein Text im Bild (sprachneutral), keine Personen, keine Marken.

  buch  → buch/bilder/<id>.svg + .png   Schwarz/Grau auf Weiß, 300 dpi, Kapitelauftakt 1346 × 898
                                         oder Hochformat 1181 × 1417
  web   → assets/images/ki/<id>.svg + .webp + -800.webp   Gold/Beige auf Mitternachtsblau,
                                         1600 × 900 (16:9) oder 1600 × 1200 (4:3)

    python3 scripts/illustrationen.py            # alle Bilder schreiben, bilder.json aktualisieren
    python3 scripts/illustrationen.py KAP01-01   # nur eines

Braucht rsvg-convert (librsvg) und Pillow. Alt-Texte stehen unten bei SZENEN und landen in assets/bilder.json.
"""
import json, os, re, subprocess, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = os.path.join(ROOT, 'assets', 'icons')
BUCH = os.path.join(ROOT, 'buch', 'bilder')
KI = os.path.join(ROOT, 'assets', 'images', 'ki')
MANIFEST = os.path.join(ROOT, 'assets', 'bilder.json')

THEMES = {
    'buch': dict(bg='#FFFFFF', line='#1A1A1A', soft='#7A7A7A', fill='#EEEEEE', accent='#1A1A1A'),
    'web': dict(bg='#1B2845', line='#D4A574', soft='rgba(247,244,238,0.55)', fill='#243358', accent='#F7F4EE'),
}
# Szenen werden in einem Raum von 1200 × 800 gezeichnet und mittig eingepasst.
W0, H0 = 1200, 800


def icon(name, cx, cy, size, color, px=7):
    raw = open(os.path.join(ICONS, name + '.svg'), encoding='utf-8').read()
    inner = re.search(r'<svg\b[^>]*>(.*)</svg>', raw, re.S).group(1)
    inner = re.sub(r'<!--.*?-->', '', inner, flags=re.S)
    s = size / 24
    sw = px / s  # sichtbare Linienstärke in px, unabhängig von der Größe
    return (f'<g transform="translate({cx - size / 2:.1f},{cy - size / 2:.1f}) scale({s:.4f})" fill="none" '
            f'stroke="{color}" stroke-width="{sw:.3f}" stroke-linecap="round" stroke-linejoin="round">{inner}</g>')


def linie(d, color, px=6, dash=None, fill='none'):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{px}" stroke-linecap="round" '
            f'stroke-linejoin="round"{da}/>')


def socke(x, y, s, t):
    """Einfache Socke als Umriss (oben Bündchen, unten Fuß nach rechts)."""
    d = (f'M{x},{y} h{60*s} v{150*s} q0,{40*s} {40*s},{40*s} h{60*s} q{30*s},0 {30*s},{30*s} '
         f'q0,{30*s} -{30*s},{30*s} h-{110*s} q-{50*s},0 -{50*s},-{50*s} z')
    band = f'M{x},{y+30*s} h{60*s}'
    return linie(d, t['line'], 7, fill=t['fill']) + linie(band, t['line'], 5)


# ------------------------------------------------------------------ Szenen
def glocke(t):
    out = [icon('bell-ring', 430, 400, 330, t['line'], 9)]
    out.append(linie('M640,400 H760', t['soft'], 6, '4 18'))
    for i, y in enumerate((330, 400, 470)):
        out.append(linie(f'M800,{y} q40,-30 80,0 t80,0 t80,0', t['accent'] if i == 1 else t['soft'], 7))
    return out


def morgenpuls(t):
    return [icon('bed', 600, 560, 420, t['soft'], 7), icon('heart-pulse', 600, 250, 260, t['line'], 9)]


def messwerte(t):
    return [icon('activity', 300, 400, 220, t['line'], 8), icon('heart-pulse', 600, 400, 220, t['accent'], 8),
            icon('chart-line', 900, 400, 220, t['line'], 8)]


def anker_hand(t):
    return [icon('hand', 480, 420, 380, t['soft'], 8), icon('anchor', 760, 380, 260, t['line'], 9)]


def socke_timer(t):
    return [socke(330, 220, 1.6, t), icon('timer', 820, 400, 300, t['line'], 9)]


def tracker(t):
    out = [icon('notebook-pen', 300, 400, 300, t['soft'], 8)]
    for i in range(21):
        r, c = divmod(i, 7)
        x, y = 560 + c * 80, 260 + r * 100
        out.append(f'<rect x="{x}" y="{y}" width="56" height="56" rx="8" fill="{t["fill"]}" stroke="{t["line"]}" stroke-width="5"/>')
        if i < 12:
            out.append(linie(f'M{x+14},{y+30} l10,10 l20,-22', t['accent'], 6))
    return out


def ausweg(t):
    return [icon('laptop', 470, 450, 360, t['soft'], 8), icon('sunset', 820, 330, 260, t['line'], 9)]


def schlaf(t):
    return [icon('bed', 560, 520, 420, t['soft'], 7), icon('moon', 840, 230, 200, t['line'], 9),
            icon('headphones', 330, 250, 170, t['line'], 8)]


def zwei_stuehle(t):
    return [icon('armchair', 380, 470, 280, t['line'], 8),
            f'<g transform="translate(1600,0) scale(-1,1)">{icon("armchair", 780, 470, 280, t["line"], 8)}</g>',
            icon('clipboard-list', 600, 220, 160, t['soft'], 7)]


def checkliste(t):
    return [icon('list-checks', 420, 400, 320, t['line'], 9), icon('laptop', 820, 430, 300, t['soft'], 8)]


def sport_leben(t):
    return [icon('footprints', 380, 430, 300, t['line'], 9), linie('M560,600 H1080', t['soft'], 5),
            icon('sunset', 820, 400, 300, t['line'], 9)]


def sprechblasen(t):
    out = []
    for x, offen in ((180, False), (660, True)):
        out.append(linie(f'M{x},180 h360 q30,0 30,30 v220 q0,30 -30,30 h-220 l-60,70 v-70 h-80 q-30,0 -30,-30 '
                         f'v-220 q0,-30 30,-30 z', t['line'], 7, fill=t['fill']))
    # links: vorgegebener Umriss (Ufo-Silhouette) – die gerichtete Frage
    out.append(linie('M250,350 q110,-60 220,0 q-110,40 -220,0 z', t['soft'], 6))
    out.append(linie('M310,330 q50,-70 100,0', t['soft'], 6))
    # rechts: offen, nur ein Fragezeichen – die ungerichtete Frage
    out.append(f'<text x="840" y="370" text-anchor="middle" font-family="Georgia,serif" font-size="170" '
               f'font-weight="700" fill="{t["accent"]}">?</text>')
    return out


def vorübungen(t):
    out = [linie('M380,140 V660', t['soft'], 3, '6 14'), linie('M820,140 V660', t['soft'], 3, '6 14')]
    out.append(icon('hand', 190, 420, 230, t['line'], 8))           # magnetische Finger
    out.append(linie('M150,240 q40,-30 80,0', t['accent'], 6))
    out.append(icon('hand', 540, 300, 170, t['line'], 7))           # Ballon: Hand oben
    out.append(icon('hand', 660, 540, 170, t['line'], 7))           # Buch: Hand unten
    out.append(linie('M540,190 v-60 m-20,20 l20,-20 l20,20', t['accent'], 6))
    out.append(linie('M660,650 v60 m-20,-20 l20,20 l20,-20', t['accent'], 6))
    out.append(icon('hand', 940, 420, 230, t['line'], 8))           # klebende Hände: Handflächen aneinander
    out.append(f'<g transform="translate(2080,0) scale(-1,1)">{icon("hand", 1040, 420, 230, t["line"], 8)}</g>')
    return out


def hand_drop(t):
    return [icon('hand', 600, 260, 240, t['soft'], 8), icon('hand', 600, 470, 240, t['line'], 8),
            linie('M800,230 C900,330 880,520 760,660', t['accent'], 7),
            linie('M745,630 l15,30 l30,-14', t['accent'], 7)]


def haus_regen(t):
    out = [linie('M120,780 L540,470 M1080,780 L660,470', t['soft'], 6),
           icon('house', 600, 380, 260, t['line'], 9),
           f'<rect x="575" y="390" width="50" height="40" fill="{t["accent"]}" opacity="0.6"/>']
    for x in range(160, 1120, 90):
        for y in (80, 220):
            out.append(linie(f'M{x + (y % 3) * 10},{y} l-18,40', t['soft'], 4))
    return out


SZENEN = {
    'blog05-glocke': (glocke, 'Linienzeichnung: eine Glocke, daneben ruhige Wellenlinien – ein Signal und die gelernte Reaktion darauf',
                      'Line drawing: a bell next to calm wave lines – a signal and the learned response to it'),
    'buch-h-k04': (morgenpuls, 'Linienzeichnung: ein Bett, darüber ein Herz mit Pulslinie – den Ruhepuls morgens im Bett messen',
                   'Line drawing: a bed with a heart and pulse line above it – measuring the resting pulse in bed in the morning'),
    'buch-k04': (messwerte, 'Linienzeichnung: drei Symbole nebeneinander – Pulskurve, Herz mit Puls, steigende Linie',
                 'Line drawing: three symbols side by side – pulse curve, heart with pulse, rising chart line'),
    'buch-k05': (anker_hand, 'Linienzeichnung: eine offene Hand neben einem Anker – ein Anker, den du selbst setzt',
                 'Line drawing: an open hand next to an anchor – an anchor you set yourself'),
    'blog07-flatlay': (socke_timer, 'Linienzeichnung: eine Socke neben einer Stoppuhr – das 90-Sekunden-Protokoll',
                       'Line drawing: a sock next to a stopwatch – the 90-second protocol'),
    'buch-h-k06': (socke_timer, 'Linienzeichnung: eine Socke neben einer Stoppuhr – das 90-Sekunden-Protokoll',
                   'Line drawing: a sock next to a stopwatch – the 90-second protocol'),
    'blog07-tracker': (tracker, 'Linienzeichnung: ein Notizbuch neben einem Raster aus 21 Feldern, 12 davon abgehakt',
                       'Line drawing: a notebook next to a grid of 21 boxes, 12 of them ticked'),
    'blog02-ausweg': (ausweg, 'Linienzeichnung: ein Laptop und eine untergehende Sonne – Feierabend',
                      'Line drawing: a laptop and a setting sun – end of the working day'),
    'schlaf-ritual': (schlaf, 'Linienzeichnung: ein Bett, ein Mond und Kopfhörer – das Abendritual vor dem Schlaf',
                      'Line drawing: a bed, a moon and headphones – the evening routine before sleep'),
    'buch-h-k11': (zwei_stuehle, 'Linienzeichnung: zwei Sessel einander zugewandt, darüber ein Klemmbrett mit Liste – das Vorgespräch',
                   'Line drawing: two armchairs facing each other, a clipboard with a list above – the pre-talk'),
    'buch-k11': (checkliste, 'Linienzeichnung: eine abgehakte Liste neben einem Laptop – erst der Rahmen, dann die Technik',
                 'Line drawing: a ticked list next to a laptop – first the frame, then the technique'),
    'buch-k12': (sport_leben, 'Linienzeichnung: Fußspuren auf einer Linie und eine untergehende Sonne – Sport und Alltag',
                 'Line drawing: footprints on a line and a setting sun – sport and everyday life'),
    'KAP01-01': (sprechblasen, 'Zwei Sprechblasen: links mit vorgegebenem Umriss, rechts offen mit einem Fragezeichen – gerichtete und ungerichtete Frage',
                 'Two speech bubbles: one with a preset outline, one open with a question mark – leading and open question'),
    'KAP02-01': (vorübungen, 'Drei Felder mit Händen: Finger, die sich anziehen, eine Hand oben und eine unten, zwei verbundene Hände – die drei Vorübungen',
                 'Three panels with hands: fingers drawing together, one hand up and one down, two joined hands – the three warm-ups'),
    'KAP03-01': (hand_drop, 'Eine Hand liegt auf einer zweiten, ein Bogen zeigt nach unten – der Hand-Drop',
                 'One hand resting on another, an arc pointing downward – the hand drop'),
    'KAP04-01': (haus_regen, 'Ein Weg führt durch leichten Regen zu einem Haus mit hellem Fenster – der Reset-Raum',
                 'A path leads through light rain to a house with a lit window – the reset room'),
}


# Zoom je Szene: die meisten Szenen nutzen nur die Mitte des Zeichenraums
ZOOM = {'KAP02-01': 1.0, 'KAP04-01': 1.0, 'blog07-tracker': 1.05}


def svg(id_, mode, w, h):
    t = THEMES[mode]
    fn, alt_de, _ = SZENEN[id_]
    z = 1.45 if h > w else ZOOM.get(id_, 1.18)
    s = min(w * 0.9 / W0, h * 0.9 / H0) * z
    ox, oy = (w - W0 * s) / 2, (h - H0 * s) / 2
    body = '\n'.join(fn(t))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t" data-generator="illustrationen.py">\n<title id="t">{alt_de}</title>\n<rect width="{w}" height="{h}" fill="{t["bg"]}"/>\n'
            f'<g transform="translate({ox:.1f},{oy:.1f}) scale({s:.4f})">\n{body}\n</g>\n</svg>\n')


def png(svg_path, out, w, h):
    subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(h), svg_path, '-o', out], check=True)


def main(nur=None):
    m = json.load(open(MANIFEST, encoding='utf-8'))
    for b in m['bilder']:
        if b['id'] not in SZENEN or (nur and b['id'] not in nur):
            continue
        id_ = b['id']
        hoch = 'Hochformat' in (b.get('buch') or {}).get('rolle', '') or b['format'].startswith('10 × 12')
        bw, bh = (1181, 1417) if hoch else (1346, 898)
        p = os.path.join(BUCH, id_ + '.svg')
        open(p, 'w', encoding='utf-8').write(svg(id_, 'buch', bw, bh))
        png(p, os.path.join(BUCH, id_ + '.png'), bw, bh)
        Image.open(os.path.join(BUCH, id_ + '.png')).convert('L').save(os.path.join(BUCH, id_ + '.png'), dpi=(300, 300))
        if b['datei'].startswith('assets/images/ki/'):
            ww, wh = (1600, 1200) if b['format'] == '4:3' else (1600, 900)
            p = os.path.join(KI, id_ + '.svg')
            open(p, 'w', encoding='utf-8').write(svg(id_, 'web', ww, wh))
            tmp = os.path.join(KI, id_ + '.tmp.png')
            png(p, tmp, ww, wh)
            im = Image.open(tmp).convert('RGB')
            im.save(os.path.join(KI, id_ + '.webp'), quality=88)
            im.resize((800, round(800 * wh / ww)), Image.LANCZOS).save(os.path.join(KI, id_ + '-800.webp'), quality=85)
            os.remove(tmp)
        _, alt_de, alt_en = SZENEN[id_]
        b.update(status='fertig', typ='Illustration (SVG aus Code)', alt_de=alt_de, alt_en=alt_en,
                 quelle='scripts/illustrationen.py', lizenz='eigene Grafik (Icons: Lucide, ISC)',
                 lizenz_status='geklärt', abgerufen_am='2026-12-06')
        print('fertig:', id_)
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
        f.write('\n')


if __name__ == '__main__':
    main(set(sys.argv[1:]) or None)
