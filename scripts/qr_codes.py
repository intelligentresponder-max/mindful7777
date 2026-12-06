#!/usr/bin/env python3
"""QR-Codes aus marketing/qr-register.json erzeugen (Einträge mit "erzeugen": true).

Legt je Eintrag an: assets/images/qr/qr-ID.svg (Druck, Vektor), qr-ID.png (1200 px),
qr-ID-druck.png (Karte mit Titel, Kurzlink, Tagline) und trägt sie in assets/bilder.json ein.
Farbe Mitternachtsblau #1B2845 auf Weiß, Fehlerkorrektur Q. Prüft jeden Code mit OpenCV, wenn vorhanden.

  pip install qrcode pillow --break-system-packages
  python3 scripts/qr_codes.py
"""
import json, os, sys
import qrcode, qrcode.image.svg
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'marketing', 'qr-register.json')
OUT = os.path.join(ROOT, 'assets', 'images', 'qr')
MANIFEST = os.path.join(ROOT, 'assets', 'bilder.json')
NAVY, GOLD_DUNKEL, GRAU = (27, 40, 69), (139, 90, 43), (85, 96, 122)
TAGLINE = 'WHY NOT? BE THE CHANGE.'


def schrift(gr, fett=False):
    for pfad in ['/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf']:
        if os.path.exists(pfad):
            f = ImageFont.truetype(pfad, gr)
            try:
                f.set_variation_by_axes([14, 700 if fett else 400])
            except Exception:
                pass
            return f
    name = 'DejaVuSans-Bold.ttf' if fett else 'DejaVuSans.ttf'
    try:
        return ImageFont.truetype(name, gr)
    except OSError:
        return ImageFont.load_default()


def code(url):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=10, border=4)
    q.add_data(url)
    q.make(fit=True)
    return q


def pruefen(png, url):
    try:
        import cv2
    except ImportError:
        return 'nicht geprüft (OpenCV fehlt)'
    wert = cv2.QRCodeDetector().detectAndDecode(cv2.imread(png))[0]
    if wert != url:
        sys.exit(f'FEHLER: {png} liest „{wert}“ statt {url}')
    return 'geprüft'


def manifest_eintrag(eid, datei, fmt, alt_de, alt_en):
    return {"id": eid, "bereich": "web", "datei": datei, "format": fmt, "status": "fertig",
            "alt_de": alt_de, "alt_en": alt_en, "bildunterschrift_de": "", "bildunterschrift_en": "",
            "quelle": "eigener QR-Code (scripts/qr_codes.py, marketing/qr-register.json)",
            "lizenz": "eigene Grafik", "lizenz_status": "geklärt", "fotograf": "", "abgerufen_am": "",
            "verwendung": "druck", "seiten": []}


def main():
    reg = json.load(open(REG, encoding='utf-8'))
    basis = reg['basis']
    os.makedirs(OUT, exist_ok=True)
    neu = []
    for e in reg['eintraege']:
        if not e.get('erzeugen'):
            continue
        url = basis + e['kurzlink']
        kurz = url.replace('https://', '').rstrip('/')
        q = code(url)
        name = 'qr-' + e['id']
        svg = q.make_image(image_factory=qrcode.image.svg.SvgPathImage, fill_color='#1B2845', back_color='white')
        svg.save(os.path.join(OUT, name + '.svg'))
        img = q.make_image(fill_color=NAVY, back_color='white').convert('RGB').resize((1200, 1200), Image.NEAREST)
        png = os.path.join(OUT, name + '.png')
        img.save(png)
        karte = Image.new('RGB', (1400, 1840), 'white')
        karte.paste(img.resize((1100, 1100), Image.NEAREST), (150, 110))
        d = ImageDraw.Draw(karte)
        for text, f, farbe, y in [(e['titel'], schrift(60, True), NAVY, 1330), (kurz, schrift(34), GRAU, 1430),
                                  (TAGLINE, schrift(30), GOLD_DUNKEL, 1530)]:
            w = d.textlength(text, font=f)
            if w > 1320:
                f = schrift(int(f.size * 1320 / w), f is not None and text == e['titel'])
                w = d.textlength(text, font=f)
            d.text(((1400 - w) / 2, y), text, font=f, fill=farbe)
        karte.save(os.path.join(OUT, name + '-druck.png'))
        status = pruefen(png, url)
        print(f'{name}: {url} – {status}')
        de, en = f'QR-Code: {e["titel"]}', f'QR code: {e["titel"]}'
        neu += [manifest_eintrag(name, f'assets/images/qr/{name}.svg', '', de, en),
                manifest_eintrag(name + '-png', f'assets/images/qr/{name}.png', '1200 × 1200', de, en),
                manifest_eintrag(name + '-druck', f'assets/images/qr/{name}-druck.png', '1400 × 1840',
                                 de + ' (Druckfassung)', en + ' (print version)')]
    m = json.load(open(MANIFEST, encoding='utf-8'))
    liste = m if isinstance(m, list) else m['bilder']
    vorhanden = {b['id'] for b in liste}
    for b in neu:
        if b['id'] in vorhanden:
            for i, alt in enumerate(liste):
                if alt['id'] == b['id']:
                    liste[i] = b
        else:
            liste.append(b)
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
        f.write('\n')


if __name__ == '__main__':
    main()
