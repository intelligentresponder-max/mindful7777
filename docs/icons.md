# Icons und Bilder: Regeln, Bibliothek, Werkzeuge

_Stand 02.12.2026 · Auftrag: `AUFTRAG-ICONS-BILDER.md`_

## Dauerregel

> **Jede Überschrift bekommt mindestens ein Icon, das zeigt, worum es im Abschnitt geht.** Das gilt für das Amazon-Buch, die Website, den Blog, PDFs, E-Mails und alle künftigen Texte.
> **Jedes Kapitel und jeder längere Artikel hat Bilder, die den Text unterstützen.** Jedes Bild hat eine feste ID, eine geklärte Lizenz und einen Alt-Text, der es blinden Menschen beschreibt.

Gleiches Thema bedeutet immer dasselbe Icon (Vokabular unten). So lernen Leser die Icons wie eine Legende.

## Icon-Bibliotheken im Vergleich

Kriterien: (1) kommerzielle Nutzung im gedruckten Buch ohne Namensnennung, (2) schlanker Linienstil passend zu den Gold-Linien, (3) mehr als 1.000 Icons, gepflegt, als SVG selbst hostbar.

Geprüft am 02.12.2026 **live bei npm** (Version, Lizenzfeld, letzte Veröffentlichung; Pakete heruntergeladen und Icons gezählt). Die Websites der Anbieter waren aus der Arbeitsumgebung nicht erreichbar (Netzwerkregel); Zeilen mit „Web“ in der Quelle sind deshalb **nicht live bestätigt** und vor einer Nutzung auf der Anbieterseite zu prüfen.

| Set | Lizenz | Anzahl | Stil | Buch-tauglich | Quelle (Datum) |
|---|---|---|---|---|---|
| **Lucide** | ISC | 2.490 | Linie 2 px, rund | **ja** (gewählt) | npm `lucide-static` 1.85.0, veröff. 01.12.2026 (02.12.2026) |
| Tabler Icons | MIT | 5.525 (Outline) | Linie 2 px | ja (Ersatz-Set) | npm `@tabler/icons` 3.55.0, veröff. 01.12.2026 (02.12.2026) |
| Phosphor | MIT | 1.512 (Regular) | Linie, 6 Stärken | ja | npm `@phosphor-icons/core` 2.1.1, zuletzt 03/2024 (02.12.2026) |
| Iconoir | MIT | 1.383 | Linie 1,5 px | ja | npm `iconoir` 7.12.2, veröff. 11/2026 (02.12.2026) |
| Remix Icon | Apache-2.0 | 1.539 (Line) | Linie + Fläche | ja (Apache: Lizenztext beilegen) | npm `remixicon` 4.9.1, veröff. 01/2026 (02.12.2026) |
| Bootstrap Icons | MIT | 1.373 (ohne Fill) | gemischt, eher Fläche | ja, Stil passt weniger | npm `bootstrap-icons` 1.13.2, veröff. 10/2026 (02.12.2026) |
| Material Symbols | Apache-2.0 | > 3.000 | Linie/Fläche, variabel | ja (Apache: Lizenztext beilegen) | npm `@material-symbols/svg-400` 0.49.0, veröff. 11/2026 (02.12.2026) |
| Ionicons | MIT | 421 (Outline) | Linie | nein (zu wenige Linien-Icons) | npm `ionicons` 8.1.1 (02.12.2026) |
| Heroicons | MIT | 324 | Linie 1,5 px | nein (< 1.000) | npm `heroicons` 2.2.0 (02.12.2026) |
| Feather | MIT | 287 | Linie 2 px | nein (< 1.000, kaum gepflegt, Vorläufer von Lucide) | npm `feather-icons` 4.29.2, zuletzt 2024 (02.12.2026) |
| Font Awesome Free | Icons CC BY 4.0 | 2.001 Solid / 273 Regular | überwiegend Fläche | nein (**Namensnennung Pflicht**) | npm `@fortawesome/fontawesome-free` 7.3.1, LICENSE.txt (02.12.2026) |
| Iconify | je Set verschieden | > 200.000 (Sammlung) | alle | Suchwerkzeug, keine eigene Lizenz | npm `@iconify/json` 2.2.565, MIT nur für das Paket (02.12.2026) |
| Streamline (Free) | laut Anbieter Namensnennung für freie Sets | – | gemischt | nein, solange nicht live geprüft | Web, nicht erreichbar |
| Noun Project | Namensnennung oder Abo | > 5 Mio. | gemischt | nur mit Abo | Web, nicht erreichbar |
| Flaticon | Namensnennung oder Abo | > 10 Mio. | gemischt | nur mit Abo | Web, nicht erreichbar |

**Entscheidung: Lucide.** Freie ISC-Lizenz ohne Namensnennungspflicht im Produkt, schlanker 2-px-Linienstil wie die Gold-Linien des ACCIO-Designs, 2.490 Icons, aktiv gepflegt (Veröffentlichung am Vortag), alle Motive des Vokabulars vorhanden. **Ersatz-Set:** Tabler Icons (MIT, gleicher Linienstil), falls ein Motiv fehlt. Font Awesome, Noun Project und Flaticon nur, wenn ein Motiv nirgends sonst existiert.

