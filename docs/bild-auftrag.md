# Bild-Auftrag mindful7777

_Automatisch erzeugt von `scripts/bild_prompts.py` aus `assets/bilder.json` – nicht von Hand ändern._

## So trägst du ein fertiges Bild ein

1. Bild erzeugen (KI-Prompt unten) oder Foto machen bzw. kostenlos herunterladen (Suchlinks unten).
2. Datei hochladen und die **ID** nennen (z. B. „blog05-glocke“). Den Rest erledigt Claude: WebP 1600/800 px, Graustufen-Fassung fürs Buch, Eintrag in `assets/bilder.json` und `assets/bild-slots.js`.
3. Bei Stock-Fotos: Link zur Bildseite mitschicken (für Lizenz und Fotograf).

## Stand

- **105** Bilder fertig, **69** warten auf ein KI-Bild, Foto oder SVG, **12** vorhandene Bilder mit ungeklärter Herkunft.
- Buch: **26** Bilder geplant oder fertig, davon **8** fertig (Diagramme).

## Lizenzen (vor jeder Nutzung live prüfen)

Unsplash, Pexels und Pixabay erlauben in der Regel kommerzielle Nutzung ohne Namensnennung, aber keinen unveränderten Weiterverkauf des Bildes. Das Buch ist kein Weiterverkauf. Trotzdem vor jeder Nutzung die aktuelle Lizenz des Anbieters lesen und mit Datum in assets/bilder.json eintragen (abgerufen_am). Openverse zeigt CC-Bilder: Lizenz je Bild prüfen, CC BY verlangt Namensnennung. Wikimedia Commons nur für Sachmotive, Lizenz je Bild. Fürs Cover lieber ein KI-Bild oder ein eigenes Foto, damit niemand anderes dasselbe Motiv nutzt.

---

## 1. Buch: „Blick ins Buch“ (Kapitel 1–3) – zuerst

Diese Seiten (und das Cover) sehen Käufer bei Amazon vor dem Kauf. Hier bringen Bilder die meisten Verkäufe.

Schon fertig: `buch-d-reiz-reset` (Kap. 1/5), `buch-d-beta-theta` (Kap. 2), `buch-d-vagus` (Kap. 3), `buch-d-atemkurve` (Kap. 3/9). Noch offen:

### `VORWORT-01` · KI-Illustration · buch

- **Buch:** `buch/bilder/VORWORT-01.png` · Prolog · 1346 × 757 px bei 300 dpi · Graustufen · Umschlag
- **Alt DE:** Goldene Taschenuhr wird zum Scheibenwischer, der Regentropfen als Gedanken von einer blauen Scheibe wischt
- **Alt EN:** Golden pocket watch turning into a wiper that clears raindrops, symbolising thoughts, from a blue window
- **Hinweis:** Langfassung Alt-Text (Doc): Goldene Taschenuhr schwingt vor einer regennassen, mitternachtsblauen Autoscheibe und wird zum Scheibenwischer, der Regentropfen als Symbol für Gedanken wegwischt. ID und Prompt von André (Script-Buch-Doc, 05.12.2026).

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Golden pocket watch on a chain swinging in an arc, the arc morphing into a car windscreen wiper sweeping across a rain-covered window; raindrops on the left, clear dry glass on the right; calm.  Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-cover` · Foto-Cover · beides

- **Buch:** `buch/bilder/buch-cover.pdf` · Cover · laut KDP-Cover-Rechner bei 300 dpi · Farbe (Hochglanz) · Umschlag
- **Alt DE:** Buchcover „Reset on Demand“ von André Schwarz
- **Alt EN:** Book cover “Reset on Demand” by André Schwarz
- **Hinweis:** Foto-Cover laut docs/buch/gliederung.md: Foto im oberen Zwei-Drittel, Navy-Band unten mit Titel. Lieber eigenes Foto oder KI-Bild, kein Stockfoto (Exklusivität). Erkennbare Personen nur mit Model-Release. André wählt das Foto aus. Danach cover in assets/buch-config.js eintragen.

**Motiv wählt André** (eigenes Foto bevorzugt). Danach Datei hochladen und die ID nennen.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog05-glocke` · KI-Foto · beides

- **Web:** `assets/images/ki/blog05-glocke.webp` · 16:9 · 1600 × 900 px (dazu `blog05-glocke-800.webp` für srcset)
- **Buch:** `buch/bilder/blog05-glocke.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 1 „Kein Zufall: Ruhe als Reflex“
- **Alt DE:** Alte Messingglocke auf dunkelblauem Untergrund als Symbol für Pawlows Experiment
- **Alt EN:** Vintage brass bell on a dark blue surface, a nod to Pavlov's experiment
- **Hinweis:** Pawlow ohne Hund – die Glocke reicht als Symbol.

KI-Prompt (Web):
```text
Still-life photo of a single vintage brass desk bell on a matte midnight blue surface, soft side light creating a gold highlight, minimal composition, lots of empty space. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```
KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Still-life photo of a single vintage brass desk bell on a matte midnight blue surface, soft side light creating a gold highlight, minimal composition, lots of empty space. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: brass bell · desk bell · vintage bell dark background

[Unsplash](https://unsplash.com/s/photos/brass-bell) · [Pexels](https://www.pexels.com/search/brass%20bell/) · [Pixabay](https://pixabay.com/images/search/brass%20bell/) · [Openverse](https://openverse.org/search/image?q=brass+bell&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

## 2. Buch: weitere Kapitel

### `buch-h-k04` · KI-Foto · buch

- **Buch:** `buch/bilder/buch-h-k04.png` · Hochformat · 1181 × 1417 px bei 300 dpi · Graustufen · Kap. 4 „Messbar machen: Ruhepuls, HRV und dein Ausgangswert“
- **Alt DE:** Person sitzt morgens auf der Bettkante und liest den Ruhepuls am Handgelenk ab
- **Alt EN:** Person sitting on the edge of the bed in the morning reading their resting pulse on the wrist
- **Hinweis:** Kapitel 4: Ausgangswert messen. Gesicht nicht frontal.

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Portrait-format photo of an adult sitting on the edge of a bed in the morning, looking at a smartwatch on the wrist, face turned away, soft window light, calm. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 5:6.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: checking smartwatch morning · edge of bed morning · resting heart rate

[Unsplash](https://unsplash.com/s/photos/checking-smartwatch-morning) · [Pexels](https://www.pexels.com/search/checking%20smartwatch%20morning/) · [Pixabay](https://pixabay.com/images/search/checking%20smartwatch%20morning/) · [Openverse](https://openverse.org/search/image?q=checking+smartwatch+morning&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-k04` · KI-Foto · buch

- **Buch:** `buch/bilder/buch-k04.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 4 „Messbar machen: Ruhepuls, HRV und dein Ausgangswert“
- **Alt DE:** Brustgurt und Smartwatch mit HRV-Anzeige auf einem Holztisch am Morgen
- **Alt EN:** Chest strap and smartwatch showing HRV on a wooden table in the morning
- **Hinweis:** Kapitel 4 „Messbar machen“. Display-Werte unlesbar oder als echte eigene Messung.

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Still-life photo of a heart-rate chest strap and a smartwatch showing a simple HRV line graph, lying on a light wooden table, soft morning window light, a glass of water. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: heart rate chest strap · smartwatch table morning · fitness tracker table

[Unsplash](https://unsplash.com/s/photos/heart-rate-chest-strap) · [Pexels](https://www.pexels.com/search/heart%20rate%20chest%20strap/) · [Pixabay](https://pixabay.com/images/search/heart%20rate%20chest%20strap/) · [Openverse](https://openverse.org/search/image?q=heart+rate+chest+strap&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-k05` · KI-Foto · buch

- **Buch:** `buch/bilder/buch-k05.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 5 „Vom Reiz zum Reset: Konditionierung für dich“
- **Alt DE:** Hand legt sich um ein Stoffarmband am anderen Handgelenk, ruhiges Licht
- **Alt EN:** A hand closing around a fabric wristband on the other wrist, calm light
- **Hinweis:** Kapitel 5: Der Anker ist frei wählbar – hier ein Armband statt Socke.

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Close-up photo of one hand gently closing around a plain fabric wristband on the other wrist, neutral sleeve, soft side light, calm and deliberate gesture, plain background. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: hand wristband · fabric bracelet wrist · hand gesture closeup

[Unsplash](https://unsplash.com/s/photos/hand-wristband) · [Pexels](https://www.pexels.com/search/hand%20wristband/) · [Pixabay](https://pixabay.com/images/search/hand%20wristband/) · [Openverse](https://openverse.org/search/image?q=hand+wristband&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog07-flatlay` · KI-Foto · beides

- **Web:** `assets/images/ki/blog07-flatlay.webp` · 16:9 · 1600 × 900 px (dazu `blog07-flatlay-800.webp` für srcset)
- **Buch:** `buch/bilder/blog07-flatlay.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 6 „Das Sock-Anchor-Protokoll: 90 Sekunden, Schritt für Schritt“
- **Alt DE:** Flatlay: gefaltete weiße Socken neben einem Smartphone mit 90-Sekunden-Timer
- **Alt EN:** Flat lay: folded white socks next to a smartphone showing a 90-second timer
- **Hinweis:** Key Visual des Protokolls. Timer-Ziffern „1:30“ ggf. nachträglich einsetzen.

KI-Prompt (Web):
```text
Top-down flat lay on midnight blue linen: a pair of neatly folded white crew socks next to a smartphone showing a minimal countdown timer screen, a small gold detail, lots of negative space. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```
KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Top-down flat lay on midnight blue linen: a pair of neatly folded white crew socks next to a smartphone showing a minimal countdown timer screen, a small gold detail, lots of negative space. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: white socks flat lay · smartphone timer · folded socks

[Unsplash](https://unsplash.com/s/photos/white-socks-flat-lay) · [Pexels](https://www.pexels.com/search/white%20socks%20flat%20lay/) · [Pixabay](https://pixabay.com/images/search/white%20socks%20flat%20lay/) · [Openverse](https://openverse.org/search/image?q=white+socks+flat+lay&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-h-k06` · KI-Foto · buch

- **Buch:** `buch/bilder/buch-h-k06.png` · Hochformat · 1181 × 1417 px bei 300 dpi · Graustufen · Kap. 6 „Das Sock-Anchor-Protokoll: 90 Sekunden, Schritt für Schritt“
- **Alt DE:** Hand stoppt einen Küchentimer bei 90 Sekunden, daneben eine weiße Socke
- **Alt EN:** A hand stopping a kitchen timer at 90 seconds, a white sock beside it
- **Hinweis:** Kapitel 6 „Sock-Anchor-Protokoll“. Timer-Anzeige ggf. nachträglich auf 1:30 setzen.

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Portrait-format still life: a hand pressing the button of a simple kitchen timer, a plain white sock lying beside it on a dark table, soft directional light. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 5:6.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: kitchen timer hand · kitchen timer · white sock table

