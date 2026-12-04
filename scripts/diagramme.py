#!/usr/bin/env python3
"""mindful7777 · Diagramme als SVG aus Code

Diagramme werden nicht als KI-Bild erzeugt, sondern hier gezeichnet: scharf im Druck,
in Graustufen sauber, ohne Lizenzrisiko. Jedes Diagramm gibt es in zwei Fassungen:

  buch  →  buch/bilder/<id>.svg          Schwarz/Grau auf Weiß, 11,4 × 6 cm (1346 × 709 px bei 300 dpi),
                                         deutsche Beschriftung, Linien ≥ 0,5 pt
  web   →  assets/images/ki/<web-id>.svg Gold/Beige auf Mitternachtsblau, 1600 × 900,
                                         nur sprachneutrale Beschriftung (Zahlen, Hz);
                                         die Worte stehen zweisprachig in der Bildunterschrift (assets/bilder.json)

    python3 scripts/diagramme.py          # alle SVGs schreiben
    node scripts/buch-export.mjs          # danach: PNG 300 dpi + PDF (Buch), WebP 1600/800 (Web), Icon-PNGs (Kindle)

Icons in den Diagrammen: Lucide (ISC), aus assets/icons/.
"""
import math
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON_DIR = os.path.join(ROOT, 'assets', 'icons')

THEMES = {
    'buch': dict(bg='#FFFFFF', fg='#111111', muted='#6B6B6B', light='#BDBDBD', accent='#111111', fill='#EFEFEF',
                 font='DM Sans, Helvetica, Arial, sans-serif', serif='Playfair Display, Georgia, serif'),
    'web': dict(bg='#1B2845', fg='#F7F4EE', muted='rgba(247,244,238,0.55)', light='rgba(247,244,238,0.25)',
                accent='#D4A574', fill='#243358',
                font='DM Sans, Helvetica, Arial, sans-serif', serif='Playfair Display, Georgia, serif'),
}
SIZE = {'buch': (1346, 709), 'web': (1600, 900)}
# Linienstärke: 0,5 pt = 0,176 mm; bei 1346 px auf 114 mm sind das ≈ 2,1 px → Mindestwert 3 px
STROKE = {'buch': 4, 'web': 4}


def icon(name, x, y, size, color, sw=2):
    raw = open(os.path.join(ICON_DIR, name + '.svg'), encoding='utf-8').read()
    inner = re.search(r'<svg\b[^>]*>(.*)</svg>', raw, re.S).group(1)
    inner = re.sub(r'<!--.*?-->', '', inner, flags=re.S)
    inner = re.sub(r'\s*\n\s*', '', inner)
    s = size / 24
    return (f'<g transform="translate({x - size / 2:.1f},{y - size / 2:.1f}) scale({s:.4f})" fill="none" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{inner}</g>')


def text(x, y, t, c, size, anchor='middle', weight=400, font=None, th=None):
    f = font or th['font']
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-family="{f}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{t}</text>')


def wrap(svg_body, mode, title, desc):
    w, h = SIZE[mode]
    th = THEMES[mode]
    dims = 'width="114mm" height="60mm"' if mode == 'buch' else f'width="{w}" height="{h}"'
    if mode == 'buch':
        # Druck: 1 px = 114 mm / 1346 ≈ 0,085 mm. 3 px ≈ 0,72 pt → keine Linie unter 0,5 pt
        svg_body = re.sub(r'stroke-width="2"', 'stroke-width="3"', svg_body)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {dims} role="img" '
            f'aria-labelledby="t d">\n<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n'
            f'<rect width="{w}" height="{h}" fill="{th["bg"]}"/>\n{svg_body}\n</svg>\n')


# ---------------------------------------------------------------- Diagramme