**Hinweis ISC (ehrlich formuliert):** ISC verlangt, dass der Lizenztext „allen Kopien der Software“ beiliegt. Für gerenderte Icons in einem Buch ist das nach üblicher Lesart keine Namensnennungspflicht. Sicher und kostenlos: im Buch-Impressum eine Zeile „Icons: Lucide (ISC-Lizenz), lucide.dev“. Auf der Website liegt der Lizenztext unter `assets/icons/LICENSE-lucide.txt`.

## So sind die Icons eingebaut

- **Selbst gehostet:** `assets/icons/<name>.svg` (nur benötigte Icons) + `assets/icons/LICENSE-lucide.txt`. Kein CDN.
- **Vokabular:** `assets/icons/vokabular.json` – Themen → Icon, Stichworte (DE + EN), Standard-Thema je Seite, Tabu-Liste.
- **Website:** Inline-SVG direkt vor dem Überschriftentext, `aria-hidden="true" focusable="false"` (die Überschrift trägt die Bedeutung, Screenreader lesen das Icon nicht vor). Klasse `.m7-icon`: 1 em, Gold, Abstand 0,4 em; Ares-Seiten Orange.
- **Script:** `python3 scripts/icons_einsetzen.py` setzt fehlende Icons (idempotent), `--check` prüft nur, `--liste` zeigt die Zuordnung. Überschriften, deren Text ein Script austauscht (Sprachwechsel), bekommen einen inneren `<span>`, damit das Icon bleibt.
- **Ausnahmen:** Impressum und Datenschutz (DE/EN) – Liste `AUSNAHMEN` im Script.
- **Neue Seite:** Seite schreiben → `python3 scripts/icons_einsetzen.py` → Zuordnung mit `--liste` prüfen. Passt ein Icon nicht, Stichwort in `vokabular.json` ergänzen (nicht das SVG von Hand ändern).
- **Buch (Druck):** `node scripts/buch-export.mjs` legt jedes Icon schwarz als `buch/icons/<name>.svg` und `.pdf` (Vektor) ab. Linienstärke bei 10 mm Icon-Größe ≈ 2,4 pt, selbst bei 3 mm noch ≈ 0,7 pt (Vorgabe ≥ 0,5 pt).
- **Kindle-E-Book:** `buch/icons/<name>@2x.png` (96 × 96 px, doppelte Größe), weil SVG nicht auf allen Geräten angezeigt wird.

### Icons im Buch-Manuskript

Direkt über der Überschrift ein Kommentar, das Satzprogramm (Word, Vellum, Atticus) bzw. ein späteres Build setzt daraus das Icon:

```markdown
<!-- icon: timer -->
## Das Sock-Anchor-Protokoll
```

Wiederkehrende Kästen: **Protokoll-Box** = `list-checks`, **Messpunkt** = `ruler`, **Achtung** = `shield-alert`. Vorlage: `docs/buch/manuskript-vorlage.md`.

## Vokabular

Tabu (Markenregel, keine Esoterik): `sparkles`, `wand-sparkles`, `gem`, `flame`, `infinity`, `eye`, `sun-moon`, `orbit`, `flower` und alles, was nach Magie, Aura oder Kosmos aussieht. Der Medien-Check bricht bei Tabu-Icons ab.

