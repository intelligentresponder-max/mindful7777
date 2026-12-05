#!/usr/bin/env python3
"""PNG/JPG → WebP für mindful7777 (1600 px + 800 px).

    python3 .claude/skills/website-update/scripts/png_zu_webp.py BILD.png ID [--buch]

Schreibt assets/images/ki/ID.webp (max. 1600 px breit) und ID-800.webp.
Mit --buch zusätzlich buch/bilder/ID.png in Graustufen (für den S/W-Druck).
Braucht Pillow (pip install pillow).
"""
import os
import re
import sys

from PIL import Image, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2:
        sys.exit(__doc__)
    src, bid = args
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]*', bid):
        sys.exit('ID nur aus Buchstaben, Ziffern und Bindestrichen, z. B. blog05-glocke')
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    out = os.path.join(ROOT, 'assets', 'images', 'ki')
    os.makedirs(out, exist_ok=True)
    for w, name in ((1600, f'{bid}.webp'), (800, f'{bid}-800.webp')):
        x = im.copy()
        if x.width > w:
            x = x.resize((w, round(x.height * w / x.width)), Image.LANCZOS)
        x.save(os.path.join(out, name), 'WEBP', quality=85, method=6)
        print('geschrieben:', os.path.relpath(os.path.join(out, name), ROOT), x.size)
    if '--buch' in sys.argv:
        bd = os.path.join(ROOT, 'buch', 'bilder')
        os.makedirs(bd, exist_ok=True)
        ImageOps.grayscale(im).save(os.path.join(bd, f'{bid}.png'), dpi=(300, 300))
        print('geschrieben:', f'buch/bilder/{bid}.png (Graustufen, 300 dpi)')
    print('Nächster Schritt: assets/bilder.json (status fertig, Lizenz) und ggf. assets/bild-slots.js (FERTIG)')


if __name__ == '__main__':
    main()