def atemkurve(mode):
    th, (w, h), sw = THEMES[mode], SIZE[mode], STROKE[mode]
    left, right, top, base = w * .07, w * .95, h * .18, h * .74
    span = right - left
    secs = 30  # 3 Zyklen à 10 s
    pts = []
    for i in range(0, 601):
        t = secs * i / 600
        c = t % 10
        v = (1 - math.cos(math.pi * c / 4)) / 2 if c < 4 else (1 + math.cos(math.pi * (c - 4) / 6)) / 2
        pts.append((left + span * t / secs, base - (base - top) * v))
    path = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    b = [f'<line x1="{left}" y1="{base}" x2="{right}" y2="{base}" stroke="{th["light"]}" stroke-width="2"/>']
    for s in range(secs + 1):
        x = left + span * s / secs
        b.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{base + (14 if s % 10 == 0 else 7)}" '
                 f'stroke="{th["muted"]}" stroke-width="2"/>')
        if s % 10 == 0:
            b.append(text(x, base + 44, f'{s} s', th['muted'], 26, th=th))
    b.append(f'<path d="{path}" fill="none" stroke="{th["accent"]}" stroke-width="{sw + 2}" stroke-linecap="round"/>')
    for k in range(3):
        x0 = left + span * (10 * k) / secs
        xi, xe = x0 + span * 2 / secs, x0 + span * 7 / secs
        if mode == 'buch':
            b.append(text(xi, top - 22, 'ein 4 s', th['fg'], 30, weight=600, th=th))
            b.append(text(xe, base - 28, 'aus 6 s', th['fg'], 30, weight=600, th=th))
        else:
            b.append(text(xi, top - 22, '↑ 4 s', th['fg'], 34, weight=600, th=th))
            b.append(text(xe, base - 28, '↓ 6 s', th['fg'], 34, weight=600, th=th))
    if mode == 'buch':
        b.append(text(left, h - 20, 'Ausatmen länger als Einatmen: 6 Atemzüge pro Minute', th['muted'], 26, 'start', th=th))
    return wrap('\n'.join(b), mode, 'Atemkurve 4-6' if mode == 'buch' else '4-6 breathing curve',
                'Drei Atemzüge: 4 Sekunden einatmen, 6 Sekunden ausatmen.' if mode == 'buch'
                else 'Three breaths: inhale 4 seconds, exhale 6 seconds.')


SCHRITTE = [('armchair', 'Moment fixieren'), ('wind', '4-6-Atmung'), ('hand', 'Die Geste'),
            ('audio-waveform', 'Theta-Moment'), ('repeat', 'Wiederholen')]


def fuenf_schritte(mode):
    th, (w, h), sw = THEMES[mode], SIZE[mode], STROKE[mode]
    n, y, r = 5, h * .44, h * .13
    xs = [w * (.12 + .19 * i) for i in range(n)]
    b = [f'<line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="{th["light"]}" stroke-width="{sw}"/>']
    for i, (ic, label) in enumerate(SCHRITTE):
        x = xs[i]
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{th["fill"]}" stroke="{th["accent"]}" stroke-width="{sw}"/>')
        b.append(icon(ic, x, y, r * 1.0, th['accent'], 1.8))
        b.append(text(x, y - r - 26, str(i + 1), th['accent'], 40, weight=700, font=th['serif'], th=th))
        if mode == 'buch':
            b.append(text(x, y + r + 50, label, th['fg'], 30, weight=600, th=th))
    if mode == 'buch':
        b.append(text(w / 2, h - 30, 'Gesamtdauer etwa 90 Sekunden · täglich, 21 Tage lang', th['muted'], 26, th=th))
    else:
        b.append(text(w / 2, h * .86, '≈ 90 s', th['muted'], 34, th=th))
    return wrap('\n'.join(b), mode, 'Die 5 Schritte des Sock-Anchor-Protokolls' if mode == 'buch'
                else 'The 5 steps of the Sock-Anchor protocol',
                'Moment fixieren, 4-6-Atmung, Geste, Theta-Moment, Wiederholen.' if mode == 'buch'
                else 'Set the moment, 4-6 breathing, gesture, theta moment, repeat.')


