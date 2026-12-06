# Bild-Prompts mindful7777

_Automatisch erzeugt von `scripts/bild_slots.py` – Änderungen dort vornehmen, nicht hier._

## Bildquote

| | Anzahl |
|---|---|
| Bilder heute (`<img>`, ohne QR-Codes) | 60 |
| Neue Bild-Slots auf den Seiten | 94 |
| Davon im eBook (`sock-anchor-ebook.html`) | 5 (vorher 0) |
| Verschiedene neue Motive | 60 |
| Bilder gesamt, wenn alle Slots gefüllt sind | 154 (**+157 %**) |
| Geprüfte Seiten | 94 |

## So kommt ein Bild online

1. Bild nach Prompt erstellen (KI) oder selbst gestalten. Format siehe Tabelle.
2. Als WebP exportieren (Qualität ~80, Ziel < 250 KB) und speichern unter `assets/images/ki/<ID>.webp`.
3. In `assets/bild-slots.js` bei `FERTIG` eine Zeile ergänzen: `'<ID>': 'webp',`
4. Committen und pushen. Alle Seiten mit dieser ID zeigen das Bild jetzt automatisch – mit Alt-Text in DE/EN und 1-px-Goldrahmen.

Solange ein Slot nicht in `FERTIG` steht, ist er unsichtbar: kein kaputtes Bild, keine 404-Fehler.

## Einheitlicher Look

