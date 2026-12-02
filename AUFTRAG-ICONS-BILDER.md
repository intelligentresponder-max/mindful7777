# Auftrag für Claude Code: Icons und Bilder für das Buch, die Website und alle künftigen Texte

Stand: 02.12.2026 · Repo `intelligentresponder-max/mindful7777` · Live: https://intelligentresponder-max.github.io/mindful7777/
Vorher lesen: `CLAUDE.md`, `knowledge/markenrichtlinie.md`, `knowledge/verbotene_phrasen.md`, `docs/buch/gliederung.md`, `scripts/bild_slots.py`, `assets/bild-slots.js`.
Vorgänger-Auftrag: `AUFTRAG-AMAZON-BUCH.md`. Dessen Schritte 2–6 sind erledigt (PRs #11–#26).

## Freigabe durch André (gilt weiter)

- Du darfst PRs **selbst mergen**, sobald André einen Befehl gibt („mach weiter“, „los“, „7*7“).
- Bei Wahlmöglichkeiten entscheidest du **proaktiv für die Lösung, die auf Amazon am meisten Bücher verkauft**. Begründe das in einem Satz im PR.
- Weiterhin verboten: erfundene Rezensionen, Zahlen oder „Bestseller“-Angaben; Preise oder Zahlungslinks; Secrets im Repo; Dateien löschen (stattdessen nach `archiv/` verschieben); Bilder ohne geklärte Lizenz.

## Die neue Dauerregel (in `CLAUDE.md` und `knowledge/markenrichtlinie.md` übernehmen)

> **Jede Überschrift bekommt mindestens ein Icon, das zeigt, worum es im Abschnitt geht.** Das gilt für das Amazon-Buch, die Website, den Blog, PDFs, E-Mails und alle künftigen Texte.
> **Jedes Kapitel und jeder längere Artikel hat Bilder, die den Text unterstützen.** Jedes Bild hat eine feste ID, eine geklärte Lizenz und einen Alt-Text, der es blinden Menschen beschreibt.

---

## Schritt 1: Stand prüfen

![Schritt 1: Stand prüfen](docs/auftrag-bilder/schritt-01-git-merge.svg)

- `git pull`, offene PRs prüfen. Konfliktfreie PRs von dir mergen.
- Bestand zählen und im ersten PR notieren:
  - Überschriften (`h1`–`h3`) auf öffentlichen Seiten, davon mit Icon
  - vorhandene Bild-Slots (`data-bild`) und wie viele davon in `FERTIG` eingetragen sind
  - Bilder in `assets/images/`, die einen leeren Alt-Text oder keinen Alt-Text haben
- **Fertig, wenn:** die Ausgangszahlen im PR-Text stehen. An ihnen misst du den Fortschritt.

## Schritt 2: Icon-Bibliotheken prüfen und eine auswählen

![Schritt 2: Icon-Bibliotheken prüfen](docs/auftrag-bilder/schritt-02-search-check.svg)

Prüfe **alle gängigen freien Icon-Sets** live auf ihrer Website bzw. bei npm. Lizenzen ändern sich, deshalb den Stand nie aus dem Gedächtnis übernehmen. Kriterien:
1. Lizenz erlaubt kommerzielle Nutzung **im gedruckten Buch** ohne Namensnennung.
2. Schlanker Linienstil, passend zu den Gold-Linien des ACCIO-Designs.
3. Mehr als 1.000 Icons, aktiv gepflegt, als SVG zum Selbst-Hosten verfügbar.

Kandidaten (mindestens diese prüfen): Lucide, Tabler Icons, Phosphor, Heroicons, Material Symbols, Bootstrap Icons, Iconoir, Feather, Ionicons, Remix Icon, Font Awesome Free, Streamline (Free), Iconify (Sammelsuche über alle Sets), Noun Project, Flaticon.

**Vorauswahl (von Claude geprüft am 02.12.2026):** **Lucide**, npm `lucide-static` 1.85.0, Lizenz ISC, 2.490 Icons, Linienstil. Die Schritt-Karten in diesem Auftrag sind damit gebaut. Ersatz-Set, falls ein Motiv fehlt: **Tabler Icons** (MIT). Font Awesome Free (CC BY 4.0 verlangt Namensnennung), Noun Project und Flaticon (Namensnennung oder Abo) nur verwenden, wenn ein Motiv nirgends sonst zu finden ist.

- Ergebnis als Tabelle in `docs/icons.md` (Set · Lizenz · Anzahl · Stil · Buch-tauglich ja/nein · Quelle mit Datum).
- Icons **selbst hosten** unter `assets/icons/<name>.svg`. Nur die Icons kopieren, die tatsächlich gebraucht werden, plus die Lizenzdatei `assets/icons/LICENSE-lucide.txt`. Kein CDN, damit nichts bricht, wenn ein Anbieter umzieht.
- **Fertig, wenn:** `docs/icons.md` vorhanden ist und die Entscheidung im PR begründet ist.

## Schritt 3: Ein Icon pro Überschrift, mit festem Vokabular

![Schritt 3: Ein Icon pro Überschrift](docs/auftrag-bilder/schritt-03-heading.svg)

Gleiches Thema bedeutet immer dasselbe Icon. So lernen Leser die Icons wie eine Legende. Lege die Zuordnung in `assets/icons/vokabular.json` ab. Startwerte, alle in Lucide vorhanden:

| Thema | Icon | Thema | Icon |
|---|---|---|---|
| Atmung | `wind` | Messen / Messpunkt | `ruler` |
| HRV / Puls | `heart-pulse` | Verlauf / Ergebnis | `chart-line` |
| Vagus-Nerv / Nervensystem | `activity` | Protokoll-Box | `list-checks` |
| Anker | `anchor` | 21-Tage-Plan / Notizen | `notebook-pen` |
| Konditionierung (Pavlov) | `bell-ring` | 7-Protokolle-Stack | `layers-3` |
| Gehirnwellen Beta/Alpha/Theta | `audio-waveform` | Kalibrierung | `sliders-horizontal` |
| 90 Sekunden / Timer | `timer` | Fokus | `target` |
| Morgen-Stack | `sunrise` | Arbeit / Input-Fenster | `laptop` |
| Schlaf-Anker | `moon` | Bewegung / Sport | `dumbbell` |
| Grundlagen / Gehirn | `brain` | Schritt für Schritt | `footprints` |
| Pre-Talk / Checkliste | `clipboard-list` | FAQ / Frage | `circle-help` |
| Disclaimer / Sicherheit | `shield-alert` | Quellen | `book-marked` |
| Glossar | `book-a` | Buch | `book-open` |
| VIP / Leser-Bonus | `key-round` | Kontakt | `mail` |

**Tabu (Markenregel, keine Esoterik):** `sparkles`, `wand-sparkles`, `gem`, `flame`, `infinity`, `eye`, `sun-moon`, `orbit`, `flower` und alles, was nach Magie, Aura oder Kosmos aussieht.

Umsetzung Website:
- Icon als Inline-SVG direkt vor dem Überschriftentext, mit `aria-hidden="true" focusable="false"`. Die Überschrift selbst trägt die Bedeutung, deshalb liest der Screenreader das Icon nicht vor.
- Klasse `.m7-icon`: 1em groß, `stroke: currentColor` bzw. Gold, Abstand `.4em`. Auf Ares-Seiten in Orange.
- Ein Script `scripts/icons_einsetzen.py` (idempotent wie `bild_slots.py`) setzt die Icons anhand von `vokabular.json` und einer Seiten-Zuordnung ein. Mit `--check` prüft es nur.
- **Fertig, wenn:** `python3 scripts/icons_einsetzen.py --check` auf allen öffentlichen Seiten 0 Überschriften ohne Icon meldet. Ausnahmen (z. B. Impressum/Datenschutz) stehen in einer Liste im Script.

## Schritt 4: Bilder zukunftssicher ablegen und verlinken

![Schritt 4: Bilder zukunftssicher verlinken](docs/auftrag-bilder/schritt-04-link-2.svg)

- **Eine Quelle für alle Bilder:** `assets/bilder.json` (Manifest). Pro Bild: `id`, `bereich` (web/buch/beides), `datei`, `format`, `alt_de`, `alt_en`, `bildunterschrift_de/en`, `quelle` (KI-Tool + Prompt-ID oder Stock-URL), `lizenz`, `fotograf`, `abgerufen_am`. `scripts/bild_slots.py` liest daraus bzw. wird darauf umgestellt. Bestehende Slots weiter verwenden, keine IDs umbenennen.
- **Feste Pfade nach ID:** Web `assets/images/ki/<id>.webp` (1600 px breit, dazu `<id>-800.webp` für `srcset`). Buch `buch/bilder/<id>.tif` oder `.png` (300 dpi, Graustufen-geprüft). **Eine ID gilt für immer.** Wird ein Bild ersetzt, bleibt die ID, nur die Datei ändert sich.
- **Kein Hotlinking:** Stock-Bilder herunterladen und selbst hosten, nie die Bild-URL von Unsplash/Pexels einbinden.
- **Absolute URLs** (og:image, JSON-LD, Sitemap) nur aus einer Konstante bauen: `BASE = "https://intelligentresponder-max.github.io/mindful7777/"` in `bild_slots.py`. Bei einem späteren Domainwechsel ändert man dann eine Zeile.
- Dateinamen sprechend und klein: `kapitel-06-sock-anchor-timer.webp` statt `IMG_2041.jpg`. Die ID ist der Dateiname.
- **Fertig, wenn:** alle Bilder im Repo im Manifest stehen und der Link-Checker keine Bild-404 meldet.

## Schritt 5: Alt-Texte für blinde Menschen und Bild-SEO

![Schritt 5: Alt-Texte und Bild-SEO](docs/auftrag-bilder/schritt-05-accessibility.svg)

Regeln für jeden Alt-Text (DE und EN):
- Beschreibt, **was zu sehen ist und warum es dort steht**. Beispiel: „Hand stoppt einen Küchentimer bei 90 Sekunden, daneben eine weiße Socke“, nicht „Bild Timer“.
- Höchstens ca. 125 Zeichen. Ohne „Bild von“ oder „Foto von“. Kein Keyword-Stapeln, das Hauptthema der Seite darf aber natürlich vorkommen.
- **Diagramme:** Kurzer Alt-Text plus die Kernaussage als Text in der `figcaption` oder in einer Liste darunter. So bekommen Screenreader-Nutzer den Inhalt vollständig.
- **Rein dekorative Bilder** (z. B. das Spiralen-Wasserzeichen): `alt=""` und `aria-hidden="true"`.
- **Icons an Überschriften:** dekorativ, siehe Schritt 3.

Bild-SEO:
- Immer `width`/`height` (kein Springen beim Laden), `loading="lazy"` außer beim ersten Bild der Seite, `decoding="async"`, `srcset` 800/1600, WebP.
- `figure` + `figcaption` für alle Inhaltsbilder.
- **Bild-Sitemap:** `<image:image>`-Einträge in `sitemap.xml` für jede Seite mit fertigen Bildern (aus dem Manifest erzeugen).
- `buch.html`: Coverbild als `image` im Book-JSON-LD, sobald es existiert.
- **Fertig, wenn:** das Prüfscript (Schritt 8) 0 Inhaltsbilder ohne Alt-Text und 0 ohne Maße meldet.

## Schritt 6: Prompt-Generator für KI-Bilder und kostenlose Stockfotos

![Schritt 6: Prompt-Generator](docs/auftrag-bilder/schritt-06-square-terminal.svg)

Baue `scripts/bild_prompts.py`. Es liest `assets/bilder.json` und `docs/buch/gliederung.md` und schreibt `docs/bild-auftrag.md` mit einem Block pro Bild:

1. **KI-Prompt (EN)** = Motiv + Stil-Baustein aus `STYLE` (m7 / ares / diagramm / **buch-sw**) + `NEGATIVE` aus `bild_slots.py`. Neuer Stil `buch-sw`: Graustufen, starker Hell-Dunkel-Kontrast, druckt sauber auf Schwarz-Weiß-Papier, keine Farbverläufe, die grau versumpfen.
2. **Seitenverhältnis und Pixel** passend zum Zielformat (Web 16:9/4:3, Buch laut Tabelle in `gliederung.md`, z. B. Kapitelauftakt 1346 × 898 px bei 300 dpi).
3. **Stock-Suche, kostenlos:** zwei bis drei englische Suchbegriffe und fertige Suchlinks für
   - Unsplash: `https://unsplash.com/s/photos/<begriffe>`
   - Pexels: `https://www.pexels.com/search/<begriffe>/`
   - Pixabay: `https://pixabay.com/images/search/<begriffe>/`
   - Openverse (CC-Suche): `https://openverse.org/search/image?q=<begriffe>&license_type=commercial`
   - Wikimedia Commons, nur für Sachmotive (z. B. Anatomie-Grafiken): Lizenz je Bild prüfen
4. **Prüfpunkte** zum Abhaken: Lizenz notiert · keine erkennbare Person ohne Model-Release fürs Cover · Graustufen-Test (Buch) · Alt-Text DE/EN · Markenregel (keine Esoterik-Motive).

Lizenzhinweise, die du live gegenprüfst und in `docs/icons.md` bzw. `docs/bild-auftrag.md` vermerkst: Unsplash, Pexels und Pixabay erlauben in der Regel kommerzielle Nutzung ohne Namensnennung. Unveränderten Weiterverkauf des Bildes erlauben sie nicht. Das Buch ist kein Weiterverkauf, trotzdem die aktuelle Lizenz je Anbieter lesen und mit Datum notieren. **Fürs Cover lieber KI-Bild oder eigenes Foto**, damit niemand anderes dasselbe Motiv nutzt.

- Diagramme (Atemkurve, 5 Schritte, Beta→Theta, 7er-Stack, HRV-Tabelle) **nicht** als KI-Bild, sondern als SVG aus Code bauen (wie die Schritt-Karten hier). Das ist scharf im Druck, lässt sich in Graustufen umwandeln und ist ohne Lizenzrisiko.
- **Fertig, wenn:** `python3 scripts/bild_prompts.py` ohne Fehler läuft und für jedes Bild im Manifest einen vollständigen Block erzeugt.

## Schritt 7: Das Buch bekommt Icons und Bilder

![Schritt 7: Das Buch bekommt Bilder](docs/auftrag-bilder/schritt-07-book-open-text.svg)

Grundlage: `docs/buch/gliederung.md`, mit 12 Kapiteln, je einem Kapitelbild, ca. 8 Diagrammen und 2–4 Hochformat-Bildern.

- **Manifest füllen:** 12 Kapitelbilder (`buch-k01` … `buch-k12`, Motive aus der Tabelle in `gliederung.md`), Diagramme (`buch-d-atemkurve`, `buch-d-5-schritte`, `buch-d-beta-theta`, `buch-d-stack-7`, `buch-d-hrv-tabelle`, `buch-d-21-tage`, `buch-d-vagus`, `buch-d-reiz-reset`), Hochformat (`buch-h-k04`, `buch-h-k06`, `buch-h-k11`). Wo das Motiv zur Website passt, **dieselbe ID wie auf der Website** verwenden. Dann erkennt man Buch und Website wieder.
- **Icons im Manuskript:** Syntax in Markdown direkt über der Überschrift: `<!-- icon: timer -->` und darunter `## Das Sock-Anchor-Protokoll`. Das Buch-Build (oder ein späterer Satz in Word/Vellum/Atticus) setzt daraus das Icon. Wiederkehrende Kästen: **Protokoll-Box** = `list-checks`, **Messpunkt** = `ruler`, **Achtung** = `shield-alert`.
- **Druck (KDP Taschenbuch, Innenteil Schwarz-Weiß):** Icons als Vektor (SVG → PDF), Linienstärke ≥ 0,5 pt. Fotos 300 dpi, in Graustufen geprüft. Bild bis zum Seitenrand nur mit Beschnittzugabe (KDP-Vorgaben live prüfen).
- **Kindle-E-Book:** Icons als PNG in doppelter Größe (SVG wird nicht überall angezeigt). **Jedes Bild bekommt seinen Alt-Text auch im E-Book.** Das hilft blinden Lesern und verbessert die Barrierefreiheits-Angaben bei Amazon.
- **„Blick ins Buch“ (Kapitel 1–3) zuerst bebildern.** Diese Seiten sehen Käufer bei Amazon, bevor sie kaufen. Hier bringen Bilder die meisten Verkäufe.
- Auf `buch.html` im Abschnitt „Blick ins Buch“ die Kapitel-Icons aus dem Vokabular neben den Kapiteltiteln zeigen (Feld `kapitel` in `assets/buch-config.js`, um `icon` erweitern).
- **Fertig, wenn:** alle Buch-Bilder mit Prompt, Alt-Text und Format im Manifest stehen und die Diagramme als SVG unter `buch/bilder/` liegen (Kapitel 1–3 vollständig).

## Schritt 8: Lizenzen sichern und Prüfscript bauen

![Schritt 8: Lizenzen und Prüfscript](docs/auftrag-bilder/schritt-08-shield-check.svg)

Baue `scripts/medien_check.py` (nur lesen, nichts ändern) und lass es in `.github/workflows/` bei jedem PR laufen. Es meldet:
- Überschriften ohne Icon (Ausnahmeliste beachten)
- Tabu-Icons aus Schritt 3
- `<img>` ohne `alt`, ohne `width`/`height` oder mit Fremd-URL (Hotlink)
- Bilder im Repo, die nicht im Manifest stehen, und Manifest-Einträge ohne `lizenz`
- Alt-Texte über 150 Zeichen oder mit „Bild von“ / „image of“
- Verbotswörter aus `knowledge/verbotene_phrasen.md` in Alt-Texten und Bildunterschriften

**Fertig, wenn:** der Check grün ist und im Workflow läuft.

## Schritt 9: Bericht an André

![Schritt 9: Bericht an André](docs/auftrag-bilder/schritt-09-clipboard-check.svg)

5 Zeilen, ohne Fachbegriffe:
1. Wie viele Überschriften jetzt ein Icon haben (vorher → nachher)
2. Wie viele Bilder fertig sind und wie viele noch auf ein KI-Bild oder Foto warten
3. Wo André die Prompts findet (`docs/bild-auftrag.md`) und wie er ein fertiges Bild einträgt (Datei hochladen + ID nennen, den Rest machst du)
4. Was im Buch schon bebildert ist (Kapitel 1–3 zuerst)
5. Was nur André tun kann: KI-Bilder erzeugen bzw. Fotos machen, Cover-Foto aussuchen

---

### Bildnachweis für diesen Auftrag
Die Schritt-Karten (`docs/auftrag-bilder/`) sind von Claude als SVG gebaut. Die Icons stammen aus Lucide (`lucide-static` 1.85.0, ISC-Lizenz, siehe `docs/auftrag-bilder/LUCIDE-LICENSE.txt`). Jede Karte hat `<title>` und `<desc>` für Screenreader.