def beta_theta(mode):
    th, (w, h), sw = THEMES[mode], SIZE[mode], STROKE[mode]
    left, right, mid = w * .05, w * .95, h * .47
    span = right - left
    pts, phase = [], 0.0
    steps = 2400
    for i in range(steps + 1):
        u = i / steps
        f = 46 * (1 - u) ** 2.2 + 4.5            # Wellen pro Breite: schnell → langsam
        amp = h * (.07 + .17 * u ** 1.3)          # klein → groß
        phase += 2 * math.pi * f / steps
        pts.append((left + span * u, mid - amp * math.sin(phase)))
    path = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    b = [f'<path d="{path}" fill="none" stroke="{th["accent"]}" stroke-width="{sw - 1}" stroke-linejoin="round"/>']
    zones = [(.0, .38, 'Beta', '13–30 Hz'), (.38, .66, 'Alpha', '8–13 Hz'), (.66, 1.0, 'Theta', '4–8 Hz')]
    for a, z, name, hz in zones:
        x = left + span * (a + z) / 2
        if a > 0:
            xa = left + span * a
            b.append(f'<line x1="{xa:.1f}" y1="{h * .14}" x2="{xa:.1f}" y2="{h * .80}" stroke="{th["light"]}" '
                     f'stroke-width="2" stroke-dasharray="8 10"/>')
        b.append(text(x, h * .88, name, th['fg'], 36, weight=700, th=th))
        b.append(text(x, h * .96, hz, th['muted'], 28, th=th))
    return wrap('\n'.join(b), mode, 'Von Beta über Alpha zu Theta' if mode == 'buch' else 'From beta through alpha to theta',
                'Eine Linie geht von schnellen, kleinen Beta-Wellen über Alpha in langsame, große Theta-Wellen über.'
                if mode == 'buch' else 'A line shifting from fast, small beta waves through alpha into slow, wide theta waves.')


STACK = [('sunrise', 'Morgen-Stack'), ('target', 'Präsenz-Reset'), ('wind', 'Atem-Protokoll'),
         ('laptop', 'Input-Fenster'), ('dumbbell', 'Bewegungs-Reset'), ('moon', 'Schlaf-Anker'),
         ('sliders-horizontal', 'Kalibrierung')]


def stack_7(mode):
    th, (w, h), sw = THEMES[mode], SIZE[mode], STROKE[mode]
    r = h * .11
    pos = [(w * (.14 + .24 * i), h * .27) for i in range(4)] + [(w * (.26 + .24 * i), h * .66) for i in range(3)]
    b = []
    for (x, y), (ic, label) in zip(pos, STACK):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{th["fill"]}" stroke="{th["accent"]}" stroke-width="{sw}"/>')
        b.append(icon(ic, x, y, r * 1.05, th['accent'], 1.8))
        if mode == 'buch':
            b.append(text(x, y + r + 40, label, th['fg'], 28, weight=600, th=th))
    return wrap('\n'.join(b), mode, 'Der 7-Protokolle-Stack', 'Sieben Symbole: Morgen-Stack, Präsenz-Reset, '
                'Atem-Protokoll, Input-Fenster, Bewegungs-Reset, Schlaf-Anker, Kalibrierung.')


def hrv_tabelle(mode):
    th, (w, h) = THEMES[mode], SIZE[mode]
    cols = [('Tag', .06), ('Datum', .12), ('Ruhepuls', .15), ('HRV (ms)', .14), ('Anspannung 1–10', .2), ('Durchgänge', .15), ('Notiz', .17)]
    x0, y0, rh = w * .03, h * .06, h * .112
    b, x = [], x0
    tw = sum(c[1] for c in cols) * w * .94 / .99
    b.append(f'<rect x="{x0}" y="{y0}" width="{tw:.1f}" height="{rh:.1f}" fill="{th["fill"]}"/>')
    xs = []
    for name, frac in cols:
        cw = w * .94 * frac / .99
        xs.append(x)
        b.append(text(x + 14, y0 + rh * .64, name, th['fg'], 26, 'start', 700, th=th))
        x += cw
    xs.append(x)
    for r in range(8):
        y = y0 + rh * (r + 1)
        b.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{th["fg"]}" stroke-width="{2 if r else 3}"/>')
        if r < 7:
            b.append(text(x0 + 14, y + rh * .64, str(r + 1), th['muted'], 26, 'start', th=th))
    for xv in xs:
        b.append(f'<line x1="{xv:.1f}" y1="{y0}" x2="{xv:.1f}" y2="{y0 + rh * 8:.1f}" stroke="{th["light"]}" stroke-width="2"/>')
    b.append(f'<rect x="{x0}" y="{y0}" width="{x - x0:.1f}" height="{rh * 8:.1f}" fill="none" stroke="{th["fg"]}" stroke-width="3"/>')
    return wrap('\n'.join(b), mode, 'HRV-Tabelle zum Ausfüllen', 'Leere Tabelle für 7 Tage: Datum, Ruhepuls, HRV (RMSSD), '
                'Anspannung 1–10, Anker-Durchgänge, Notiz.')


