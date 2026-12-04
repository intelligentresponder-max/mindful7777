# Offene Bilder fürs Buch

_Auszug aus `docs/bild-auftrag.md` (erzeugt von `scripts/bild_prompts.py`), Stand 04.12.2026. Je Bild: KI-Prompt oder kostenlose Stock-Suche, dann Datei an Claude geben + ID nennen._

### `buch-cover` · Foto-Cover · beides

- **Buch:** `buch/bilder/buch-cover.pdf` · Cover · laut KDP-Cover-Rechner bei 300 dpi · Farbe (Hochglanz) · Umschlag
- **Alt DE:** Buchcover „Das mindful7777-Protokoll“ von André Schwarz
- **Alt EN:** Book cover “Das mindful7777-Protokoll” by André Schwarz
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

## 3. Website
