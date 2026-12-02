# Content-Workflow — neue Inhalte veröffentlichen
Stand 2026-12-01 · ersetzt die alte Fassung (Bibliotheksseite `pages/library.html` und
Gumroad gibt es nicht mehr)

Die Website ist die Infoseite zum Buch, mit Blog und kostenlosem VIP-Bereich für Leser.
Neue Inhalte entstehen meist so: **Idee → Entwurf im Claude-Projekt → Umsetzung mit
Claude Code → Pull Request → Merge → live** (GitHub Pages, wenige Minuten).
Einrichtung des Claude-Projekts: `docs/claude-projekt/ANLEITUNG.md`.

## Vor jedem Inhalt
- Sprache: `knowledge/verbotene_phrasen.md`, `knowledge/markenrichtlinie.md`,
  Begriffe aus `knowledge/glossar.md`, Hinweise aus `knowledge/disclaimer.md`.
- Mindestens **DE + EN**; Aufbau für FR siehe `docs/mehrsprachigkeit.md`.
- Keine Heils- oder Erfolgsversprechen; Möglichkeiten statt Garantien.

## 1. Blog-Artikel
1. Entwurf nach `docs/claude-projekt/content-vorlagen.md` (Titel ≤ 60 Zeichen,
   Description ≤ 155 Zeichen, 3 Abschnitte, Glossar, CTA, Disclaimer).
2. Datei: `blog/<nr>-<slug>.html` nach dem Muster `blog/03-vagusnerv-atmung.html`
   (DE im HTML, EN – optional FR – im `i18n`-Wörterbuch) **oder**, wenn die englische
   Fassung eigene Suchtreffer bringen soll, als Paar `blog/<slug>-de.html` + `blog/<slug>.html`
   mit gegenseitigen `hreflang`-Links (siehe `docs/mehrsprachigkeit.md`).
3. Pflicht im `<head>`: `<title>`, `meta description`, `canonical` (auf sich selbst),
   `og:title`, `og:description`, `og:image` (1200 × 630, vorhandenes Bild aus `assets/images/`
   oder `og-default.jpg`).
4. Bilder nur lokal (`assets/images/stock/`, Nachweis in `CREDITS.md`), max. 1400 px breit,
   **Alt-Text beschreibt, was zu sehen ist** (kein Dateiname, kein „Bild“), Rahmen 1 px `#D4A574`.
   Jedes Bild in `assets/bilder.json` eintragen (ID, Lizenz, Alt DE/EN); geplante Bilder als Slot über
   `scripts/bild_slots.py`, Prompts mit `python3 scripts/bild_prompts.py` (`docs/bild-auftrag.md`).
4b. **Link-Vorschau für X & Co.:** `python3 scripts/social_meta.py` ergänzt `twitter:card` (großes Bild),
   `twitter:title/description` und den Alt-Text des Vorschaubilds aus `assets/bilder.json`.
4a. **Icons:** `python3 scripts/icons_einsetzen.py` – jede Überschrift bekommt ihr Icon aus dem Vokabular
   (`docs/icons.md`).
5. Vor `</body>`: `<script src="../assets/thema-vorschlagen.js" defer></script>`.
6. Eintragen: Karte im Wissens-Cluster von `index.html` (DE im HTML + EN im Wörterbuch),
   `sitemap.xml` (`lastmod` = heute).

## 2. VIP-Inhalt (nur für Leser)
Verschlüsselt pflegen – Passwort nie ins Repo oder ins Claude-Projekt:
```bash
read -rs VIP_PASSWORT; export VIP_PASSWORT
```
```bash
node scripts/vip-tresor.mjs entschluesseln
```
`vip/_quelle/inhalt.html` bearbeiten (Blöcke `data-lang="de"` / `"en"`), dann:
```bash
node scripts/vip-tresor.mjs verschluesseln
```
Nur `vip/inhalt.enc.json` committen. Details: `docs/kit-vip-einrichtung.md`.
Neue Inhalte auch auf der Infoseite `vip.html` („Was dich drin erwartet“) nachtragen.

## 3. Buch
Titel, Untertitel, Amazon-Links (DE/COM/FR) und Kit-Formular nur in `assets/buch-config.js`.

## 4. Audio / PDF-Downloads
- Dateien: `assets/audio/<slug>-de.mp3` / `-en.mp3`, PDFs unter `content/pdf/<slug>-de.pdf` / `-en.pdf`.
- Erst verlinken, wenn die Datei im Repo liegt. Bis dahin „in Produktion“ schreiben, nie ✓.
- Sobald die Sock-Anchor-MP3 existiert: Player in `sock-anchor-ebook.html` Kapitel 4 einsetzen
  (Wartungskommentar dort), MP3-Zeile in Kapitel 5 wieder aufnehmen, VIP-Karte „in Produktion“ ändern.

## 5. Prüfen vor dem Merge
```bash
python3 -I -B scripts/link_checker.py
```
```bash
git checkout reports/link_check_report.txt
```
- 0 tote lokale Pfade; Report nicht committen.
- `python3 scripts/medien_check.py` grün (Icons, Alt-Texte, Bildmaße, Lizenzen; läuft auch automatisch im PR).
- Browser bei 390 px: kein Querscrollen, keine JS-Fehler, jede Sprache umschaltbar,
  `<html lang>` folgt der Sprache.
- Markencheck (Schnelltest in `knowledge/verbotene_phrasen.md`).
- Seiten, die nicht in die Suche gehören (Funnel-Ergebnisse, Einladungsbereiche, Tools):
  `<meta name="robots" content="noindex, follow">` – die `robots.txt` greift unter
  `github.io/mindful7777/` nicht.

## 6. Git
Über Claude Code: eigener Branch + Pull Request, Merge auf GitHub.
Lokal (Windows/Termux) wie in `CLAUDE.md` → „Git Standard-Workflow“.

## 7. Sichtbarkeit
- Neuer Artikel: kurze Mail an die Kit-Liste, Hinweis im Discord FFM-777.
- Themenvorschläge der Leser kommen per Mail („Themenvorschlag: …“) – im Claude-Projekt
  als Ideen-Notiz festhalten.
- Neue URLs in der Google Search Console einreichen (`docs/SEO-GSC-ROUTINE.md`).