def einundzwanzig(mode):
    th, (w, h), sw = THEMES[mode], SIZE[mode], STROKE[mode]
    b = []
    bx, by, gap = w * .1, h * .12, 16
    cell = min((w * .86 - 6 * gap) / 7, (h * .78 - 2 * gap) / 3)
    for wk in range(3):
        y = by + wk * (cell + gap)
        b.append(text(bx - 24, y + cell * .58, f'Woche {wk + 1}', th['muted'], 26, 'end', th=th))
        for d in range(7):
            x = bx + d * (cell + gap)
            n = wk * 7 + d + 1
            b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="10" fill="none" '
                     f'stroke="{th["fg"]}" stroke-width="{sw - 1}"/>')
            b.append(text(x + 16, y + 38, str(n), th['fg'], 28, 'start', 700, th=th))
    return wrap('\n'.join(b), mode, '21-Tage-Raster', 'Raster mit 21 Feldern in drei Wochen zum Abhaken der täglichen Durchgänge.')


def vagus(mode):
    th, (w, h), sw = THEMES[mode], SIZE[mode], STROKE[mode]
    s = h / 709
    cx = w * (.30 if mode == 'buch' else .36)
    head = f'<circle cx="{cx:.1f}" cy="{95 * s:.1f}" r="{58 * s:.1f}" fill="none" stroke="{th["light"]}" stroke-width="{sw}"/>'
    torso = (f'<path d="M{cx - 28 * s:.1f},{150 * s:.1f} L{cx - 30 * s:.1f},{190 * s:.1f} '
             f'C{cx - 150 * s:.1f},{205 * s:.1f} {cx - 165 * s:.1f},{260 * s:.1f} {cx - 160 * s:.1f},{420 * s:.1f} '
             f'L{cx - 140 * s:.1f},{660 * s:.1f} M{cx + 28 * s:.1f},{150 * s:.1f} L{cx + 30 * s:.1f},{190 * s:.1f} '
             f'C{cx + 150 * s:.1f},{205 * s:.1f} {cx + 165 * s:.1f},{260 * s:.1f} {cx + 160 * s:.1f},{420 * s:.1f} '
             f'L{cx + 140 * s:.1f},{660 * s:.1f}" fill="none" stroke="{th["light"]}" stroke-width="{sw}" stroke-linecap="round"/>')
    stations = [('Hirnstamm', cx, 120 * s), ('Kehlkopf', cx + 6 * s, 185 * s), ('Lunge', cx - 70 * s, 300 * s),
                ('Herz', cx + 25 * s, 345 * s), ('Magen', cx - 35 * s, 450 * s), ('Darm', cx + 10 * s, 560 * s)]
    nerve = (f'<path d="M{cx:.1f},{120 * s:.1f} C{cx + 10 * s:.1f},{170 * s:.1f} {cx:.1f},{220 * s:.1f} {cx - 10 * s:.1f},{260 * s:.1f} '
             f'S{cx - 60 * s:.1f},{290 * s:.1f} {cx - 70 * s:.1f},{300 * s:.1f} M{cx - 10 * s:.1f},{260 * s:.1f} '
             f'C{cx + 10 * s:.1f},{300 * s:.1f} {cx + 25 * s:.1f},{330 * s:.1f} {cx + 25 * s:.1f},{345 * s:.1f} '
             f'M{cx - 10 * s:.1f},{260 * s:.1f} C{cx - 30 * s:.1f},{360 * s:.1f} {cx - 40 * s:.1f},{420 * s:.1f} {cx - 35 * s:.1f},{450 * s:.1f} '
             f'C{cx - 30 * s:.1f},{500 * s:.1f} {cx + 10 * s:.1f},{520 * s:.1f} {cx + 10 * s:.1f},{560 * s:.1f}" '
             f'fill="none" stroke="{th["accent"]}" stroke-width="{sw + 1}" stroke-linecap="round"/>')
    b = [head, torso, nerve]
    for i, (name, x, y) in enumerate(stations):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{11 * s:.1f}" fill="{th["accent"]}"/>')
        lx = w * (.55 if mode == 'buch' else .56)
        ly = h * (.14 + .14 * i)
        b.append(f'<line x1="{x + 14 * s:.1f}" y1="{y:.1f}" x2="{lx - 16:.1f}" y2="{ly - 9:.1f}" stroke="{th["light"]}" stroke-width="2"/>')
        label = f'{i + 1}  {name}' if mode == 'buch' else str(i + 1)
        b.append(text(lx, ly, label, th['fg'], 32, 'start', 600, th=th))
    return wrap('\n'.join(b), mode, 'Verlauf des Vagus-Nervs' if mode == 'buch' else 'Path of the vagus nerve',
                'Schema: der Vagus-Nerv verläuft vom Hirnstamm über Kehlkopf, Lunge und Herz bis zu Magen und Darm.'
                if mode == 'buch' else 'Schematic: the vagus nerve runs from the brainstem past larynx, lungs and heart to stomach and gut.')