- **mindful7777 (Standard):** Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos.
- **Diagramme/Illustrationen:** Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise.
- **Ares-Seiten:** Style: high-contrast sports editorial, near-black background (#030303), accent colours signal orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos.
- **Negativ-Prompt (immer anhängen):** mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
- Keine erkennbaren Gesichter echter Personen, keine Marken/Logos, kein Text im KI-Bild (Beschriftung nachträglich setzen).
- Markenregeln aus `CLAUDE.md` (Verbotsliste) gelten auch für Bilder: nichts Esoterisches (Auren, Chakren, Lichtstrahlen, Kosmos). Der Negativ-Prompt nennt diese Motive nur, damit die KI sie weglässt.

## Formate

| Format | Pixel |
|---|---|
| 16:9 | 1600 × 900 |
| 4:3 | 1600 × 1200 |
| 3:2 | 1600 × 1067 |
| 1:1 | 1600 × 1600 |

## Alle Motive

### `blog01-wellen` · Diagramm (SVG aus Code) · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog01-wellen.webp`
- **Seiten:** `blog/01-theta-zustand.html` (1 Platzierung)
- **Alt DE:** Eine Linie geht von schnellen, zackigen Beta-Wellen in langsame, ruhige Theta-Wellen über
- **Alt EN:** A line shifting from fast, jagged beta waves into slow, calm theta waves
- **Hinweis:** Beta → Theta als eine durchgehende Kurve. Optional dezente Achsen-Labels „Beta 13–30 Hz“ und „Theta 4–8 Hz“ selbst ergänzen.

```text
A single continuous line drawn left to right like a lab EEG monitor: dense jagged high-frequency waves gradually transform into slow, wide, smooth waves; faint beige measurement grid in the background. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog01-praxis` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog01-praxis.webp`
- **Seiten:** `blog/01-theta-zustand.html` (1 Platzierung)
- **Alt DE:** Person liegt abends mit geschlossenen Augen auf dem Sofa, weiße Socken, Smartwatch am Handgelenk
- **Alt EN:** Person lying on a sofa in the evening, eyes closed, white socks, smartwatch on the wrist
- **Hinweis:** Ruhe on demand im Alltag – kein Studio, echtes Wohnzimmer. Gesicht nicht frontal.

```text
Editorial photo of an adult lying relaxed on a dark blue sofa in a dim living room at dusk, eyes closed, face partly turned away, wearing plain white crew socks, a smartwatch on the wrist, warm gold lamp light from the side. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog02-abend` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog02-abend.webp`
- **Seiten:** `blog/02-beta-wellen-stress.html` (1 Platzierung)
- **Alt DE:** Schreibtisch spät abends: offener Laptop, Handy mit Benachrichtigungen, kalter Kaffee
- **Alt EN:** Desk late at night: open laptop, phone full of notifications, cold coffee
- **Hinweis:** Symbol für „Kopf schaltet nicht ab“: Beta im Dauerlauf.

```text
Top-down editorial photo of a cluttered desk late at night: open laptop with cold blue screen light, smartphone lighting up with notifications, half-empty coffee cup, a wristwatch showing 23:40, one warm gold desk lamp. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog02-ausweg` · Illustration (SVG aus Code) · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog02-ausweg.webp`
- **Seiten:** `blog/02-beta-wellen-stress.html` (1 Platzierung)
- **Alt DE:** Linienzeichnung: ein Laptop und eine untergehende Sonne – Feierabend
- **Alt EN:** Line drawing: a laptop and a setting sun – end of the working day
- **Hinweis:** Der bewusste Wechsel aus dem Beta-Modus.

```text
Close-up editorial photo of a hand gently closing a laptop lid on a wooden desk, evening, warm gold lamp light, calm mood, shallow depth of field. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog03-vagus` · Diagramm (SVG aus Code) · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog03-vagus.webp`
- **Seiten:** `blog/03-vagusnerv-atmung.html` (1 Platzierung)
- **Alt DE:** Schematischer Verlauf des Vagusnervs vom Gehirn zu Herz, Lunge und Darm
- **Alt EN:** Schematic path of the vagus nerve from the brain to heart, lungs and gut
- **Hinweis:** Anatomisch korrekt halten (Hirnstamm → Herz → Lunge → Darm). Keine leuchtenden Effekte.

```text
Minimal anatomical line illustration of a human torso silhouette in side view, one fine gold line tracing the vagus nerve from the brainstem down to the heart, lungs and gut, small dots at each organ. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog03-atmung` · Diagramm (SVG aus Code) · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog03-atmung.webp`
- **Seiten:** `blog/03-vagusnerv-atmung.html` (1 Platzierung)
- **Alt DE:** Atemkurve: 4 Sekunden einatmen, 6 Sekunden ausatmen
- **Alt EN:** Breathing curve: inhale for 4 seconds, exhale for 6 seconds
- **Hinweis:** Selbst bauen (Canva/Figma): Kurve mit Labels „Ein 4 s“ und „Aus 6 s“. KI kann Zahlen schlecht – Beschriftung nachträglich setzen.

```text
Minimal infographic of one breathing cycle as a smooth curve: a short rising section and a longer, gentler falling section, repeated three times, with small tick marks along the time axis. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog04-rhythmus` · Diagramm · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog04-rhythmus.webp`
- **Seiten:** `blog/04-cortisol-stress.html` (1 Platzierung)
- **Alt DE:** Cortisol-Tageskurve: morgens hoch, abends niedrig, dazu eine Stress-Kurve, die abends oben bleibt
- **Alt EN:** Daily cortisol curve: high in the morning, low in the evening, plus a stress curve that stays high at night
- **Hinweis:** Achse 6–24 Uhr, Labels „gesund“ und „Dauerstress“ selbst setzen. Keine exakten Messwerte erfinden.

```text
Minimal line chart over 24 hours: a gold curve peaking in the early morning and falling steadily to a low at night, and a second dashed beige curve that stays elevated in the evening. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog04-abend` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog04-abend.webp`
- **Seiten:** `blog/04-cortisol-stress.html` (1 Platzierung)
- **Alt DE:** Abendroutine: gedimmtes Licht, Handy liegt umgedreht, Person dehnt sich
- **Alt EN:** Evening routine: dimmed light, phone face down, person stretching
- **Hinweis:** Gegensteuern = bewusste Pausen, Licht runter, Bildschirm weg.

```text
Editorial photo of an evening wind-down: a smartphone lying face down on a side table, dimmed warm lamp, an adult in the background doing a slow stretch on a rug, white socks, calm atmosphere. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog05-glocke` · Illustration (SVG aus Code) · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog05-glocke.webp`
- **Seiten:** `blog/05-klassische-konditionierung-anker.html` (1 Platzierung)
- **Alt DE:** Linienzeichnung: eine Glocke, daneben ruhige Wellenlinien – ein Signal und die gelernte Reaktion darauf
- **Alt EN:** Line drawing: a bell next to calm wave lines – a signal and the learned response to it
- **Hinweis:** Pawlow ohne Hund – die Glocke reicht als Symbol.

```text
Still-life photo of a single vintage brass desk bell on a matte midnight blue surface, soft side light creating a gold highlight, minimal composition, lots of empty space. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog05-anker` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog05-anker.webp`
- **Seiten:** `blog/05-klassische-konditionierung-anker.html` (1 Platzierung)
- **Alt DE:** Nahaufnahme: Hände ziehen langsam eine weiße Socke über den Fuß
- **Alt EN:** Close-up: hands slowly pulling a white sock over a foot
- **Hinweis:** Der Anker-Reiz in Großaufnahme. Hände anatomisch prüfen!

```text
Close-up editorial photo of two hands slowly pulling a plain white crew sock over a bare foot, seated on a sofa edge, warm evening light, focus on the fabric texture. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog06-modi` · Illustration · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog06-modi.webp`
- **Seiten:** `blog/06-parasympathikus-regeneration.html` (1 Platzierung)
- **Alt DE:** Zwei Modi des Nervensystems: links scharfe, schnelle Linien, rechts ruhige, weiche Linien
- **Alt EN:** Two modes of the nervous system: sharp fast lines on the left, calm soft lines on the right
- **Hinweis:** Sympathikus | Parasympathikus. Labels selbst setzen.

```text
Split-screen minimal illustration: left half dense sharp gold zigzag lines suggesting alertness, right half slow soft beige wave lines suggesting recovery, a thin vertical divider in the middle. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog06-umschalten` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog06-umschalten.webp`
- **Seiten:** `blog/06-parasympathikus-regeneration.html` (1 Platzierung)
- **Alt DE:** Athlet sitzt nach dem Training mit geschlossenen Augen auf einer Bank und atmet ruhig
- **Alt EN:** Athlete sitting on a bench after training, eyes closed, breathing calmly
- **Hinweis:** Erholung als aktiver Schritt – nicht erschöpft, sondern bewusst ruhig.

```text
Editorial photo of an athlete sitting on a gym bench after training, towel around the neck, eyes closed, slow breathing, blurred dark gym background, warm rim light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog07-flatlay` · Illustration (SVG aus Code) · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog07-flatlay.webp`
- **Seiten:** `blog/07-sock-anchor-protokoll.html` (1 Platzierung)
- **Alt DE:** Linienzeichnung: eine Socke neben einer Stoppuhr – das 90-Sekunden-Protokoll
- **Alt EN:** Line drawing: a sock next to a stopwatch – the 90-second protocol
- **Hinweis:** Key Visual des Protokolls. Timer-Ziffern „1:30“ ggf. nachträglich einsetzen.

```text
Top-down flat lay on midnight blue linen: a pair of neatly folded white crew socks next to a smartphone showing a minimal countdown timer screen, a small gold detail, lots of negative space. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog07-schritte` · Diagramm (SVG aus Code) · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog07-schritte.webp`
- **Seiten:** `blog/07-sock-anchor-protokoll.html` (1 Platzierung)
- **Alt DE:** Die 5 Schritte des Sock-Anchor-Protokolls als Zeitleiste
- **Alt EN:** The 5 steps of the Sock-Anchor protocol as a timeline
- **Hinweis:** Labels: 1 Moment fixieren · 2 4-6-Atmung · 3 Die Geste · 4 Theta-Moment · 5 Wiederholen.

```text
Minimal horizontal timeline with five evenly spaced circular nodes connected by a thin gold line, each node with a simple line icon: a chair, lungs, a sock, a pause symbol, a repeat arrow. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog07-tracker` · Illustration (SVG aus Code) · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog07-tracker.webp`
- **Seiten:** `blog/07-sock-anchor-protokoll.html` (1 Platzierung)
- **Alt DE:** Linienzeichnung: ein Notizbuch neben einem Raster aus 21 Feldern, 12 davon abgehakt
- **Alt EN:** Line drawing: a notebook next to a grid of 21 boxes, 12 of them ticked
- **Hinweis:** Konditionierungsphase 14–21 Tage sichtbar machen.

```text
Editorial photo of an open notebook with a hand-drawn 21-day habit grid, the first days ticked with a gold pen, a pair of white socks beside it on a dark desk. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog08-zweites` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog08-zweites.webp`
- **Seiten:** `blog/08-weisse-socke-modetrend.html` (1 Platzierung)
- **Alt DE:** Drei Generationen nebeneinander, alle in weißen Sneakern und weißen Socken
- **Alt EN:** Three generations side by side, all wearing white sneakers and white socks
- **Hinweis:** Thema Generationen-Konflikt, ohne Gesichter.

```text
Editorial fashion photo cropped at knee height: three pairs of legs side by side — a teenager, an adult and an older person — all wearing white sneakers and white crew socks, urban pavement, warm evening light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog09-profil` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog09-profil.webp`
- **Seiten:** `blog/09-trance-profil-onboarding.html` (1 Platzierung)
- **Alt DE:** Tablet mit einem kurzen Fragebogen auf einem ruhigen Schreibtisch
- **Alt EN:** Tablet showing a short questionnaire on a calm desk
- **Hinweis:** Onboarding/Trance-Profil: ruhig, professionell, kein Formular-Stress.

```text
Editorial photo of a tablet lying on a tidy dark desk showing a clean, minimal questionnaire layout, a pen and a glass of water beside it, soft morning light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog09-sinne` · Illustration · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/blog09-sinne.webp`
- **Seiten:** `blog/09-trance-profil-onboarding.html` (1 Platzierung)
- **Alt DE:** Drei Symbole für die Sinneskanäle: Sehen, Hören, Fühlen
- **Alt EN:** Three icons for the sensory channels: seeing, hearing, feeling
- **Hinweis:** Visuell · Auditiv · Kinästhetisch. Beschriftung selbst.

```text
Three minimal line icons in a row, evenly spaced: an eye, an ear, an open hand; thin gold strokes, consistent line weight. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog10-atem` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/blog10-atem.webp`
- **Seiten:** `blog/10-wenn-es-lange-schwer-ist.html` (1 Platzierung)
- **Alt DE:** Person sitzt am offenen Fenster und atmet ruhig aus
- **Alt EN:** Person sitting by an open window, breathing out calmly
- **Hinweis:** Zur Atemübung – leise, freundlich, nicht dramatisch.

```text
Editorial photo of an adult sitting on a windowsill by an open window at dusk, shoulders relaxed, exhaling slowly, face turned towards the window, soft gold light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `blog11-karte` · Diagramm · 3:2 (1600 × 1067)

- **Datei:** `assets/images/ki/blog11-karte.webp`
- **Seiten:** `blog/11-emotionale-flashbacks.html` (1 Platzierung)
- **Alt DE:** Notfallkarte im Scheckkartenformat mit fünf Akutschritten
- **Alt EN:** Credit-card-sized emergency card with five acute steps
- **Hinweis:** Zum Ausdrucken: Inhalt der „Notfallkarte“ aus dem Artikel 1:1 übernehmen. Text selbst setzen.

```text
Product mock-up of a small printed card the size of a credit card on a dark surface, beige card with five short gold-numbered lines, next to a set of keys and a phone. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 3:2.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `sportler-visualisierung` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/sportler-visualisierung.webp`
- **Seiten:** `blog/hypnose-sportler-de.html`, `blog/hypnose-sportler.html` (2 Platzierungen)
- **Alt DE:** Sportlerin sitzt vor dem Start mit geschlossenen Augen und visualisiert den Lauf
- **Alt EN:** Athlete sitting before the start with eyes closed, visualising the race
- **Hinweis:** Visualisierung vor dem Wettkampf.

```text
Editorial sports photo of a runner sitting on the track before a race, eyes closed, hands resting on knees, empty stadium blurred behind, early morning light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `recovery-zeitleiste` · Diagramm · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/recovery-zeitleiste.webp`
- **Seiten:** `blog/recovery-training-de.html`, `blog/recovery-training.html` (2 Platzierungen)
- **Alt DE:** Zeitleiste der Regeneration nach dem Training
- **Alt EN:** Recovery timeline after training
- **Hinweis:** Phasen und Zeiten exakt aus dem Abschnitt „Die Zeitleiste der Regeneration“ übernehmen.

```text
Minimal horizontal timeline with four segments of increasing length, thin gold line, small circular markers, subtle beige fill showing a recovery curve rising back to baseline. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `socken-aufbau` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/socken-aufbau.webp`
- **Seiten:** `blog/socken-anker-de.html`, `blog/socken-anker.html` (2 Platzierungen)
- **Alt DE:** Weiße Socke liegt bereit auf einem gefalteten Handtuch neben einem Glas Wasser
- **Alt EN:** A white sock laid out on a folded towel next to a glass of water
- **Hinweis:** „So baust du den Anker auf“ – Vorbereitung, Ritual.

```text
Minimal still life: a single white crew sock laid flat on a folded beige towel, a glass of water beside it, on a midnight blue bedside table, soft lamp light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `stressreset-techniken` · Illustration · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/stressreset-techniken.webp`
- **Seiten:** `blog/stress-reset-de.html`, `blog/stress-reset.html` (2 Platzierungen)
- **Alt DE:** Drei Techniken des 3-Minuten-Resets als Symbole
- **Alt EN:** The three techniques of the 3-minute reset as icons
- **Hinweis:** Icons an die drei Techniken im Artikel anpassen.

```text
Three minimal line icons in a row inside thin circular frames: lungs, a hand pressing a thumb, a stopwatch; gold strokes on midnight blue. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `theta-regeneration` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/theta-regeneration.webp`
- **Seiten:** `blog/theta-wellen-de.html`, `blog/theta-wellen.html` (2 Platzierungen)
- **Alt DE:** Person liegt nach dem Sport mit Kopfhörern entspannt auf einer Matte
- **Alt EN:** Person lying relaxed on a mat after training, wearing headphones
- **Hinweis:** Theta für Regeneration – Audio-Session nach dem Training.

```text
Editorial photo from above of an athlete lying on a dark exercise mat after training, over-ear headphones on, eyes closed, arms loose, white socks, warm low light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `schlaf-ritual` · Illustration (SVG aus Code) · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/schlaf-ritual.webp`
- **Seiten:** `funnel/blog-besser-schlafen-en.html`, `funnel/blog-besser-schlafen.html` (2 Platzierungen)
- **Alt DE:** Linienzeichnung: ein Bett, ein Mond und Kopfhörer – das Abendritual vor dem Schlaf
- **Alt EN:** Line drawing: a bed, a moon and headphones – the evening routine before sleep
- **Hinweis:** „Dein Abend-Ritual in 5 Schritten“.

```text
Editorial interior photo of a calm bedroom at night: neatly made bed with beige linen, a single warm bedside lamp, wireless earbuds case and folded white socks on the nightstand, deep blue shadows. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `remote-session` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/remote-session.webp`
- **Seiten:** `blog/blog-remote-sessions-en.html` (1 Platzierung)
- **Alt DE:** Person sitzt zu Hause mit Kopfhörern im Sessel vor einem Laptop mit Videocall
- **Alt EN:** Person at home in an armchair with headphones, in front of a laptop video call
- **Hinweis:** Fernsitzung realistisch: zu Hause, ungestört, gute Kopfhörer.

```text
Editorial photo of an adult sitting comfortably in an armchair at home, over-ear headphones on, a laptop on a small table showing a blurred video call, soft evening light, calm and private atmosphere. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `remote-technik` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/remote-technik.webp`
- **Seiten:** `blog/blog-remote-sessions-en.html` (1 Platzierung)
- **Alt DE:** Technik für die Fernsitzung: Laptop, Kopfhörer, Handy-Ständer, Glas Wasser
- **Alt EN:** Remote session gear: laptop, headphones, phone stand, glass of water
- **Hinweis:** Checkliste der technischen Voraussetzungen.

```text
Top-down flat lay on a dark desk: closed laptop, over-ear headphones, a phone on a small stand, a glass of water and a notepad, neat arrangement, gold accent light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `fern-plattform` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/fern-plattform.webp`
- **Seiten:** `blog/fernsitzungen.html`, `fernsitzungen.html` (4 Platzierungen)
- **Alt DE:** Ruhiger Arbeitsplatz mit Laptop, auf dem ein Videocall-Fenster offen ist
- **Alt EN:** Quiet workspace with a laptop showing an open video call window
- **Hinweis:** Keine echten Plattform-Logos zeigen.

```text
Editorial photo of a quiet home workspace in the evening: a laptop on a wooden desk showing a generic video call interface (blurred, no brand), a plant, a warm lamp, a closed door in the background. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `fern-vorgespraech` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/fern-vorgespraech.webp`
- **Seiten:** `blog/fernsitzungen.html`, `fernsitzungen.html` (4 Platzierungen)
- **Alt DE:** Vorgespräch: ausgedruckte Checkliste und Stift neben dem Laptop
- **Alt EN:** Pre-talk: printed checklist and pen next to the laptop
- **Hinweis:** Sicherheit beginnt im Pre-Talk: Rahmen klären, Fragen beantworten, Vertrauen aufbauen – erst dann die Induktion.

```text
Close-up editorial photo of a printed one-page checklist with a few ticked boxes and a pen, next to a laptop and a cup of tea, soft daylight, trustworthy and calm. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `fern-reichweite` · Illustration · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/fern-reichweite.webp`
- **Seiten:** `blog/fernsitzungen.html`, `fernsitzungen.html` (4 Platzierungen)
- **Alt DE:** Gepunktete Weltkarte mit feinen Verbindungslinien
- **Alt EN:** Dotted world map with fine connecting lines
- **Hinweis:** Startpunkt Frankfurt/Mitteleuropa.

```text
Minimal dotted world map in beige dots on midnight blue, a few thin gold arcs connecting one point in Central Europe to several cities worldwide. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `erfolg-athlet` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/erfolg-athlet.webp`
- **Seiten:** `funnel/blog-erfolg-hypnose-en.html`, `funnel/blog-erfolg-hypnose.html` (2 Platzierungen)
- **Alt DE:** Athlet im Spielertunnel kurz vor dem Einlauf, Augen geschlossen, Kopfhörer
- **Alt EN:** Athlete in the players’ tunnel just before walking out, eyes closed, headphones
- **Hinweis:** Kein echter Verein/Spieler erkennbar.

```text
Cinematic editorial photo of an athlete standing in a dim stadium tunnel just before walking out, headphones around the neck, eyes closed, bright pitch light at the end of the tunnel, back-lit silhouette. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `erfolg-kreislauf` · Diagramm · 1:1 (1600 × 1600)

- **Datei:** `assets/images/ki/erfolg-kreislauf.webp`
- **Seiten:** `funnel/blog-erfolg-hypnose-en.html`, `funnel/blog-erfolg-hypnose.html` (2 Platzierungen)
- **Alt DE:** Erfolgskreislauf in vier Schritten: Tiefenentspannung, mentale Stärke, bessere Erholung, Leistung
- **Alt EN:** Success cycle in four steps: deep relaxation, mental strength, better recovery, performance
- **Hinweis:** Labels: 01 Tiefenentspannung · 02 Mentale Stärke · 03 Bessere Erholung · 04 Leistung.

```text
Minimal circular diagram with four equal segments connected by clockwise arrows, thin gold strokes, each segment with a simple line icon: a wave, a target, a moon, an upward arrow. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 1:1.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `selbsthypnose-haltung` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/selbsthypnose-haltung.webp`
- **Seiten:** `funnel/blog-selbsthypnose-lernen-en.html`, `funnel/blog-selbsthypnose-lernen.html` (2 Platzierungen)
- **Alt DE:** Person sitzt aufrecht auf einem Stuhl, Augen geschlossen, Hände auf den Oberschenkeln
- **Alt EN:** Person sitting upright on a chair, eyes closed, hands resting on the thighs
- **Hinweis:** Selbsthypnose = aufrecht, wach, fokussiert (nicht schlafend).

```text
Editorial photo of an adult sitting upright on a simple chair in a calm room, feet flat on the floor, hands resting on the thighs, eyes closed, morning light through a window, minimal interior. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `selbsthypnose-ablauf` · Diagramm · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/selbsthypnose-ablauf.webp`
- **Seiten:** `funnel/blog-selbsthypnose-lernen-en.html`, `funnel/blog-selbsthypnose-lernen.html` (2 Platzierungen)
- **Alt DE:** Ablauf der ersten Selbsthypnose in fünf Phasen mit Minutenangaben
- **Alt EN:** Flow of the first self-hypnosis in five phases with minutes
- **Hinweis:** Vorbereitung 2 Min · Atem als Anker 3 Min · Vertiefung/Körperscan 3 Min · Suggestion 2 Min · Rückführung 1 Min.

```text
Minimal horizontal bar divided into five segments of different widths, thin gold outlines, small icons above each segment: a chair, lungs, a body outline, a speech bubble, an arrow back. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `hypnose-mythen` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/hypnose-mythen.webp`
- **Seiten:** `funnel/blog-was-ist-hypnose-en.html`, `funnel/blog-was-ist-hypnose.html` (2 Platzierungen)
- **Alt DE:** Taschenuhr an einer Kette liegt still auf dem Tisch
- **Alt EN:** A pocket watch on a chain lying still on a table
- **Hinweis:** Mythos „Pendeluhr“ – bewusst ruhend, nicht schwingend.

```text
Still-life photo of an old pocket watch with its chain lying motionless and flat on a dark blue table, soft gold highlight, symbolising that the swinging-watch cliché is set aside. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `hypnose-phasen` · Diagramm · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/hypnose-phasen.webp`
- **Seiten:** `funnel/blog-was-ist-hypnose-en.html`, `funnel/blog-was-ist-hypnose.html` (2 Platzierungen)
- **Alt DE:** Die vier Phasen einer geführten Hypnose als Treppe nach unten und wieder hinauf
- **Alt EN:** The four phases of a guided hypnosis as a staircase down and back up
- **Hinweis:** Phasen laut Artikel: Induktion · Vertiefung · Suggestionen · Ausleitung. Davor im Live-Setting: Pre-Talk und Set-Up (Rapport, kleine Vorübungen).

```text
Minimal diagram of a gentle staircase going down in steps and a single line returning up on the right, thin gold strokes on midnight blue, four marked points. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `sport-start` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/sport-start.webp`
- **Seiten:** `sporthypnose-en.html`, `sporthypnose.html` (2 Platzierungen)
- **Alt DE:** Sprinterin im Startblock, fokussierter Blick nach vorn
- **Alt EN:** Sprinter in the starting blocks, focused gaze ahead
- **Hinweis:** Mentale Stärke = Fokus unter Druck.

```text
Low-angle editorial sports photo of a sprinter in the starting blocks on a dark track, intense calm focus, early evening stadium light, shallow depth of field. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `sport-phasen` · Diagramm · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/sport-phasen.webp`
- **Seiten:** `sporthypnose-en.html`, `sporthypnose.html` (2 Platzierungen)
- **Alt DE:** Vier Phasen eines Sport-Audios: Induktion, Vertiefung, sportliche Suggestionen, Ausleitung
- **Alt EN:** Four phases of a sports audio: induction, deepening, sports suggestions, emergence
- **Hinweis:** Phasen exakt wie im Abschnitt „4 Phasen. Ein Ziel.“ beschriften.

```text
Minimal four-step horizontal flow with numbered circles and thin gold connecting arrows, simple line icons: lungs, a descending wave, a trophy, an upward arrow. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `sport-disziplinen` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/sport-disziplinen.webp`
- **Seiten:** `sporthypnose-en.html`, `sporthypnose.html` (2 Platzierungen)
- **Alt DE:** Vier Sportarten im Raster: Tennis, Boxen, Fußball, Laufen
- **Alt EN:** Four sports in a grid: tennis, boxing, football, running
- **Hinweis:** Auch als Collage aus eigenen Fotos möglich.

```text
Four-panel editorial photo grid with consistent dark blue grading: a tennis serve, boxing gloves resting on a bench, a football on a penalty spot, running shoes on a track; no faces. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `sport-plan` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/sport-plan.webp`
- **Seiten:** `sporthypnose-en.html`, `sporthypnose.html` (2 Platzierungen)
- **Alt DE:** Trainingstagebuch mit Wochenplan, Stoppuhr und Kopfhörern
- **Alt EN:** Training journal with weekly plan, stopwatch and headphones
- **Hinweis:** Mentaler Trainingsplan.

```text
Editorial flat lay of an open training journal with a simple weekly grid, a vintage stopwatch and wireless earbuds on a dark desk, gold pen. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `sap-socke` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/sap-socke.webp`
- **Seiten:** `sock-anchor-protocol.html`, `teaser-sock-anker.html` (3 Platzierungen)
- **Alt DE:** Eine einzelne weiße Socke in der Hand, Nahaufnahme der Struktur
- **Alt EN:** A single white sock held in a hand, close-up of the texture
- **Hinweis:** „Warum eine Socke?“ – greifbarer, immer gleicher Reiz.

```text
Macro editorial photo of a hand loosely holding a single white cotton crew sock, visible knit texture, midnight blue background, soft gold rim light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `sap-physiologie` · Illustration · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/sap-physiologie.webp`
- **Seiten:** `sock-anchor-protocol.html`, `teaser-sock-anker.html` (3 Platzierungen)
- **Alt DE:** Vereinfachte Darstellung: Ausatmen aktiviert den Vagusnerv, der Puls sinkt
- **Alt EN:** Simplified view: exhaling activates the vagus nerve, the heart rate drops
- **Hinweis:** Physiologie: Ausatmen → Vagus → Herzfrequenz runter / HRV rauf.

```text
Minimal infographic: on the left a lung outline with a long exhale arrow, in the middle a thin gold nerve line, on the right a heart-rate line that steps down to a calmer rhythm. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `lead-konditionierung` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/lead-konditionierung.webp`
- **Seiten:** `lead-magnet.html` (2 Platzierungen)
- **Alt DE:** Person sitzt abends auf der Bettkante und zieht langsam eine weiße Socke aus
- **Alt EN:** Person sitting on the edge of the bed in the evening, slowly taking off a white sock
- **Hinweis:** Das Protokoll in einem Bild.

```text
Editorial photo of an adult sitting on the edge of a bed at night, slowly pulling off a white sock, face out of frame, warm bedside lamp, deep blue shadows. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `lead-abend` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/lead-abend.webp`
- **Seiten:** `lead-magnet.html` (2 Platzierungen)
- **Alt DE:** Wohnzimmer am Abend, eine Uhr zeigt kurz vor 22 Uhr, weiße Socken auf dem Sessel
- **Alt EN:** Living room in the evening, a clock shows just before 10 pm, white socks on the armchair
- **Hinweis:** „90 Sekunden. Jeden Abend.“ – Routine.

```text
Editorial interior photo of a calm living room at night, an analogue wall clock at 21:55, a pair of white socks lying on a dark armchair, warm lamp light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `buch-mockup` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/buch-mockup.webp`
- **Seiten:** `buch.html` (1 Platzierung)
- **Alt DE:** Das Buch auf dem Schreibtisch neben weißen Socken und einem Smartphone mit HRV-Kurve
- **Alt EN:** The book on a desk next to white socks and a smartphone showing an HRV curve
- **Hinweis:** Cover später durch das echte Cover ersetzen (Mock-up in Photoshop/Canva).

```text
Editorial product photo of a dark midnight blue hardcover book lying on a wooden desk, next to folded white socks and a smartphone showing a simple heart-rate-variability line chart, warm gold side light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `buch-website` · Illustration · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/buch-website.webp`
- **Seiten:** `buch.html` (1 Platzierung)
- **Alt DE:** Buch und Smartphone, verbunden durch eine goldene Linie und einen QR-Code
- **Alt EN:** Book and smartphone connected by a gold line and a QR code
- **Hinweis:** Buch ↔ VIP-Bereich. Echten QR-Code (mindful7777.de/start) selbst einsetzen.

```text
Minimal flat illustration: an open book on the left and a smartphone on the right, connected by a thin gold dotted line passing through a small square QR-code-like symbol in the middle. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `vip-werkzeuge` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/vip-werkzeuge.webp`
- **Seiten:** `vip.html` (1 Platzierung)
- **Alt DE:** Werkzeuge aus dem VIP-Bereich: Vorlagen, Kopfhörer, Notizbuch, Atem-Timer
- **Alt EN:** Tools from the VIP area: templates, headphones, notebook, breathing timer
- **Hinweis:** „Was dich drin erwartet“ – Werkzeuge, Vorlagen, Protokolle.

```text
Top-down flat lay on midnight blue: printed one-page templates, over-ear headphones, a notebook with a gold pen, a smartphone showing a minimal breathing timer, white socks folded at the edge. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `vip-messbar` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/vip-messbar.webp`
- **Seiten:** `vip.html` (1 Platzierung)
- **Alt DE:** Brustgurt und Smartwatch mit HRV-Anzeige – messbar statt esoterisch
- **Alt EN:** Chest strap and smartwatch showing HRV – measurable, not esoteric
- **Hinweis:** Antwort auf „Klingt esoterisch?“ – Messung zeigen.

```text
Editorial product photo of a heart-rate chest strap and a smartwatch displaying a simple HRV graph, lying on a dark surface, clean and technical, gold accent light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `glossar-baender` · Diagramm · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/glossar-baender.webp`
- **Seiten:** `glossar.html` (1 Platzierung)
- **Alt DE:** Gehirnwellen-Bänder im Vergleich: Beta, Alpha, Theta, Delta
- **Alt EN:** Brainwave bands compared: beta, alpha, theta, delta
- **Hinweis:** Beta 13–30 Hz · Alpha 8–13 Hz · Theta 4–8 Hz · Delta 0,5–4 Hz. Labels selbst setzen.

```text
Minimal chart with four horizontal wave lines stacked vertically, each with lower frequency than the one above, thin gold lines, beige guides. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `glossar-messung` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/glossar-messung.webp`
- **Seiten:** `glossar.html` (1 Platzierung)
- **Alt DE:** HRV-Messung mit Brustgurt am Morgen
- **Alt EN:** HRV measurement with a chest strap in the morning
- **Hinweis:** „Körper & Messung“.

```text
Editorial photo of an adult sitting on the edge of a bed in the morning putting on a heart-rate chest strap, smartphone with a measurement screen beside them, soft daylight, face out of frame. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `index-protokolle` · Illustration · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/index-protokolle.webp`
- **Seiten:** `index.html` (1 Platzierung)
- **Alt DE:** Sieben Protokolle als Raster aus sieben Symbolen
- **Alt EN:** Seven protocols as a grid of seven icons
- **Hinweis:** Je ein Icon pro Protokoll 7777-1 bis 7777-7.

```text
Minimal grid of seven consistent line icons in thin gold circles on midnight blue: a sock, a target, a moon, a heart-rate line, a lung, a stopwatch, a stacked-layers icon. Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), beige (#F7F4EE) accents, lots of negative space, scientific and precise. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ares-beta` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/ares-beta.webp`
- **Seiten:** `ares-transformation-en.html`, `ares-transformation.html` (2 Platzierungen)
- **Alt DE:** Athlet in voller Aktion, Bewegungsunschärfe, orangefarbenes Licht
- **Alt EN:** Athlete in full action, motion blur, orange light
- **Hinweis:** Beta-Modus: maximale Spannung.

```text
High-contrast sports photo of an athlete mid-sprint with motion blur, sweat visible, hard orange side light against a near-black background. Style: high-contrast sports editorial, near-black background (#030303), accent colours signal orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ares-theta` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/ares-theta.webp`
- **Seiten:** `ares-transformation-en.html`, `ares-transformation.html` (2 Platzierungen)
- **Alt DE:** Derselbe Athlet liegt regungslos auf dem Boden, eisblaues Licht, weiße Socken
- **Alt EN:** The same athlete lying motionless on the floor, ice-blue light, white socks
- **Hinweis:** Theta-Stase: Gegenbild zu „ares-beta“ – gleiche Person/Perspektive.

```text
High-contrast photo from above of an athlete lying completely still on a dark floor, arms at the sides, white socks, cold ice-blue light, calm after intensity. Style: high-contrast sports editorial, near-black background (#030303), accent colours signal orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ares-sock` · KI-Foto · 4:3 (1600 × 1200)

- **Datei:** `assets/images/ki/ares-sock.webp`
- **Seiten:** `ares-transformation-en.html`, `ares-transformation.html` (2 Platzierungen)
- **Alt DE:** Weiße Socke in Nahaufnahme vor schwarzem Hintergrund, orangefarbene Kante
- **Alt EN:** White sock in close-up against a black background, orange edge light
- **Hinweis:** Sock Anchor im Ares-Look.

```text
Macro photo of a white crew sock held between two fingers against pure black, a thin orange rim light on one side, ice-blue reflection on the other. Style: high-contrast sports editorial, near-black background (#030303), accent colours signal orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos. Aspect ratio 4:3.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ebook-k1` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/ebook-k1.webp`
- **Seiten:** `sock-anchor-ebook.html` (1 Platzierung)
- **Alt DE:** Fokussierter Alltagsmoment: Person ist ganz in ein Buch vertieft und vergisst die Umgebung
- **Alt EN:** Focused everyday moment: a person absorbed in a book, unaware of the surroundings
- **Hinweis:** Kapitel 1 „Was ist Hypnose?“ – ein Zustand, den du aus dem Alltag kennst.

```text
Editorial photo of an adult completely absorbed in reading a book in an armchair, the room around softly blurred, warm lamp light, a sense of narrow, deep focus. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ebook-k2` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/ebook-k2.webp`
- **Seiten:** `sock-anchor-ebook.html` (1 Platzierung)
- **Alt DE:** Vorbereitung: ruhiger Raum, Handy im Flugmodus, Kopfhörer, weiße Socken
- **Alt EN:** Preparation: quiet room, phone in flight mode, headphones, white socks
- **Hinweis:** Kapitel 2 „Vorbereitung“.

```text
Editorial photo of a prepared quiet corner: an armchair, a smartphone face down, over-ear headphones on the seat, folded white socks, a glass of water, warm dim light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ebook-k3` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/ebook-k3.webp`
- **Seiten:** `sock-anchor-ebook.html` (1 Platzierung)
- **Alt DE:** Ausgedrucktes Induktions-Skript mit Notizen auf einem Holztisch
- **Alt EN:** Printed induction script with notes on a wooden table
- **Hinweis:** Kapitel 3 „Das Induktions-Skript“. Text unlesbar halten oder echten Skriptausschnitt einsetzen.

```text
Editorial close-up of a printed script page in a clean serif font (illegible), a few gold pen underlines and margin marks, on a wooden table, soft daylight. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ebook-k4` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/ebook-k4.webp`
- **Seiten:** `sock-anchor-ebook.html` (1 Platzierung)
- **Alt DE:** Person hört im Liegen eine geführte Audio-Session über Kopfhörer
- **Alt EN:** Person lying down listening to a guided audio session on headphones
- **Hinweis:** Kapitel 4 „Die Audio-Session“.

```text
Editorial photo of an adult lying on a sofa with over-ear headphones, eyes closed, a smartphone on the chest showing an audio waveform, deep blue room, gold lamp. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```

### `ebook-k5` · KI-Foto · 16:9 (1600 × 900)

- **Datei:** `assets/images/ki/ebook-k5.webp`
- **Seiten:** `sock-anchor-ebook.html` (1 Platzierung)
- **Alt DE:** Bundle als Produktbild: Tablet mit PDF, Kopfhörer, weiße Socken
- **Alt EN:** Bundle product shot: tablet with PDF, headphones, white socks
- **Hinweis:** Kapitel 5 „Das Bundle“. Echtes PDF-Cover einsetzen.

```text
Editorial product flat lay: a tablet showing a dark blue PDF cover, wireless headphones, folded white socks and a small card on midnight blue linen, gold light. Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, generous negative space, no text, no logos. Aspect ratio 16:9.
Negative: mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, light beams, halo, text, watermark, logo, distorted hands, extra fingers
```