[Unsplash](https://unsplash.com/s/photos/kitchen-timer-hand) · [Pexels](https://www.pexels.com/search/kitchen%20timer%20hand/) · [Pixabay](https://pixabay.com/images/search/kitchen%20timer%20hand/) · [Openverse](https://openverse.org/search/image?q=kitchen+timer+hand&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog07-tracker` · KI-Foto · beides

- **Web:** `assets/images/ki/blog07-tracker.webp` · 4:3 · 1600 × 1200 px (dazu `blog07-tracker-800.webp` für srcset)
- **Buch:** `buch/bilder/blog07-tracker.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 7 „21 Tage Konditionierung – und was tun, wenn es hakt“
- **Alt DE:** Notizbuch mit 21-Tage-Raster und Häkchen, daneben weiße Socken
- **Alt EN:** Notebook with a 21-day grid and check marks, white socks beside it
- **Hinweis:** Konditionierungsphase 14–21 Tage sichtbar machen.

KI-Prompt (Web):
```text
Editorial photo of an open notebook with a hand-drawn 21-day habit grid, the first days ticked with a gold pen, a pair of white socks beside it on a dark desk. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```
KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Editorial photo of an open notebook with a hand-drawn 21-day habit grid, the first days ticked with a gold pen, a pair of white socks beside it on a dark desk. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: habit tracker notebook · 21 day challenge journal · checklist notebook

[Unsplash](https://unsplash.com/s/photos/habit-tracker-notebook) · [Pexels](https://www.pexels.com/search/habit%20tracker%20notebook/) · [Pixabay](https://pixabay.com/images/search/habit%20tracker%20notebook/) · [Openverse](https://openverse.org/search/image?q=habit+tracker+notebook&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog02-ausweg` · KI-Foto · beides

- **Web:** `assets/images/ki/blog02-ausweg.webp` · 4:3 · 1600 × 1200 px (dazu `blog02-ausweg-800.webp` für srcset)
- **Buch:** `buch/bilder/blog02-ausweg.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 9 „Fokus und Stress: Morgen-Stack, Präsenz-Reset, Atem-Protokoll, Input-Fenster“
- **Alt DE:** Hand klappt am Abend einen Laptop zu, warmes Licht
- **Alt EN:** A hand closing a laptop lid in the evening, warm light
- **Hinweis:** Der bewusste Wechsel aus dem Beta-Modus.

KI-Prompt (Web):
```text
Close-up editorial photo of a hand gently closing a laptop lid on a wooden desk, evening, warm gold lamp light, calm mood, shallow depth of field. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```
KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Close-up editorial photo of a hand gently closing a laptop lid on a wooden desk, evening, warm gold lamp light, calm mood, shallow depth of field. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: closing laptop · laptop lid hand · evening desk lamp

[Unsplash](https://unsplash.com/s/photos/closing-laptop) · [Pexels](https://www.pexels.com/search/closing%20laptop/) · [Pixabay](https://pixabay.com/images/search/closing%20laptop/) · [Openverse](https://openverse.org/search/image?q=closing+laptop&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `schlaf-ritual` · KI-Foto · beides

- **Web:** `assets/images/ki/schlaf-ritual.webp` · 16:9 · 1600 × 900 px (dazu `schlaf-ritual-800.webp` für srcset)
- **Buch:** `buch/bilder/schlaf-ritual.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 10 „Erholung: Bewegungs-Reset und Schlaf-Anker“
- **Alt DE:** Abendliches Schlafritual: gemachtes Bett, gedimmtes Licht, Kopfhörer und weiße Socken
- **Alt EN:** Evening sleep ritual: made bed, dimmed light, headphones and white socks
- **Hinweis:** „Dein Abend-Ritual in 5 Schritten“.

KI-Prompt (Web):
```text
Editorial interior photo of a calm bedroom at night: neatly made bed with beige linen, a single warm bedside lamp, wireless earbuds case and folded white socks on the nightstand, deep blue shadows. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```
KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Editorial interior photo of a calm bedroom at night: neatly made bed with beige linen, a single warm bedside lamp, wireless earbuds case and folded white socks on the nightstand, deep blue shadows. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: bedroom night lamp · made bed evening · bedside table night

[Unsplash](https://unsplash.com/s/photos/bedroom-night-lamp) · [Pexels](https://www.pexels.com/search/bedroom%20night%20lamp/) · [Pixabay](https://pixabay.com/images/search/bedroom%20night%20lamp/) · [Openverse](https://openverse.org/search/image?q=bedroom+night+lamp&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-h-k11` · KI-Foto · buch

- **Buch:** `buch/bilder/buch-h-k11.png` · Hochformat · 1181 × 1417 px bei 300 dpi · Graustufen · Kap. 11 „Rahmen vor Technik: Pre-Talk, Set-Up, Induktion“
- **Alt DE:** Zwei Stühle einander zugewandt, auf einem Tisch ein Notizblock mit Stift
- **Alt EN:** Two chairs facing each other, a notepad and pen on a small table
- **Hinweis:** Kapitel 11: Pre-Talk – Rahmen vor Technik. Keine Personen nötig.

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Portrait-format interior photo of two simple chairs facing each other in a calm room, a small side table with a notepad and pen, daylight, nobody in the frame. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 5:6.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: two chairs facing · empty consultation room · notepad side table

[Unsplash](https://unsplash.com/s/photos/two-chairs-facing) · [Pexels](https://www.pexels.com/search/two%20chairs%20facing/) · [Pixabay](https://pixabay.com/images/search/two%20chairs%20facing/) · [Openverse](https://openverse.org/search/image?q=two+chairs+facing&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-k11` · KI-Foto · buch

- **Buch:** `buch/bilder/buch-k11.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 11 „Rahmen vor Technik: Pre-Talk, Set-Up, Induktion“
- **Alt DE:** Ausgedruckte Checkliste mit Häkchen neben einem aufgeklappten Laptop
- **Alt EN:** Printed checklist with ticks next to an open laptop
- **Hinweis:** Kapitel 11 „Rahmen vor Technik“: Pre-Talk und Set-Up als Checkliste. Text unlesbar halten.

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Top-down photo of a printed checklist on a clipboard with a few items ticked in pen, next to an open laptop and a cup of tea on a tidy desk, daylight. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: checklist clipboard laptop · planning desk checklist · clipboard pen

[Unsplash](https://unsplash.com/s/photos/checklist-clipboard-laptop) · [Pexels](https://www.pexels.com/search/checklist%20clipboard%20laptop/) · [Pixabay](https://pixabay.com/images/search/checklist%20clipboard%20laptop/) · [Openverse](https://openverse.org/search/image?q=checklist+clipboard+laptop&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-k12` · KI-Foto · buch

- **Buch:** `buch/bilder/buch-k12.png` · Kapitelauftakt · 1346 × 898 px bei 300 dpi · Graustufen · Kap. 12 „Im Sport, im Alltag, fürs Leben“
- **Alt DE:** Startblock auf einer Laufbahn, daneben eine Fensterbank im Abendlicht
- **Alt EN:** Starting block on a running track beside a window sill in evening light
- **Hinweis:** Kapitel 12: Sport und Alltag. Alternativ zwei Einzelbilder.

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Diptych photo: left a single starting block on an empty running track in morning light, right a quiet window sill with a mug in warm evening light, matching tones. Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: starting block track · window sill evening light · running track morning

[Unsplash](https://unsplash.com/s/photos/starting-block-track) · [Pexels](https://www.pexels.com/search/starting%20block%20track/) · [Pixabay](https://pixabay.com/images/search/starting%20block%20track/) · [Openverse](https://openverse.org/search/image?q=starting+block+track&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `KAP01-01` · KI-Illustration · buch

- **Buch:** `buch/bilder/KAP01-01.png` · Kapitelauftakt · 1346 × 757 px bei 300 dpi · Graustufen · Kap. 13 „Sprache in Trance und der sichere Rahmen (Hausregeln)“
- **Alt DE:** Zwei Sprechblasen: links mit vorgegebenem Raumschiff-Umriss, rechts offen mit goldenem Fragezeichen
- **Alt EN:** Two speech bubbles: one with a preset spaceship outline, one open with a gold question mark
- **Hinweis:** Gerichtete gegen ungerichtete Frage in Trance (Kapitel 13). ID und Prompt von André (Script-Buch-Doc, 05.12.2026).

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Two speech bubbles side by side on midnight blue: the left one already contains a grey spaceship outline, the right one is empty except for a single gold question mark; minimalist line art.  Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `KAP02-01` · KI-Illustration · buch

- **Buch:** `buch/bilder/KAP02-01.png` · Kapitelauftakt · 1346 × 757 px bei 300 dpi · Graustufen · Kap. 14 „Set-Up: Vorübungen und Suggestibilitätstests“
- **Alt DE:** Drei Vorübungen: magnetische Finger, Hände auf verschiedener Höhe mit Buch und Ballon, verschränkte Hände
- **Alt EN:** Three pre-exercises: magnetic fingers, hands at different heights with book and balloon, interlocked hands
- **Hinweis:** Suggestibilitätstests aus Kapitel 14. ID und Prompt von André (Script-Buch-Doc, 05.12.2026).

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Triptych of three panels: two index fingers with a thin gold line drawing them together; two outstretched hands at different heights, one holding a heavy book, the other tied to a balloon; two interlocked hands with a soft gold outline; gold line art, minimalist.  Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `KAP03-01` · KI-Illustration · buch

- **Buch:** `buch/bilder/KAP03-01.png` · Kapitelauftakt · 1346 × 757 px bei 300 dpi · Graustufen · Kap. 15 „Schnellinduktion: Der Hand-Drop (+ Drei-Atemzüge)“
- **Alt DE:** Eine Hand liegt auf einer zweiten, eine goldene Linie zeigt das Absinken beim Hand-Drop
- **Alt EN:** One hand resting on another, a gold line showing the drop of the hand-drop induction
- **Hinweis:** Hand-Drop-Induktion aus Kapitel 15. ID und Prompt von André (Script-Buch-Doc, 05.12.2026).

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
One hand resting flat on top of another hand, the lower hand slipping away, a single gold motion line curving downward; gold and beige accents, sense of dropping into calm.  Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `KAP04-01` · KI-Illustration · buch

- **Buch:** `buch/bilder/KAP04-01.png` · Kapitelauftakt · 1346 × 757 px bei 300 dpi · Graustufen · Kap. 16 „Vertiefung: Wärmewelle, Countdown, Reset-Raum“
- **Alt DE:** Kleines Haus mit warm leuchtenden Fenstern am Ende eines regennassen Wegs in der Dämmerung
- **Alt EN:** Small house with warmly lit windows at the end of a rain-wet path at dusk
- **Hinweis:** Reset-Raum aus Kapitel 16. ID und Prompt von André (Script-Buch-Doc, 05.12.2026).

KI-Prompt (Buch, Schwarz-Weiß-Druck):
```text
Small house with warm golden glowing windows at the end of a rain-wet path at dusk, soft rain, midnight blue sky, gold and beige highlights, calm.  Style: black-and-white editorial photograph for a printed book, strong light-dark contrast, clear shapes, deep blacks and clean whites, no colour gradients that turn muddy grey in print, plain uncluttered background, no text, no logos. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Graustufen-Test bestanden (Bild in Graustufen ansehen: Motiv bleibt klar, nichts versumpft)
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

## 3. Website

### `blog01-praxis` · KI-Foto · web

- **Web:** `assets/images/ki/blog01-praxis.webp` · 4:3 · 1600 × 1200 px (dazu `blog01-praxis-800.webp` für srcset)
- **Alt DE:** Person liegt abends mit geschlossenen Augen auf dem Sofa, weiße Socken, Smartwatch am Handgelenk
- **Alt EN:** Person lying on a sofa in the evening, eyes closed, white socks, smartwatch on the wrist
- **Hinweis:** Ruhe on demand im Alltag – kein Studio, echtes Wohnzimmer. Gesicht nicht frontal.

KI-Prompt (Web):
```text
Editorial photo of an adult lying relaxed on a dark blue sofa in a dim living room at dusk, eyes closed, face partly turned away, wearing plain white crew socks, a smartwatch on the wrist, warm gold lamp light from the side. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: relaxing sofa evening · person resting eyes closed · white socks sofa

[Unsplash](https://unsplash.com/s/photos/relaxing-sofa-evening) · [Pexels](https://www.pexels.com/search/relaxing%20sofa%20evening/) · [Pixabay](https://pixabay.com/images/search/relaxing%20sofa%20evening/) · [Openverse](https://openverse.org/search/image?q=relaxing+sofa+evening&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog02-abend` · KI-Foto · web

- **Web:** `assets/images/ki/blog02-abend.webp` · 16:9 · 1600 × 900 px (dazu `blog02-abend-800.webp` für srcset)
- **Alt DE:** Schreibtisch spät abends: offener Laptop, Handy mit Benachrichtigungen, kalter Kaffee
- **Alt EN:** Desk late at night: open laptop, phone full of notifications, cold coffee
- **Hinweis:** Symbol für „Kopf schaltet nicht ab“: Beta im Dauerlauf.

KI-Prompt (Web):
```text
Top-down editorial photo of a cluttered desk late at night: open laptop with cold blue screen light, smartphone lighting up with notifications, half-empty coffee cup, a wristwatch showing 23:40, one warm gold desk lamp. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: desk at night laptop · phone notifications night · late night work desk

[Unsplash](https://unsplash.com/s/photos/desk-at-night-laptop) · [Pexels](https://www.pexels.com/search/desk%20at%20night%20laptop/) · [Pixabay](https://pixabay.com/images/search/desk%20at%20night%20laptop/) · [Openverse](https://openverse.org/search/image?q=desk+at+night+laptop&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog04-rhythmus` · Diagramm · web

- **Web:** `assets/images/ki/blog04-rhythmus.webp` · 16:9 · 1600 × 900 px (dazu `blog04-rhythmus-800.webp` für srcset)
- **Alt DE:** Cortisol-Tageskurve: morgens hoch, abends niedrig, dazu eine Stress-Kurve, die abends oben bleibt
- **Alt EN:** Daily cortisol curve: high in the morning, low in the evening, plus a stress curve that stays high at night
- **Hinweis:** Achse 6–24 Uhr, Labels „gesund“ und „Dauerstress“ selbst setzen. Keine exakten Messwerte erfinden.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog04-abend` · KI-Foto · web

- **Web:** `assets/images/ki/blog04-abend.webp` · 4:3 · 1600 × 1200 px (dazu `blog04-abend-800.webp` für srcset)
- **Alt DE:** Abendroutine: gedimmtes Licht, Handy liegt umgedreht, Person dehnt sich
- **Alt EN:** Evening routine: dimmed light, phone face down, person stretching
- **Hinweis:** Gegensteuern = bewusste Pausen, Licht runter, Bildschirm weg.

KI-Prompt (Web):
```text
Editorial photo of an evening wind-down: a smartphone lying face down on a side table, dimmed warm lamp, an adult in the background doing a slow stretch on a rug, white socks, calm atmosphere. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: evening routine stretching · phone face down · dim living room

[Unsplash](https://unsplash.com/s/photos/evening-routine-stretching) · [Pexels](https://www.pexels.com/search/evening%20routine%20stretching/) · [Pixabay](https://pixabay.com/images/search/evening%20routine%20stretching/) · [Openverse](https://openverse.org/search/image?q=evening+routine+stretching&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog05-anker` · KI-Foto · web

- **Web:** `assets/images/ki/blog05-anker.webp` · 4:3 · 1600 × 1200 px (dazu `blog05-anker-800.webp` für srcset)
- **Alt DE:** Nahaufnahme: Hände ziehen langsam eine weiße Socke über den Fuß
- **Alt EN:** Close-up: hands slowly pulling a white sock over a foot
- **Hinweis:** Der Anker-Reiz in Großaufnahme. Hände anatomisch prüfen!

KI-Prompt (Web):
```text
Close-up editorial photo of two hands slowly pulling a plain white crew sock over a bare foot, seated on a sofa edge, warm evening light, focus on the fabric texture. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: putting on socks · white sock foot · hands sock closeup

[Unsplash](https://unsplash.com/s/photos/putting-on-socks) · [Pexels](https://www.pexels.com/search/putting%20on%20socks/) · [Pixabay](https://pixabay.com/images/search/putting%20on%20socks/) · [Openverse](https://openverse.org/search/image?q=putting+on+socks&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog06-modi` · Illustration · web

- **Web:** `assets/images/ki/blog06-modi.webp` · 16:9 · 1600 × 900 px (dazu `blog06-modi-800.webp` für srcset)
- **Alt DE:** Zwei Modi des Nervensystems: links scharfe, schnelle Linien, rechts ruhige, weiche Linien
- **Alt EN:** Two modes of the nervous system: sharp fast lines on the left, calm soft lines on the right
- **Hinweis:** Sympathikus | Parasympathikus. Labels selbst setzen.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog06-umschalten` · KI-Foto · web

- **Web:** `assets/images/ki/blog06-umschalten.webp` · 4:3 · 1600 × 1200 px (dazu `blog06-umschalten-800.webp` für srcset)
- **Alt DE:** Athlet sitzt nach dem Training mit geschlossenen Augen auf einer Bank und atmet ruhig
- **Alt EN:** Athlete sitting on a bench after training, eyes closed, breathing calmly
- **Hinweis:** Erholung als aktiver Schritt – nicht erschöpft, sondern bewusst ruhig.

KI-Prompt (Web):
```text
Editorial photo of an athlete sitting on a gym bench after training, towel around the neck, eyes closed, slow breathing, blurred dark gym background, warm rim light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: athlete resting bench · gym recovery breathing · after workout calm

[Unsplash](https://unsplash.com/s/photos/athlete-resting-bench) · [Pexels](https://www.pexels.com/search/athlete%20resting%20bench/) · [Pixabay](https://pixabay.com/images/search/athlete%20resting%20bench/) · [Openverse](https://openverse.org/search/image?q=athlete+resting+bench&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog08-zweites` · KI-Foto · web

- **Web:** `assets/images/ki/blog08-zweites.webp` · 4:3 · 1600 × 1200 px (dazu `blog08-zweites-800.webp` für srcset)
- **Alt DE:** Drei Generationen nebeneinander, alle in weißen Sneakern und weißen Socken
- **Alt EN:** Three generations side by side, all wearing white sneakers and white socks
- **Hinweis:** Thema Generationen-Konflikt, ohne Gesichter.

KI-Prompt (Web):
```text
Editorial fashion photo cropped at knee height: three pairs of legs side by side — a teenager, an adult and an older person — all wearing white sneakers and white crew socks, urban pavement, warm evening light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: white sneakers socks · legs white sneakers group · street style socks

[Unsplash](https://unsplash.com/s/photos/white-sneakers-socks) · [Pexels](https://www.pexels.com/search/white%20sneakers%20socks/) · [Pixabay](https://pixabay.com/images/search/white%20sneakers%20socks/) · [Openverse](https://openverse.org/search/image?q=white+sneakers+socks&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog09-profil` · KI-Foto · web

- **Web:** `assets/images/ki/blog09-profil.webp` · 16:9 · 1600 × 900 px (dazu `blog09-profil-800.webp` für srcset)
- **Alt DE:** Tablet mit einem kurzen Fragebogen auf einem ruhigen Schreibtisch
- **Alt EN:** Tablet showing a short questionnaire on a calm desk
- **Hinweis:** Onboarding/Trance-Profil: ruhig, professionell, kein Formular-Stress.

KI-Prompt (Web):
```text
Editorial photo of a tablet lying on a tidy dark desk showing a clean, minimal questionnaire layout, a pen and a glass of water beside it, soft morning light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: tablet questionnaire · tablet on desk · calm workspace tablet

[Unsplash](https://unsplash.com/s/photos/tablet-questionnaire) · [Pexels](https://www.pexels.com/search/tablet%20questionnaire/) · [Pixabay](https://pixabay.com/images/search/tablet%20questionnaire/) · [Openverse](https://openverse.org/search/image?q=tablet+questionnaire&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog09-sinne` · Illustration · web

- **Web:** `assets/images/ki/blog09-sinne.webp` · 16:9 · 1600 × 900 px (dazu `blog09-sinne-800.webp` für srcset)
- **Alt DE:** Drei Symbole für die Sinneskanäle: Sehen, Hören, Fühlen
- **Alt EN:** Three icons for the sensory channels: seeing, hearing, feeling
- **Hinweis:** Visuell · Auditiv · Kinästhetisch. Beschriftung selbst.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog10-atem` · KI-Foto · web

- **Web:** `assets/images/ki/blog10-atem.webp` · 4:3 · 1600 × 1200 px (dazu `blog10-atem-800.webp` für srcset)
- **Alt DE:** Person sitzt am offenen Fenster und atmet ruhig aus
- **Alt EN:** Person sitting by an open window, breathing out calmly
- **Hinweis:** Zur Atemübung – leise, freundlich, nicht dramatisch.

KI-Prompt (Web):
```text
Editorial photo of an adult sitting on a windowsill by an open window at dusk, shoulders relaxed, exhaling slowly, face turned towards the window, soft gold light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: open window breathing · person by window · calm morning window

[Unsplash](https://unsplash.com/s/photos/open-window-breathing) · [Pexels](https://www.pexels.com/search/open%20window%20breathing/) · [Pixabay](https://pixabay.com/images/search/open%20window%20breathing/) · [Openverse](https://openverse.org/search/image?q=open+window+breathing&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `blog11-karte` · Diagramm · web

- **Web:** `assets/images/ki/blog11-karte.webp` · 3:2 · 1600 × 1067 px (dazu `blog11-karte-800.webp` für srcset)
- **Alt DE:** Notfallkarte im Scheckkartenformat mit fünf Akutschritten
- **Alt EN:** Credit-card-sized emergency card with five acute steps
- **Hinweis:** Zum Ausdrucken: Inhalt der „Notfallkarte“ aus dem Artikel 1:1 übernehmen. Text selbst setzen.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `sportler-visualisierung` · KI-Foto · web

- **Web:** `assets/images/ki/sportler-visualisierung.webp` · 16:9 · 1600 × 900 px (dazu `sportler-visualisierung-800.webp` für srcset)
- **Alt DE:** Sportlerin sitzt vor dem Start mit geschlossenen Augen und visualisiert den Lauf
- **Alt EN:** Athlete sitting before the start with eyes closed, visualising the race
- **Hinweis:** Visualisierung vor dem Wettkampf.

KI-Prompt (Web):
```text
Editorial sports photo of a runner sitting on the track before a race, eyes closed, hands resting on knees, empty stadium blurred behind, early morning light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: athlete eyes closed · focus before race · athlete concentration

[Unsplash](https://unsplash.com/s/photos/athlete-eyes-closed) · [Pexels](https://www.pexels.com/search/athlete%20eyes%20closed/) · [Pixabay](https://pixabay.com/images/search/athlete%20eyes%20closed/) · [Openverse](https://openverse.org/search/image?q=athlete+eyes+closed&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `recovery-zeitleiste` · Diagramm · web

- **Web:** `assets/images/ki/recovery-zeitleiste.webp` · 16:9 · 1600 × 900 px (dazu `recovery-zeitleiste-800.webp` für srcset)
- **Alt DE:** Zeitleiste der Regeneration nach dem Training
- **Alt EN:** Recovery timeline after training
- **Hinweis:** Phasen und Zeiten exakt aus dem Abschnitt „Die Zeitleiste der Regeneration“ übernehmen.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `socken-aufbau` · KI-Foto · web

- **Web:** `assets/images/ki/socken-aufbau.webp` · 4:3 · 1600 × 1200 px (dazu `socken-aufbau-800.webp` für srcset)
- **Alt DE:** Weiße Socke liegt bereit auf einem gefalteten Handtuch neben einem Glas Wasser
- **Alt EN:** A white sock laid out on a folded towel next to a glass of water
- **Hinweis:** „So baust du den Anker auf“ – Vorbereitung, Ritual.

KI-Prompt (Web):
```text
Minimal still life: a single white crew sock laid flat on a folded beige towel, a glass of water beside it, on a midnight blue bedside table, soft lamp light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: white sock towel · socks and water glass · minimal still life socks

[Unsplash](https://unsplash.com/s/photos/white-sock-towel) · [Pexels](https://www.pexels.com/search/white%20sock%20towel/) · [Pixabay](https://pixabay.com/images/search/white%20sock%20towel/) · [Openverse](https://openverse.org/search/image?q=white+sock+towel&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `stressreset-techniken` · Illustration · web

- **Web:** `assets/images/ki/stressreset-techniken.webp` · 16:9 · 1600 × 900 px (dazu `stressreset-techniken-800.webp` für srcset)
- **Alt DE:** Drei Techniken des 3-Minuten-Resets als Symbole
- **Alt EN:** The three techniques of the 3-minute reset as icons
- **Hinweis:** Icons an die drei Techniken im Artikel anpassen.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `theta-regeneration` · KI-Foto · web

- **Web:** `assets/images/ki/theta-regeneration.webp` · 4:3 · 1600 × 1200 px (dazu `theta-regeneration-800.webp` für srcset)
- **Alt DE:** Person liegt nach dem Sport mit Kopfhörern entspannt auf einer Matte
- **Alt EN:** Person lying relaxed on a mat after training, wearing headphones
- **Hinweis:** Theta für Regeneration – Audio-Session nach dem Training.

KI-Prompt (Web):
```text
Editorial photo from above of an athlete lying on a dark exercise mat after training, over-ear headphones on, eyes closed, arms loose, white socks, warm low light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: lying on yoga mat headphones · rest after workout · relaxation mat

[Unsplash](https://unsplash.com/s/photos/lying-on-yoga-mat-headphones) · [Pexels](https://www.pexels.com/search/lying%20on%20yoga%20mat%20headphones/) · [Pixabay](https://pixabay.com/images/search/lying%20on%20yoga%20mat%20headphones/) · [Openverse](https://openverse.org/search/image?q=lying+on+yoga+mat+headphones&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `remote-session` · KI-Foto · web

- **Web:** `assets/images/ki/remote-session.webp` · 16:9 · 1600 × 900 px (dazu `remote-session-800.webp` für srcset)
- **Alt DE:** Person sitzt zu Hause mit Kopfhörern im Sessel vor einem Laptop mit Videocall
- **Alt EN:** Person at home in an armchair with headphones, in front of a laptop video call
- **Hinweis:** Fernsitzung realistisch: zu Hause, ungestört, gute Kopfhörer.

KI-Prompt (Web):
```text
Editorial photo of an adult sitting comfortably in an armchair at home, over-ear headphones on, a laptop on a small table showing a blurred video call, soft evening light, calm and private atmosphere. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: video call armchair headphones · online session home · laptop video call

[Unsplash](https://unsplash.com/s/photos/video-call-armchair-headphones) · [Pexels](https://www.pexels.com/search/video%20call%20armchair%20headphones/) · [Pixabay](https://pixabay.com/images/search/video%20call%20armchair%20headphones/) · [Openverse](https://openverse.org/search/image?q=video+call+armchair+headphones&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `remote-technik` · KI-Foto · web

- **Web:** `assets/images/ki/remote-technik.webp` · 4:3 · 1600 × 1200 px (dazu `remote-technik-800.webp` für srcset)
- **Alt DE:** Technik für die Fernsitzung: Laptop, Kopfhörer, Handy-Ständer, Glas Wasser
- **Alt EN:** Remote session gear: laptop, headphones, phone stand, glass of water
- **Hinweis:** Checkliste der technischen Voraussetzungen.

KI-Prompt (Web):
```text
Top-down flat lay on a dark desk: closed laptop, over-ear headphones, a phone on a small stand, a glass of water and a notepad, neat arrangement, gold accent light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: laptop headphones desk · home office setup · phone stand desk

[Unsplash](https://unsplash.com/s/photos/laptop-headphones-desk) · [Pexels](https://www.pexels.com/search/laptop%20headphones%20desk/) · [Pixabay](https://pixabay.com/images/search/laptop%20headphones%20desk/) · [Openverse](https://openverse.org/search/image?q=laptop+headphones+desk&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `fern-plattform` · KI-Foto · web

- **Web:** `assets/images/ki/fern-plattform.webp` · 16:9 · 1600 × 900 px (dazu `fern-plattform-800.webp` für srcset)
- **Alt DE:** Ruhiger Arbeitsplatz mit Laptop, auf dem ein Videocall-Fenster offen ist
- **Alt EN:** Quiet workspace with a laptop showing an open video call window
- **Hinweis:** Keine echten Plattform-Logos zeigen.

KI-Prompt (Web):
```text
Editorial photo of a quiet home workspace in the evening: a laptop on a wooden desk showing a generic video call interface (blurred, no brand), a plant, a warm lamp, a closed door in the background. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: video call laptop · quiet home office · laptop on desk

[Unsplash](https://unsplash.com/s/photos/video-call-laptop) · [Pexels](https://www.pexels.com/search/video%20call%20laptop/) · [Pixabay](https://pixabay.com/images/search/video%20call%20laptop/) · [Openverse](https://openverse.org/search/image?q=video+call+laptop&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `fern-vorgespraech` · KI-Foto · web

- **Web:** `assets/images/ki/fern-vorgespraech.webp` · 4:3 · 1600 × 1200 px (dazu `fern-vorgespraech-800.webp` für srcset)
- **Alt DE:** Vorgespräch: ausgedruckte Checkliste und Stift neben dem Laptop
- **Alt EN:** Pre-talk: printed checklist and pen next to the laptop
- **Hinweis:** Sicherheit beginnt im Pre-Talk: Rahmen klären, Fragen beantworten, Vertrauen aufbauen – erst dann die Induktion.

KI-Prompt (Web):
```text
Close-up editorial photo of a printed one-page checklist with a few ticked boxes and a pen, next to a laptop and a cup of tea, soft daylight, trustworthy and calm. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: checklist laptop · clipboard pen desk · planning notes laptop

[Unsplash](https://unsplash.com/s/photos/checklist-laptop) · [Pexels](https://www.pexels.com/search/checklist%20laptop/) · [Pixabay](https://pixabay.com/images/search/checklist%20laptop/) · [Openverse](https://openverse.org/search/image?q=checklist+laptop&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `fern-reichweite` · Illustration · web

- **Web:** `assets/images/ki/fern-reichweite.webp` · 16:9 · 1600 × 900 px (dazu `fern-reichweite-800.webp` für srcset)
- **Alt DE:** Gepunktete Weltkarte mit feinen Verbindungslinien
- **Alt EN:** Dotted world map with fine connecting lines
- **Hinweis:** Startpunkt Frankfurt/Mitteleuropa.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `erfolg-athlet` · KI-Foto · web

- **Web:** `assets/images/ki/erfolg-athlet.webp` · 16:9 · 1600 × 900 px (dazu `erfolg-athlet-800.webp` für srcset)
- **Alt DE:** Athlet im Spielertunnel kurz vor dem Einlauf, Augen geschlossen, Kopfhörer
- **Alt EN:** Athlete in the players’ tunnel just before walking out, eyes closed, headphones
- **Hinweis:** Kein echter Verein/Spieler erkennbar.

KI-Prompt (Web):
```text
Cinematic editorial photo of an athlete standing in a dim stadium tunnel just before walking out, headphones around the neck, eyes closed, bright pitch light at the end of the tunnel, back-lit silhouette. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: athlete tunnel · athlete headphones focus · stadium tunnel

[Unsplash](https://unsplash.com/s/photos/athlete-tunnel) · [Pexels](https://www.pexels.com/search/athlete%20tunnel/) · [Pixabay](https://pixabay.com/images/search/athlete%20tunnel/) · [Openverse](https://openverse.org/search/image?q=athlete+tunnel&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `erfolg-kreislauf` · Diagramm · web

- **Web:** `assets/images/ki/erfolg-kreislauf.webp` · 1:1 · 1600 × 1600 px (dazu `erfolg-kreislauf-800.webp` für srcset)
- **Alt DE:** Erfolgskreislauf in vier Schritten: Tiefenentspannung, mentale Stärke, bessere Erholung, Leistung
- **Alt EN:** Success cycle in four steps: deep relaxation, mental strength, better recovery, performance
- **Hinweis:** Labels: 01 Tiefenentspannung · 02 Mentale Stärke · 03 Bessere Erholung · 04 Leistung.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `selbsthypnose-haltung` · KI-Foto · web

- **Web:** `assets/images/ki/selbsthypnose-haltung.webp` · 16:9 · 1600 × 900 px (dazu `selbsthypnose-haltung-800.webp` für srcset)
- **Alt DE:** Person sitzt aufrecht auf einem Stuhl, Augen geschlossen, Hände auf den Oberschenkeln
- **Alt EN:** Person sitting upright on a chair, eyes closed, hands resting on the thighs
- **Hinweis:** Selbsthypnose = aufrecht, wach, fokussiert (nicht schlafend).

KI-Prompt (Web):
```text
Editorial photo of an adult sitting upright on a simple chair in a calm room, feet flat on the floor, hands resting on the thighs, eyes closed, morning light through a window, minimal interior. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: person sitting eyes closed chair · upright sitting relaxation · calm seated person

[Unsplash](https://unsplash.com/s/photos/person-sitting-eyes-closed-chair) · [Pexels](https://www.pexels.com/search/person%20sitting%20eyes%20closed%20chair/) · [Pixabay](https://pixabay.com/images/search/person%20sitting%20eyes%20closed%20chair/) · [Openverse](https://openverse.org/search/image?q=person+sitting+eyes+closed+chair&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `selbsthypnose-ablauf` · Diagramm · web

- **Web:** `assets/images/ki/selbsthypnose-ablauf.webp` · 16:9 · 1600 × 900 px (dazu `selbsthypnose-ablauf-800.webp` für srcset)
- **Alt DE:** Ablauf der ersten Selbsthypnose in fünf Phasen mit Minutenangaben
- **Alt EN:** Flow of the first self-hypnosis in five phases with minutes
- **Hinweis:** Vorbereitung 2 Min · Atem als Anker 3 Min · Vertiefung/Körperscan 3 Min · Suggestion 2 Min · Rückführung 1 Min.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `hypnose-mythen` · KI-Foto · web

- **Web:** `assets/images/ki/hypnose-mythen.webp` · 16:9 · 1600 × 900 px (dazu `hypnose-mythen-800.webp` für srcset)
- **Alt DE:** Taschenuhr an einer Kette liegt still auf dem Tisch
- **Alt EN:** A pocket watch on a chain lying still on a table
- **Hinweis:** Mythos „Pendeluhr“ – bewusst ruhend, nicht schwingend.

KI-Prompt (Web):
```text
Still-life photo of an old pocket watch with its chain lying motionless and flat on a dark blue table, soft gold highlight, symbolising that the swinging-watch cliché is set aside. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: pocket watch · pocket watch chain table · vintage watch

[Unsplash](https://unsplash.com/s/photos/pocket-watch) · [Pexels](https://www.pexels.com/search/pocket%20watch/) · [Pixabay](https://pixabay.com/images/search/pocket%20watch/) · [Openverse](https://openverse.org/search/image?q=pocket+watch&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `hypnose-phasen` · Diagramm · web

- **Web:** `assets/images/ki/hypnose-phasen.webp` · 16:9 · 1600 × 900 px (dazu `hypnose-phasen-800.webp` für srcset)
- **Alt DE:** Die vier Phasen einer geführten Hypnose als Treppe nach unten und wieder hinauf
- **Alt EN:** The four phases of a guided hypnosis as a staircase down and back up
- **Hinweis:** Phasen laut Artikel: Induktion · Vertiefung · Suggestionen · Ausleitung. Davor im Live-Setting: Pre-Talk und Set-Up (Rapport, kleine Vorübungen).

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `sport-start` · KI-Foto · web

- **Web:** `assets/images/ki/sport-start.webp` · 16:9 · 1600 × 900 px (dazu `sport-start-800.webp` für srcset)
- **Alt DE:** Sprinterin im Startblock, fokussierter Blick nach vorn
- **Alt EN:** Sprinter in the starting blocks, focused gaze ahead
- **Hinweis:** Mentale Stärke = Fokus unter Druck.

KI-Prompt (Web):
```text
Low-angle editorial sports photo of a sprinter in the starting blocks on a dark track, intense calm focus, early evening stadium light, shallow depth of field. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: sprinter starting blocks · track start · sprint start

[Unsplash](https://unsplash.com/s/photos/sprinter-starting-blocks) · [Pexels](https://www.pexels.com/search/sprinter%20starting%20blocks/) · [Pixabay](https://pixabay.com/images/search/sprinter%20starting%20blocks/) · [Openverse](https://openverse.org/search/image?q=sprinter+starting+blocks&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `sport-phasen` · Diagramm · web

- **Web:** `assets/images/ki/sport-phasen.webp` · 16:9 · 1600 × 900 px (dazu `sport-phasen-800.webp` für srcset)
- **Alt DE:** Vier Phasen eines Sport-Audios: Induktion, Vertiefung, sportliche Suggestionen, Ausleitung
- **Alt EN:** Four phases of a sports audio: induction, deepening, sports suggestions, emergence
- **Hinweis:** Phasen exakt wie im Abschnitt „4 Phasen. Ein Ziel.“ beschriften.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `sport-disziplinen` · KI-Foto · web

- **Web:** `assets/images/ki/sport-disziplinen.webp` · 16:9 · 1600 × 900 px (dazu `sport-disziplinen-800.webp` für srcset)
- **Alt DE:** Vier Sportarten im Raster: Tennis, Boxen, Fußball, Laufen
- **Alt EN:** Four sports in a grid: tennis, boxing, football, running
- **Hinweis:** Auch als Collage aus eigenen Fotos möglich.

KI-Prompt (Web):
```text
Four-panel editorial photo grid with consistent dark blue grading: a tennis serve, boxing gloves resting on a bench, a football on a penalty spot, running shoes on a track; no faces. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: tennis player · boxing training · runner track

[Unsplash](https://unsplash.com/s/photos/tennis-player) · [Pexels](https://www.pexels.com/search/tennis%20player/) · [Pixabay](https://pixabay.com/images/search/tennis%20player/) · [Openverse](https://openverse.org/search/image?q=tennis+player&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `sport-plan` · KI-Foto · web

- **Web:** `assets/images/ki/sport-plan.webp` · 4:3 · 1600 × 1200 px (dazu `sport-plan-800.webp` für srcset)
- **Alt DE:** Trainingstagebuch mit Wochenplan, Stoppuhr und Kopfhörern
- **Alt EN:** Training journal with weekly plan, stopwatch and headphones
- **Hinweis:** Mentaler Trainingsplan.

KI-Prompt (Web):
```text
Editorial flat lay of an open training journal with a simple weekly grid, a vintage stopwatch and wireless earbuds on a dark desk, gold pen. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: training journal · stopwatch notebook · workout plan

[Unsplash](https://unsplash.com/s/photos/training-journal) · [Pexels](https://www.pexels.com/search/training%20journal/) · [Pixabay](https://pixabay.com/images/search/training%20journal/) · [Openverse](https://openverse.org/search/image?q=training+journal&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `sap-socke` · KI-Foto · web

- **Web:** `assets/images/ki/sap-socke.webp` · 16:9 · 1600 × 900 px (dazu `sap-socke-800.webp` für srcset)
- **Alt DE:** Eine einzelne weiße Socke in der Hand, Nahaufnahme der Struktur
- **Alt EN:** A single white sock held in a hand, close-up of the texture
- **Hinweis:** „Warum eine Socke?“ – greifbarer, immer gleicher Reiz.

KI-Prompt (Web):
```text
Macro editorial photo of a hand loosely holding a single white cotton crew sock, visible knit texture, midnight blue background, soft gold rim light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: white sock hand · sock texture · white cotton sock

[Unsplash](https://unsplash.com/s/photos/white-sock-hand) · [Pexels](https://www.pexels.com/search/white%20sock%20hand/) · [Pixabay](https://pixabay.com/images/search/white%20sock%20hand/) · [Openverse](https://openverse.org/search/image?q=white+sock+hand&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `sap-physiologie` · Illustration · web

- **Web:** `assets/images/ki/sap-physiologie.webp` · 16:9 · 1600 × 900 px (dazu `sap-physiologie-800.webp` für srcset)
- **Alt DE:** Vereinfachte Darstellung: Ausatmen aktiviert den Vagusnerv, der Puls sinkt
- **Alt EN:** Simplified view: exhaling activates the vagus nerve, the heart rate drops
- **Hinweis:** Physiologie: Ausatmen → Vagus → Herzfrequenz runter / HRV rauf.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `lead-konditionierung` · KI-Foto · web

- **Web:** `assets/images/ki/lead-konditionierung.webp` · 16:9 · 1600 × 900 px (dazu `lead-konditionierung-800.webp` für srcset)
- **Alt DE:** Person sitzt abends auf der Bettkante und zieht langsam eine weiße Socke aus
- **Alt EN:** Person sitting on the edge of the bed in the evening, slowly taking off a white sock
- **Hinweis:** Das Protokoll in einem Bild.

KI-Prompt (Web):
```text
Editorial photo of an adult sitting on the edge of a bed at night, slowly pulling off a white sock, face out of frame, warm bedside lamp, deep blue shadows. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: taking off socks · edge of bed evening · white socks bedroom

[Unsplash](https://unsplash.com/s/photos/taking-off-socks) · [Pexels](https://www.pexels.com/search/taking%20off%20socks/) · [Pixabay](https://pixabay.com/images/search/taking%20off%20socks/) · [Openverse](https://openverse.org/search/image?q=taking+off+socks&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `lead-abend` · KI-Foto · web

- **Web:** `assets/images/ki/lead-abend.webp` · 4:3 · 1600 × 1200 px (dazu `lead-abend-800.webp` für srcset)
- **Alt DE:** Wohnzimmer am Abend, eine Uhr zeigt kurz vor 22 Uhr, weiße Socken auf dem Sessel
- **Alt EN:** Living room in the evening, a clock shows just before 10 pm, white socks on the armchair
- **Hinweis:** „90 Sekunden. Jeden Abend.“ – Routine.

KI-Prompt (Web):
```text
Editorial interior photo of a calm living room at night, an analogue wall clock at 21:55, a pair of white socks lying on a dark armchair, warm lamp light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: living room evening clock · cozy evening living room · white socks coffee table

[Unsplash](https://unsplash.com/s/photos/living-room-evening-clock) · [Pexels](https://www.pexels.com/search/living%20room%20evening%20clock/) · [Pixabay](https://pixabay.com/images/search/living%20room%20evening%20clock/) · [Openverse](https://openverse.org/search/image?q=living+room+evening+clock&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-mockup` · KI-Foto · web

- **Web:** `assets/images/ki/buch-mockup.webp` · 16:9 · 1600 × 900 px (dazu `buch-mockup-800.webp` für srcset)
- **Alt DE:** Das Buch auf dem Schreibtisch neben weißen Socken und einem Smartphone mit HRV-Kurve
- **Alt EN:** The book on a desk next to white socks and a smartphone showing an HRV curve
- **Hinweis:** Cover später durch das echte Cover ersetzen (Mock-up in Photoshop/Canva).

KI-Prompt (Web):
```text
Editorial product photo of a dark midnight blue hardcover book lying on a wooden desk, next to folded white socks and a smartphone showing a simple heart-rate-variability line chart, warm gold side light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: book on desk · book mockup desk · book and smartphone

[Unsplash](https://unsplash.com/s/photos/book-on-desk) · [Pexels](https://www.pexels.com/search/book%20on%20desk/) · [Pixabay](https://pixabay.com/images/search/book%20on%20desk/) · [Openverse](https://openverse.org/search/image?q=book+on+desk&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `buch-website` · Illustration · web

- **Web:** `assets/images/ki/buch-website.webp` · 16:9 · 1600 × 900 px (dazu `buch-website-800.webp` für srcset)
- **Alt DE:** Buch und Smartphone, verbunden durch eine goldene Linie und einen QR-Code
- **Alt EN:** Book and smartphone connected by a gold line and a QR code
- **Hinweis:** Buch ↔ VIP-Bereich. Echten QR-Code (mindful7777.de/start) selbst einsetzen.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `vip-werkzeuge` · KI-Foto · web

- **Web:** `assets/images/ki/vip-werkzeuge.webp` · 16:9 · 1600 × 900 px (dazu `vip-werkzeuge-800.webp` für srcset)
- **Alt DE:** Werkzeuge aus dem VIP-Bereich: Vorlagen, Kopfhörer, Notizbuch, Atem-Timer
- **Alt EN:** Tools from the VIP area: templates, headphones, notebook, breathing timer
- **Hinweis:** „Was dich drin erwartet“ – Werkzeuge, Vorlagen, Protokolle.

KI-Prompt (Web):
```text
Top-down flat lay on midnight blue: printed one-page templates, over-ear headphones, a notebook with a gold pen, a smartphone showing a minimal breathing timer, white socks folded at the edge. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: notebook headphones desk · workspace tools flat lay · planner headphones

[Unsplash](https://unsplash.com/s/photos/notebook-headphones-desk) · [Pexels](https://www.pexels.com/search/notebook%20headphones%20desk/) · [Pixabay](https://pixabay.com/images/search/notebook%20headphones%20desk/) · [Openverse](https://openverse.org/search/image?q=notebook+headphones+desk&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `vip-messbar` · KI-Foto · web

- **Web:** `assets/images/ki/vip-messbar.webp` · 4:3 · 1600 × 1200 px (dazu `vip-messbar-800.webp` für srcset)
- **Alt DE:** Brustgurt und Smartwatch mit HRV-Anzeige – messbar statt esoterisch
- **Alt EN:** Chest strap and smartwatch showing HRV – measurable, not esoteric
- **Hinweis:** Antwort auf „Klingt esoterisch?“ – Messung zeigen.

KI-Prompt (Web):
```text
Editorial product photo of a heart-rate chest strap and a smartwatch displaying a simple HRV graph, lying on a dark surface, clean and technical, gold accent light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: heart rate chest strap · smartwatch heart rate · fitness tracker data

[Unsplash](https://unsplash.com/s/photos/heart-rate-chest-strap) · [Pexels](https://www.pexels.com/search/heart%20rate%20chest%20strap/) · [Pixabay](https://pixabay.com/images/search/heart%20rate%20chest%20strap/) · [Openverse](https://openverse.org/search/image?q=heart+rate+chest+strap&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `glossar-baender` · Diagramm · web

- **Web:** `assets/images/ki/glossar-baender.webp` · 16:9 · 1600 × 900 px (dazu `glossar-baender-800.webp` für srcset)
- **Alt DE:** Gehirnwellen-Bänder im Vergleich: Beta, Alpha, Theta, Delta
- **Alt EN:** Brainwave bands compared: beta, alpha, theta, delta
- **Hinweis:** Beta 13–30 Hz · Alpha 8–13 Hz · Theta 4–8 Hz · Delta 0,5–4 Hz. Labels selbst setzen.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `glossar-messung` · KI-Foto · web

- **Web:** `assets/images/ki/glossar-messung.webp` · 4:3 · 1600 × 1200 px (dazu `glossar-messung-800.webp` für srcset)
- **Alt DE:** HRV-Messung mit Brustgurt am Morgen
- **Alt EN:** HRV measurement with a chest strap in the morning
- **Hinweis:** „Körper & Messung“.

KI-Prompt (Web):
```text
Editorial photo of an adult sitting on the edge of a bed in the morning putting on a heart-rate chest strap, smartphone with a measurement screen beside them, soft daylight, face out of frame. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: heart rate monitor morning · chest strap · hrv measurement

[Unsplash](https://unsplash.com/s/photos/heart-rate-monitor-morning) · [Pexels](https://www.pexels.com/search/heart%20rate%20monitor%20morning/) · [Pixabay](https://pixabay.com/images/search/heart%20rate%20monitor%20morning/) · [Openverse](https://openverse.org/search/image?q=heart+rate+monitor+morning&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `index-protokolle` · Illustration · web

- **Web:** `assets/images/ki/index-protokolle.webp` · 16:9 · 1600 × 900 px (dazu `index-protokolle-800.webp` für srcset)
- **Alt DE:** Sieben Protokolle als Raster aus sieben Symbolen
- **Alt EN:** Seven protocols as a grid of seven icons
- **Hinweis:** Je ein Icon pro Protokoll 7777-1 bis 7777-7.

**Kein KI-Bild:** als SVG aus Code bauen (`scripts/diagramme.py`), wie die Buch-Diagramme. Scharf im Druck, ohne Lizenzrisiko. Die Kernaussage gehört zusätzlich in `bildunterschrift_de/en`.


Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ares-beta` · KI-Foto · web

- **Web:** `assets/images/ki/ares-beta.webp` · 16:9 · 1600 × 900 px (dazu `ares-beta-800.webp` für srcset)
- **Alt DE:** Athlet in voller Aktion, Bewegungsunschärfe, orangefarbenes Licht
- **Alt EN:** Athlete in full action, motion blur, orange light
- **Hinweis:** Beta-Modus: maximale Spannung.

KI-Prompt (Web):
```text
High-contrast sports photo of an athlete mid-sprint with motion blur, sweat visible, hard orange side light against a near-black background. Style: high-contrast sports editorial, near-black background (#030303), accent colours signal orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: athlete action motion blur · sprinter dark background · sports action night

[Unsplash](https://unsplash.com/s/photos/athlete-action-motion-blur) · [Pexels](https://www.pexels.com/search/athlete%20action%20motion%20blur/) · [Pixabay](https://pixabay.com/images/search/athlete%20action%20motion%20blur/) · [Openverse](https://openverse.org/search/image?q=athlete+action+motion+blur&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ares-theta` · KI-Foto · web

- **Web:** `assets/images/ki/ares-theta.webp` · 16:9 · 1600 × 900 px (dazu `ares-theta-800.webp` für srcset)
- **Alt DE:** Derselbe Athlet liegt regungslos auf dem Boden, eisblaues Licht, weiße Socken
- **Alt EN:** The same athlete lying motionless on the floor, ice-blue light, white socks
- **Hinweis:** Theta-Stase: Gegenbild zu „ares-beta“ – gleiche Person/Perspektive.

KI-Prompt (Web):
```text
High-contrast photo from above of an athlete lying completely still on a dark floor, arms at the sides, white socks, cold ice-blue light, calm after intensity. Style: high-contrast sports editorial, near-black background (#030303), accent colours signal orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: athlete lying floor · resting athlete dark · athlete recovery floor

[Unsplash](https://unsplash.com/s/photos/athlete-lying-floor) · [Pexels](https://www.pexels.com/search/athlete%20lying%20floor/) · [Pixabay](https://pixabay.com/images/search/athlete%20lying%20floor/) · [Openverse](https://openverse.org/search/image?q=athlete+lying+floor&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ares-sock` · KI-Foto · web

- **Web:** `assets/images/ki/ares-sock.webp` · 4:3 · 1600 × 1200 px (dazu `ares-sock-800.webp` für srcset)
- **Alt DE:** Weiße Socke in Nahaufnahme vor schwarzem Hintergrund, orangefarbene Kante
- **Alt EN:** White sock in close-up against a black background, orange edge light
- **Hinweis:** Sock Anchor im Ares-Look.

KI-Prompt (Web):
```text
Macro photo of a white crew sock held between two fingers against pure black, a thin orange rim light on one side, ice-blue reflection on the other. Style: high-contrast sports editorial, near-black background (#030303), accent colours signal orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: white sock black background · sock studio · sock closeup dark

[Unsplash](https://unsplash.com/s/photos/white-sock-black-background) · [Pexels](https://www.pexels.com/search/white%20sock%20black%20background/) · [Pixabay](https://pixabay.com/images/search/white%20sock%20black%20background/) · [Openverse](https://openverse.org/search/image?q=white+sock+black+background&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ebook-k1` · KI-Foto · web

- **Web:** `assets/images/ki/ebook-k1.webp` · 16:9 · 1600 × 900 px (dazu `ebook-k1-800.webp` für srcset)
- **Alt DE:** Fokussierter Alltagsmoment: Person ist ganz in ein Buch vertieft und vergisst die Umgebung
- **Alt EN:** Focused everyday moment: a person absorbed in a book, unaware of the surroundings
- **Hinweis:** Kapitel 1 „Was ist Hypnose?“ – ein Zustand, den du aus dem Alltag kennst.

KI-Prompt (Web):
```text
Editorial photo of an adult completely absorbed in reading a book in an armchair, the room around softly blurred, warm lamp light, a sense of narrow, deep focus. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: person reading armchair · absorbed in book · reading lamp

[Unsplash](https://unsplash.com/s/photos/person-reading-armchair) · [Pexels](https://www.pexels.com/search/person%20reading%20armchair/) · [Pixabay](https://pixabay.com/images/search/person%20reading%20armchair/) · [Openverse](https://openverse.org/search/image?q=person+reading+armchair&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ebook-k2` · KI-Foto · web

- **Web:** `assets/images/ki/ebook-k2.webp` · 16:9 · 1600 × 900 px (dazu `ebook-k2-800.webp` für srcset)
- **Alt DE:** Vorbereitung: ruhiger Raum, Handy im Flugmodus, Kopfhörer, weiße Socken
- **Alt EN:** Preparation: quiet room, phone in flight mode, headphones, white socks
- **Hinweis:** Kapitel 2 „Vorbereitung“.

KI-Prompt (Web):
```text
Editorial photo of a prepared quiet corner: an armchair, a smartphone face down, over-ear headphones on the seat, folded white socks, a glass of water, warm dim light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: quiet reading corner · headphones armchair · calm room preparation

[Unsplash](https://unsplash.com/s/photos/quiet-reading-corner) · [Pexels](https://www.pexels.com/search/quiet%20reading%20corner/) · [Pixabay](https://pixabay.com/images/search/quiet%20reading%20corner/) · [Openverse](https://openverse.org/search/image?q=quiet+reading+corner&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ebook-k3` · KI-Foto · web

- **Web:** `assets/images/ki/ebook-k3.webp` · 16:9 · 1600 × 900 px (dazu `ebook-k3-800.webp` für srcset)
- **Alt DE:** Ausgedrucktes Induktions-Skript mit Notizen auf einem Holztisch
- **Alt EN:** Printed induction script with notes on a wooden table
- **Hinweis:** Kapitel 3 „Das Induktions-Skript“. Text unlesbar halten oder echten Skriptausschnitt einsetzen.

KI-Prompt (Web):
```text
Editorial close-up of a printed script page in a clean serif font (illegible), a few gold pen underlines and margin marks, on a wooden table, soft daylight. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: printed script notes · paper notes pen table · manuscript page

[Unsplash](https://unsplash.com/s/photos/printed-script-notes) · [Pexels](https://www.pexels.com/search/printed%20script%20notes/) · [Pixabay](https://pixabay.com/images/search/printed%20script%20notes/) · [Openverse](https://openverse.org/search/image?q=printed+script+notes&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ebook-k4` · KI-Foto · web

- **Web:** `assets/images/ki/ebook-k4.webp` · 16:9 · 1600 × 900 px (dazu `ebook-k4-800.webp` für srcset)
- **Alt DE:** Person hört im Liegen eine geführte Audio-Session über Kopfhörer
- **Alt EN:** Person lying down listening to a guided audio session on headphones
- **Hinweis:** Kapitel 4 „Die Audio-Session“.

KI-Prompt (Web):
```text
Editorial photo of an adult lying on a sofa with over-ear headphones, eyes closed, a smartphone on the chest showing an audio waveform, deep blue room, gold lamp. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: listening headphones lying down · sofa headphones relax · audio relaxation

[Unsplash](https://unsplash.com/s/photos/listening-headphones-lying-down) · [Pexels](https://www.pexels.com/search/listening%20headphones%20lying%20down/) · [Pixabay](https://pixabay.com/images/search/listening%20headphones%20lying%20down/) · [Openverse](https://openverse.org/search/image?q=listening+headphones+lying+down&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

### `ebook-k5` · KI-Foto · web

- **Web:** `assets/images/ki/ebook-k5.webp` · 16:9 · 1600 × 900 px (dazu `ebook-k5-800.webp` für srcset)
- **Alt DE:** Bundle als Produktbild: Tablet mit PDF, Kopfhörer, weiße Socken
- **Alt EN:** Bundle product shot: tablet with PDF, headphones, white socks
- **Hinweis:** Kapitel 5 „Das Bundle“. Echtes PDF-Cover einsetzen.

KI-Prompt (Web):
```text
Editorial product flat lay: a tablet showing a dark blue PDF cover, wireless headphones, folded white socks and a small card on midnight blue linen, gold light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

Stock kostenlos – Suchbegriffe: tablet headphones flat lay · product flat lay tablet · digital product mockup

[Unsplash](https://unsplash.com/s/photos/tablet-headphones-flat-lay) · [Pexels](https://www.pexels.com/search/tablet%20headphones%20flat%20lay/) · [Pixabay](https://pixabay.com/images/search/tablet%20headphones%20flat%20lay/) · [Openverse](https://openverse.org/search/image?q=tablet+headphones+flat+lay&license_type=commercial)

Prüfpunkte:
- [ ] Lizenz notiert (in `assets/bilder.json`: quelle, lizenz, fotograf, abgerufen_am)
- [ ] Keine erkennbare Person ohne Model-Release (Pflicht fürs Cover)
- [ ] Keine fremden Logos oder Marken im Bild
- [ ] Alt-Text DE/EN passt zum fertigen Bild
- [ ] Markenregel: keine Esoterik-Motive (kein Leuchten, keine Aura, kein Kosmos, keine Kerzen/Kristalle)

## 4. Vorhandene Bilder mit ungeklärter Herkunft

Herkunft nachtragen (Quelle, Lizenz) oder durch ein eigenes Bild ersetzen. Bis dahin nicht neu verwenden.

| ID | Datei | verwendet auf | Hinweis |
|---|---|---|---|
| `dudu1` | `assets/images/dudu1.jpg` | — | Erkennbare Personen: nur mit Einwilligung verwenden. |
| `feel-good-trance-photo-final` | `assets/images/feel-good-trance-photo-final.jpg` | — | Lichtlinien wirken esoterisch (Markenregel) – nicht verwenden. |
| `feel-good-trance-photo-instagram` | `assets/images/feel-good-trance-photo-instagram.jpg` | — | Lichtlinien wirken esoterisch (Markenregel) – nicht verwenden. |
| `image-1htt` | `assets/images/image-1htt.png` | — | Lichtlinien wirken esoterisch (Markenregel) – nicht verwenden. |
| `og-lookbook` | `assets/images/og-lookbook.jpg` | mindful7777_lookbook.html | Herkunft klären oder durch eigenes Bild ersetzen. |
| `og-sock-anchor` | `assets/images/og-sock-anchor.jpg` | — | Herkunft klären oder durch eigenes Bild ersetzen. Lichtlinien wirken esoterisch – Ersatz empfohlen. Seit 02.12.2026 nicht mehr verwendet (Vorschaubild jetzt og-buch.jpg). |
| `white-socks-detail` | `assets/images/stock/white-socks-detail.jpg` | mindful7777_lookbook.html | Ausschnitt aus assets/images/white-socks.jpg |
| `white-socks-signatur` | `assets/images/stock/white-socks-signatur.jpg` | mindful7777_lookbook.html | Ausschnitt aus assets/images/white-socks.jpg |
| `tennis-blog-header` | `assets/images/tennis-blog-header.jpg` | blog/blog-sock-anchor-induction-en.html, blog/blog-sock-anchor-induktion-de.html | unbekannt |
| `tennis-socken-instagram` | `assets/images/tennis-socken-instagram.jpg` | — | unbekannt |
| `tennis-socken-zoom-1` | `assets/images/tennis-socken-zoom-1.jpg` | — | unbekannt |
| `white-socks` | `assets/images/white-socks.jpg` | blog/08-weisse-socke-modetrend.html, index.html, sessions/leo7.html | laut UEBERGABE-CLAUDE-CHAT-2.md „bereits lizenziert“ – Quelle nicht notiert |

## 5. Fertig

| ID | Datei | Lizenz | Alt DE |
|---|---|---|---|
| `dudu1` | `assets/images/dudu1.jpg` | ungeklärt | Zwei junge Männer sitzen in weißen Socken und strecken die Füße zur Kamera |
| `feel-good-trance-instagram` | `assets/images/feel-good-trance-instagram.jpg` | eigene Grafik | Titelkarte „Feel Good Trance“ in Gold und Weiß auf Mitternachtsblau |
| `feel-good-trance-photo-final` | `assets/images/feel-good-trance-photo-final.jpg` | ungeklärt | Schriftzug „Feel Good Trance“ neben einer sitzenden Person in türkisfarbenen Lichtlinien |
| `feel-good-trance-photo-instagram` | `assets/images/feel-good-trance-photo-instagram.jpg` | ungeklärt | Schriftzug „Feel Good Trance“ über einer sitzenden Person in türkisfarbenen Lichtlinien |
| `feel-good-trance-v2` | `assets/images/feel-good-trance-v2.jpg` | eigene Grafik | Titelkarte „Feel Good Trance“ in Gold und Weiß auf Mitternachtsblau, quer |
| `image-1htt` | `assets/images/image-1htt.png` | ungeklärt | Sitzende Person zieht eine Socke aus, umgeben von türkisfarbenen Lichtlinien |
| `logo` | `assets/images/logo.svg` | eigene Marke | Logo mindful7777 |
| `og-afterwork` | `assets/images/og-afterwork.jpg` | eigene Grafik | Titelkarte mindful7777: „After-Work Induktion“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-ares-blog` | `assets/images/og-ares-blog.jpg` | eigene Grafik | Titelkarte ARES BLOG in Weiß und Orange auf Schwarz, darunter eine orange Linie |
| `og-ares-de` | `assets/images/og-ares-de.jpg` | eigene Grafik | Titelkarte ARES TRANSFORMATION in Weiß und Orange auf Schwarz, Untertitel VIP-Programm |
| `og-ares-en` | `assets/images/og-ares-en.jpg` | eigene Grafik | Titelkarte ARES TRANSFORMATION in Weiß und Orange auf Schwarz, Untertitel VIP Program |
| `og-beta-wellen` | `assets/images/og-beta-wellen.jpg` | eigene Grafik | Titelkarte mindful7777: „Beta-Wellen & Stress“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-blog-index` | `assets/images/og-blog-index.jpg` | eigene Grafik | Titelkarte mindful7777: „Blog“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-buch` | `assets/images/og-buch.jpg` | eigene Grafik | Buchkarte: Titel „Reset on Demand“ mit Untertitel, rechts das Buchcover in Mitternachtsblau |
| `og-cortisol` | `assets/images/og-cortisol.jpg` | eigene Grafik | Titelkarte mindful7777: „Cortisol“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-default` | `assets/images/og-default.jpg` | eigene Grafik | Titelkarte mindful7777 mit Wellen-Logo 7777 und dem Satz WHY NOT? BE THE CHANGE. auf Mitternachtsblau |
| `og-fernsitzungen-blog` | `assets/images/og-fernsitzungen-blog.jpg` | eigene Grafik | Titelkarte mindful7777: „Fernsitzungen“ in Beige auf Schwarz, links das Wellen-Logo 7777 |
| `og-fernsitzungen` | `assets/images/og-fernsitzungen.jpg` | eigene Grafik | Titelkarte mindful7777: „Fernsitzungen“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-glossar` | `assets/images/og-glossar.jpg` | eigene Grafik | Titelkarte mindful7777: „Glossar“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-gluecksrad` | `assets/images/og-gluecksrad.jpg` | eigene Grafik | Titelkarte mindful7777: „Glücksrad“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-hypnose-sportler` | `assets/images/og-hypnose-sportler.jpg` | eigene Grafik | Titelkarte mindful7777: „Hypnose für Sportler“ in Beige auf Schwarz, links das Wellen-Logo 7777 |
| `og-konditionierung` | `assets/images/og-konditionierung.jpg` | eigene Grafik | Titelkarte mindful7777: „Klassische Konditionierung“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-lookbook` | `assets/images/og-lookbook.jpg` | ungeklärt | Nahaufnahme: weiße Socken in schwarzen Schnürschuhen, dazu dunkle Anzughose |
| `og-mindful7-guide` | `assets/images/og-mindful7-guide.jpg` | eigene Grafik | Titelkarte mindful7777: „mindful7 Guide“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-parasympathikus` | `assets/images/og-parasympathikus.jpg` | eigene Grafik | Titelkarte mindful7777: „Parasympathikus“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-pdf-maker` | `assets/images/og-pdf-maker.jpg` | eigene Grafik | Titelkarte mindful7777: „PDF-Maker“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-quiz` | `assets/images/og-quiz.jpg` | eigene Grafik | Titelkarte mindful7777: „Welcher Typ bist du?“ in Beige auf Schwarz, links das Wellen-Logo 7777 |
| `og-recovery-training` | `assets/images/og-recovery-training.jpg` | eigene Grafik | Titelkarte mindful7777: „Recovery Training“ in Beige auf Schwarz, links das Wellen-Logo 7777 |
| `og-remote-sessions` | `assets/images/og-remote-sessions.jpg` | eigene Grafik | Titelkarte mindful7777: „Remote Sessions“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-sock-anchor` | `assets/images/og-sock-anchor.jpg` | ungeklärt | Sitzende Person zieht eine Socke aus, umgeben von türkisfarbenen Lichtlinien |
| `og-sporthypnose` | `assets/images/og-sporthypnose.jpg` | eigene Grafik | Titelkarte mindful7777: „Sporthypnose“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-stress-reset` | `assets/images/og-stress-reset.jpg` | eigene Grafik | Titelkarte mindful7777: „Stress-Reset“ in Beige auf Schwarz, links das Wellen-Logo 7777 |
| `og-tech-glossar` | `assets/images/og-tech-glossar.jpg` | eigene Grafik | Titelkarte mindful7777: „Technik-Glossar“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-theta-wellen-old` | `assets/images/og-theta-wellen-old.jpg` | eigene Grafik | Titelkarte mindful7777: „Theta-Wellen“ in Beige auf Schwarz, links das Wellen-Logo 7777 |
| `og-theta-zustand` | `assets/images/og-theta-zustand.jpg` | eigene Grafik | Titelkarte mindful7777: „Der Theta-Zustand“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-vagusnerv` | `assets/images/og-vagusnerv.jpg` | eigene Grafik | Titelkarte mindful7777: „Vagusnerv & Atmung“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-vip-gluecksrad` | `assets/images/og-vip-gluecksrad.jpg` | eigene Grafik | Titelkarte mindful7777: „VIP Glücksrad“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `og-vip` | `assets/images/og-vip.jpg` | eigene Grafik | Titelkarte mindful7777: „VIP Protocol Stack“ in Beige auf Mitternachtsblau, links das Wellen-Logo 7777 |
| `qr-leserbonus-de-druck` | `assets/images/qr/qr-leserbonus-de-druck.png` | eigene Grafik | QR-Code zum Leser-Bonus (DE) (Druckfassung) |
| `qr-leserbonus-de-png` | `assets/images/qr/qr-leserbonus-de.png` | eigene Grafik | QR-Code zum Leser-Bonus (DE) |
| `qr-leserbonus-de` | `assets/images/qr/qr-leserbonus-de.svg` | eigene Grafik | QR-Code zum Leser-Bonus (DE) |
| `qr-leserbonus-en-druck` | `assets/images/qr/qr-leserbonus-en-druck.png` | eigene Grafik | QR-Code zum Leser-Bonus (EN) (Druckfassung) |
| `qr-leserbonus-en-png` | `assets/images/qr/qr-leserbonus-en.png` | eigene Grafik | QR-Code zum Leser-Bonus (EN) |
| `qr-leserbonus-en` | `assets/images/qr/qr-leserbonus-en.svg` | eigene Grafik | QR-Code zum Leser-Bonus (EN) |
| `session-leo7-1` | `assets/images/session-leo7-1.jpg` | eigene Grafik | Platzhalter-Grafik „Kopfbild“ in Gold auf dunklem Grund |
| `session-leo7-2` | `assets/images/session-leo7-2.jpg` | eigene Grafik | Platzhalter-Grafik „Audio-Bild“ in Gold auf dunklem Grund |
| `session-leo7-3` | `assets/images/session-leo7-3.jpg` | eigene Grafik | Platzhalter-Grafik „Breites Banner“ in Gold auf dunklem Grund |
| `session-leo7-4` | `assets/images/session-leo7-4.jpg` | eigene Grafik | Platzhalter-Grafik „Quadratisches Bild“ in Gold auf dunklem Grund |
| `session-leo7-5` | `assets/images/session-leo7-5.jpg` | eigene Grafik | Platzhalter-Grafik „Skript-Bild“ in Gold auf dunklem Grund |
| `session-leo7-6` | `assets/images/session-leo7-6.jpg` | eigene Grafik | Platzhalter-Grafik „Kleines Quadrat“ in Gold auf dunklem Grund |
| `session-leo7-7` | `assets/images/session-leo7-7.jpg` | eigene Grafik | Platzhalter-Grafik „Fußzeilen-Banner“ in Gold auf dunklem Grund |
| `bedroom` | `assets/images/stock/bedroom.jpg` | Unsplash License | Ruhiges, abgedunkeltes Schlafzimmer mit ungemachtem Bett |
| `forest-light` | `assets/images/stock/forest-light.jpg` | Unsplash License | Lichtstrahlen fallen durch einen stillen Wald |
| `meditation` | `assets/images/stock/meditation.jpg` | Unsplash License | Person sitzt ruhig auf einer Holzterrasse im warmen Abendlicht |
| `mountains-clouds` | `assets/images/stock/mountains-clouds.jpg` | Unsplash License | Weite Berglandschaft über einer Wolkendecke im Abendlicht |
| `photo-1419242902214-272b3f66ee7a` | `assets/images/stock/photo-1419242902214-272b3f66ee7a.jpg` | Unsplash License | Sternenhimmel mit Milchstraße über dunklen Hügeln, am Horizont violettes Licht |
| `photo-1441974231531-c6227db76b6e` | `assets/images/stock/photo-1441974231531-c6227db76b6e.jpg` | Unsplash License | Waldweg zwischen hohen Bäumen, Sonne fällt durch das Laub |
| `photo-1448375240586-882707db888b` | `assets/images/stock/photo-1448375240586-882707db888b.jpg` | Unsplash License | Licht fällt durch nebligen Wald |
| `photo-1455156218388-5e61b526818b` | `assets/images/stock/photo-1455156218388-5e61b526818b.jpg` | Unsplash License | Verschneite Berglandschaft mit klarem See, in dem sich die Bäume spiegeln |
| `photo-1455390582262-044cdead277a` | `assets/images/stock/photo-1455390582262-044cdead277a.jpg` | Unsplash License | Füller schreibt Handschrift auf liniertes Papier |
| `photo-1464822759023-fed622ff2c3b` | `assets/images/stock/photo-1464822759023-fed622ff2c3b.jpg` | Unsplash License | Bergkette über einem Tal mit Nadelwald |
| `photo-1467043237213-65f2da53396f` | `assets/images/stock/photo-1467043237213-65f2da53396f.jpg` | Unsplash License | Flatlay: weißes T-Shirt, graue Jeans und braune Stiefeletten |
| `photo-1470252649378-9c29740c9fa8` | `assets/images/stock/photo-1470252649378-9c29740c9fa8.jpg` | Unsplash License | Sonnenaufgang über Wiese und Bäumen im Morgennebel |
| `photo-1475274047050-1d0c0975c63e` | `assets/images/stock/photo-1475274047050-1d0c0975c63e.jpg` | Unsplash License | Sternenhimmel über dunkler Landschaft |
| `photo-1477959858617-67f85cf4f1df` | `assets/images/stock/photo-1477959858617-67f85cf4f1df.jpg` | Unsplash License | Luftaufnahme einer Großstadt mit Hochhäusern am See |
| `photo-1478760329108-5c3ed9d495a0` | `assets/images/stock/photo-1478760329108-5c3ed9d495a0.jpg` | Unsplash License | Dunkles, blaugrünes Wasser von unten, wie ein ruhiger Tiefseeraum |
| `photo-1490818387583-1baba5e638af` | `assets/images/stock/photo-1490818387583-1baba5e638af.jpg` | Unsplash License | Obst und Gemüse auf hellem Untergrund: Erdbeeren, Grapefruit, Rhabarber |
| `photo-1496181133206-80ce9b88a853` | `assets/images/stock/photo-1496181133206-80ce9b88a853.jpg` | Unsplash License | Aufgeräumter Schreibtisch mit aufgeklapptem Laptop und kleiner Pflanze |
| `photo-1500534314209-a25ddb2bd429` | `assets/images/stock/photo-1500534314209-a25ddb2bd429.jpg` | Unsplash License | Hügelketten im Dunst bei Dämmerung |
| `photo-1501854140801-50d01698950b` | `assets/images/stock/photo-1501854140801-50d01698950b.jpg` | Unsplash License | Luftaufnahme grüner Hügel zur goldenen Stunde |
| `photo-1503341733017-1901578f9f1e` | `assets/images/stock/photo-1503341733017-1901578f9f1e.jpg` | Unsplash License | Mann von hinten in schwarzem T-Shirt mit dem Aufdruck „Stay Wild“ |
| `photo-1504701954957-2010ec3bcec1` | `assets/images/stock/photo-1504701954957-2010ec3bcec1.jpg` | Unsplash License | Unscharfe Silhouette einer Person hinter Milchglas, Hände an der Scheibe |
| `photo-1505118380757-91f5f5632de0` | `assets/images/stock/photo-1505118380757-91f5f5632de0.jpg` | Unsplash License | Luftaufnahme: Meereswellen treffen auf hellen Sandstrand |
| `photo-1506905925346-21bda4d32df4` | `assets/images/stock/photo-1506905925346-21bda4d32df4.jpg` | Unsplash License | Bergpanorama über einer Wolkendecke bei Sonnenuntergang |
| `photo-1507525428034-b723cf961d3e` | `assets/images/stock/photo-1507525428034-b723cf961d3e.jpg` | Unsplash License | Sandstrand mit sanften Wellen bei Sonnenuntergang |
| `photo-1508739773434-c26b3d09e071` | `assets/images/stock/photo-1508739773434-c26b3d09e071.jpg` | Unsplash License | Felsiger Berggipfel im Abendlicht unter klarem Himmel |
| `photo-1509631179647-0177331693ae` | `assets/images/stock/photo-1509631179647-0177331693ae.jpg` | Unsplash License | Frau in gestreifter Hose lehnt an einer türkisfarbenen Wand |
| `photo-1516802273409-68526ee1bdd6` | `assets/images/stock/photo-1516802273409-68526ee1bdd6.jpg` | Unsplash License | Basketball liegt in buntem Herbstlaub |
| `photo-1518020382113-a7e8fc38eac9` | `assets/images/stock/photo-1518020382113-a7e8fc38eac9.jpg` | Unsplash License | Mops in Jeansjacke schaut in die Kamera |
| `photo-1519085360753-af0119f7cbe7` | `assets/images/stock/photo-1519085360753-af0119f7cbe7.jpg` | Unsplash License | Mann im dunklen Anzug mit verschränkten Armen vor einem Gebäude |
| `photo-1519681393784-d120267933ba` | `assets/images/stock/photo-1519681393784-d120267933ba.jpg` | Unsplash License | Sternenhimmel mit Milchstraße über verschneiten Bergen |
| `photo-1526045612212-70caf35c14df` | `assets/images/stock/photo-1526045612212-70caf35c14df.jpg` | Unsplash License | Hände tippen eine Nachricht auf einem Smartphone |
| `photo-1542060748-10c28b62716f` | `assets/images/stock/photo-1542060748-10c28b62716f.jpg` | Unsplash License | Kleiderstange mit bunten Hemden und T-Shirts |
| `photo-1552374196-c4e7ffc6e126` | `assets/images/stock/photo-1552374196-c4e7ffc6e126.jpg` | Unsplash License | Porträt eines jungen Mannes mit lockigem Haar in weißem T-Shirt |
| `photo-1556905055-8f358a7a47b2` | `assets/images/stock/photo-1556905055-8f358a7a47b2.jpg` | Unsplash License | Flatlay: Jeans, grauer Strickpullover, rote Mütze, Armbanduhr und Tulpen |
| `photo-1558618666-fcd25c85cd64` | `assets/images/stock/photo-1558618666-fcd25c85cd64.jpg` | Unsplash License | Mann arbeitet konzentriert an einer Maschine in einer Werkstatt |
| `stretching` | `assets/images/stock/stretching.jpg` | Unsplash License | Person dehnt sich bei Sonnenaufgang auf einem Hügel |
| `white-socks-detail` | `assets/images/stock/white-socks-detail.jpg` | wie white-socks.jpg (Herkunft ergänzen) | Nahaufnahme: weiße Socke im schwarzen Schnürschuh |
| `white-socks-signatur` | `assets/images/stock/white-socks-signatur.jpg` | wie white-socks.jpg (Herkunft ergänzen) | Mann im Anzug trägt weiße Socken zu schwarzen Schnürschuhen |
| `tennis-blog-header` | `assets/images/tennis-blog-header.jpg` | ungeklärt | Tennisspieler nach dem Match: weiße Socken mit roten Sandplatzspuren in weißen Schuhen |
| `tennis-socken-instagram` | `assets/images/tennis-socken-instagram.jpg` | ungeklärt | Weiße Tennissocken mit roten Sandplatzspuren in weißen Schuhen auf Terrazzoboden |
| `tennis-socken-zoom-1` | `assets/images/tennis-socken-zoom-1.jpg` | ungeklärt | Nahaufnahme: weiße Tennissocken mit roten Sandplatzspuren auf Terrazzoboden |
| `white-socks` | `assets/images/white-socks.jpg` | lizenziert (Nachweis fehlt) | Weiße Socken elegant kombiniert mit schwarzen Lederschuhen und dunkler Anzughose |
| `blog01-wellen` | `assets/images/ki/blog01-wellen.webp` | eigene Grafik (Icons: Lucide, ISC) | Eine Linie geht von schnellen, zackigen Beta-Wellen in langsame, ruhige Theta-Wellen über |
| `blog03-vagus` | `assets/images/ki/blog03-vagus.webp` | eigene Grafik (Icons: Lucide, ISC) | Schematischer Verlauf des Vagusnervs vom Gehirn zu Herz, Lunge und Darm |
| `blog03-atmung` | `assets/images/ki/blog03-atmung.webp` | eigene Grafik (Icons: Lucide, ISC) | Atemkurve: 4 Sekunden einatmen, 6 Sekunden ausatmen |
| `blog07-schritte` | `assets/images/ki/blog07-schritte.webp` | eigene Grafik (Icons: Lucide, ISC) | Die 5 Schritte des Sock-Anchor-Protokolls als Zeitleiste |
| `buch-d-reiz-reset` | `buch/bilder/buch-d-reiz-reset.svg` | eigene Grafik (Icons: Lucide, ISC) | Drei Felder: Reiz ohne Reaktion, Reiz plus Atmung, Reiz allein führt zum Reset |
| `buch-d-beta-theta` | `buch/bilder/buch-d-beta-theta.svg` | eigene Grafik (Icons: Lucide, ISC) | Eine Linie geht von schnellen Beta-Wellen über Alpha in langsame, große Theta-Wellen über |
| `buch-d-vagus` | `buch/bilder/buch-d-vagus.svg` | eigene Grafik (Icons: Lucide, ISC) | Schema des Oberkörpers: der Vagus-Nerv läuft vom Hirnstamm zu Lunge, Herz, Magen und Darm |
| `buch-d-atemkurve` | `buch/bilder/buch-d-atemkurve.svg` | eigene Grafik (Icons: Lucide, ISC) | Atemkurve über 30 Sekunden: dreimal 4 Sekunden einatmen und 6 Sekunden ausatmen |
| `buch-d-hrv-tabelle` | `buch/bilder/buch-d-hrv-tabelle.svg` | eigene Grafik (Icons: Lucide, ISC) | Leere Tabelle für 7 Tage mit Spalten für Datum, Ruhepuls, HRV, Anspannung, Durchgänge und Notiz |
| `buch-d-5-schritte` | `buch/bilder/buch-d-5-schritte.svg` | eigene Grafik (Icons: Lucide, ISC) | Die 5 Schritte des Sock-Anchor-Protokolls als Zeitleiste mit Symbolen |
| `buch-d-21-tage` | `buch/bilder/buch-d-21-tage.svg` | eigene Grafik (Icons: Lucide, ISC) | Raster mit 21 leeren Feldern in drei Wochen zum Abhaken |
| `buch-d-stack-7` | `buch/bilder/buch-d-stack-7.svg` | eigene Grafik (Icons: Lucide, ISC) | Sieben Kreise mit Symbolen, je eines pro Protokoll des Stacks |