def reiz_reset(mode):
    th, (w, h), sw = THEMES[mode], SIZE[mode], STROKE[mode]
    panels = [('Vorher', [('anchor', None), ('arrow-right', None), ('circle-help', None)], 'Reiz → keine feste Reaktion'),
              ('Kopplung (21 Tage)', [('anchor', None), ('plus', None), ('wind', None)], 'Reiz + ruhiger Zustand'),
              ('Danach', [('anchor', None), ('arrow-right', None), ('rotate-ccw', None)], 'Reiz allein → Reset')]
    b = []
    pw = w * .30
    for i, (head, icons, sub) in enumerate(panels):
        x0 = w * .025 + i * (pw + w * .0375)
        b.append(f'<rect x="{x0:.1f}" y="{h * .08:.1f}" width="{pw:.1f}" height="{h * .84:.1f}" rx="18" fill="none" '
                 f'stroke="{th["fg"] if i == 2 else th["light"]}" stroke-width="{sw if i == 2 else 3}"/>')
        b.append(text(x0 + pw / 2, h * .2, head, th['fg'], 32, weight=700, th=th))
        for j, (ic, _) in enumerate(icons):
            big = ic not in ('arrow-right', 'plus')
            b.append(icon(ic, x0 + pw * (.2 + .3 * j), h * .5, 92 if big else 56, th['accent'] if big else th['muted'], 1.8))
        b.append(text(x0 + pw / 2, h * .8, sub, th['muted'], 26, th=th))
    return wrap('\n'.join(b), mode, 'Vom Reiz zum Reset', 'Drei Felder: vorher löst der Reiz nichts Festes aus; '
                '21 Tage wird er mit einem ruhigen Zustand gekoppelt; danach löst der Reiz allein den Reset aus.')


# id → (Funktion, Web-ID oder None)
DIAGRAMME = {
    'buch-d-atemkurve': (atemkurve, 'blog03-atmung'),
    'buch-d-5-schritte': (fuenf_schritte, 'blog07-schritte'),
    'buch-d-beta-theta': (beta_theta, 'blog01-wellen'),
    'buch-d-stack-7': (stack_7, None),
    'buch-d-hrv-tabelle': (hrv_tabelle, None),
    'buch-d-21-tage': (einundzwanzig, None),
    'buch-d-vagus': (vagus, 'blog03-vagus'),
    'buch-d-reiz-reset': (reiz_reset, None),
}


def main():
    os.makedirs(os.path.join(ROOT, 'buch', 'bilder'), exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'assets', 'images', 'ki'), exist_ok=True)
    n = 0
    for did, (fn, web) in DIAGRAMME.items():
        open(os.path.join(ROOT, 'buch', 'bilder', did + '.svg'), 'w', encoding='utf-8').write(fn('buch'))
        n += 1
        if web:
            open(os.path.join(ROOT, 'assets', 'images', 'ki', web + '.svg'), 'w', encoding='utf-8').write(fn('web'))
            n += 1
    print(f'{n} SVGs geschrieben (buch/bilder/, assets/images/ki/)')


if __name__ == '__main__':
    main()