| Thema | Theme | Icon |
|---|---|---|
| Glossar | Glossary | `book-a` |
| Quellen | Sources | `book-marked` |
| FAQ / Frage | FAQ / question | `circle-help` |
| Akut / Notfall | Acute / emergency | `life-buoy` |
| Disclaimer / Sicherheit | Disclaimer / safety | `shield-alert` |
| Hypnose / Trance | Hypnosis / trance | `armchair` |
| Grenzen: was es nicht ist | Limits: what it isn't | `ban` |
| VIP / Leser-Bonus | VIP / reader bonus | `key-round` |
| Stimmen / Zitate | Voices / quotes | `message-square-quote` |
| Autor / Person | Author / person | `user-round` |
| Buch | Book | `book-open` |
| Blog / Artikel | Blog / articles | `newspaper` |
| Kontakt / E-Mail | Contact / e-mail | `mail` |
| Community | Community | `users` |
| Glücksrad | Wheel | `ferris-wheel` |
| Bonus / was du bekommst | Bonus / what you get | `gift` |
| Werkzeuge / Vorlagen | Tools / templates | `wrench` |
| Audio / geführte Session | Audio / guided session | `headphones` |
| Reichweite | Reach | `globe` |
| Sinneskanal | Sensory channel | `ear` |
| Fernsitzung / Aufzeichnung | Remote session / recording | `video` |
| Plattform / Technik | Platform / tech | `monitor` |
| Zu Hause / ohne Anreise | At home / no travel | `house` |
| Forschung / Wissenschaft | Research / science | `flask-conical` |
| Verlauf / Ergebnis | Progress / results | `chart-line` |
| Messen / Messpunkt | Measuring | `ruler` |
| HRV / Puls | HRV / pulse | `heart-pulse` |
| Kalibrierung | Calibration | `sliders-horizontal` |
| Morgen-Stack | Morning stack | `sunrise` |
| Schlaf-Anker | Sleep anchor | `moon` |
| 7-Protokolle-Stack | 7-protocol stack | `layers-3` |
| 21-Tage-Plan / Notizen | 21-day plan / notes | `notebook-pen` |
| Konditionierung (Pavlov) | Conditioning (Pavlov) | `bell-ring` |
| Vagus-Nerv / Nervensystem | Vagus nerve / nervous system | `activity` |
| Atmung | Breathing | `wind` |
| Gehirnwellen Beta / Alpha / Theta | Brainwaves beta / alpha / theta | `audio-waveform` |
| Stress / Cortisol | Stress / cortisol | `gauge` |
| Anker | Anchor | `anchor` |
| 90 Sekunden / Timer | 90 seconds / timer | `timer` |
| Abend / After Work | Evening / after work | `sunset` |
| Erholung / Regeneration | Recovery | `bed` |
| Arbeit / Input-Fenster | Work / input windows | `laptop` |
| Bewegung / Sport | Movement / sport | `dumbbell` |
| Erfolg / Stärke | Success / strength | `trophy` |
| Fokus | Focus | `target` |
| Reset | Reset | `rotate-ccw` |
| Sprache / NLP | Language / NLP | `message-square-text` |
| Geste / Kinästhetisch | Gesture / kinaesthetic | `hand` |
| Visuell / Look | Visual / look | `image` |
| Weiße Socke / Stil | White sock / style | `shirt` |
| Wiederholen / Gewohnheit | Repeat / habit | `repeat` |
| Schritt für Schritt | Step by step | `footprints` |
| Pre-Talk / Checkliste | Pre-talk / checklist | `clipboard-list` |
| Überblick | Overview | `layout-grid` |
| Orientierung / Weg | Orientation / path | `compass` |
| Nächster Schritt | Next step | `circle-arrow-right` |
| Protokoll-Box | Protocol box | `list-checks` |
| Tagesplan | Day plan | `calendar-check` |
| Grundlagen / Gehirn | Basics / brain | `brain` |
| Kapitel | Chapter | `book-open` |
| Messpunkt-Box | Measuring box | `ruler` |
| Achtung-Box | Caution box | `shield-alert` |

## Bilder

- **Manifest:** `assets/bilder.json` – eine Quelle für alle Bilder (Web + Buch): `id`, `bereich`, `datei`, `format`, `alt_de/en`, `bildunterschrift_de/en`, `quelle`, `lizenz`, `lizenz_status`, `fotograf`, `abgerufen_am`, bei Buchbildern `buch` (Kapitel, Rolle, Pixel, Datei).
- **Eine ID gilt für immer.** Wird ein Bild ersetzt, bleibt die ID, nur die Datei ändert sich. Dieselbe ID für Buch und Website, wenn das Motiv passt (`bereich: beides`).
- **Feste Pfade:** Web `assets/images/ki/<id>.webp` (1600 px) + `<id>-800.webp` (srcset). Buch `buch/bilder/<id>.png` (300 dpi, Graustufen) bzw. `.svg`/`.pdf` bei Diagrammen.
- **Kein Hotlinking.** Stock-Bilder herunterladen und selbst hosten.
- **Absolute URLs** (Sitemap, JSON-LD) nur aus `BASE` in `scripts/bild_slots.py`.
- **Diagramme** als SVG aus Code: `python3 scripts/diagramme.py`, danach `node scripts/buch-export.mjs` (PNG/PDF fürs Buch, WebP fürs Web).
- **Prompts + kostenlose Stock-Suche:** `python3 scripts/bild_prompts.py` → `docs/bild-auftrag.md`.
- **Platzierung auf der Website:** `python3 scripts/bild_slots.py` (setzt Slots, frischt Alt-Texte/Bildunterschriften auf, schreibt Bild-Einträge in `sitemap.xml`).
- **Prüfung:** `python3 scripts/medien_check.py` (läuft bei jedem PR, `.github/workflows/medien-check.yml`).

### Alt-Texte

- Beschreiben, **was zu sehen ist und warum es dort steht** („Hand stoppt einen Küchentimer bei 90 Sekunden, daneben eine weiße Socke“, nicht „Bild Timer“).
- Höchstens ca. 125 Zeichen (der Check warnt ab 125, Fehler ab 150). Ohne „Bild von“/„Foto von“. Kein Keyword-Stapeln.
- **Diagramme:** kurzer Alt-Text + die Kernaussage als Bildunterschrift (`figcaption`).
- **Dekorative Bilder** (Spiralen-Wasserzeichen): `alt=""` + `aria-hidden="true"`. **Icons an Überschriften:** dekorativ (siehe oben).

### Bild-SEO

`width`/`height` immer (kein Springen beim Laden), `loading="lazy"` außer beim ersten Bild der Seite, `decoding="async"`, `srcset` 800/1600, WebP, `figure` + `figcaption`, Bild-Einträge in `sitemap.xml`, Cover als `image` im Book-JSON-LD (`cover` in `assets/buch-config.js`).
