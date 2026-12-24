---
name: website-update
description: Ablauf für jede Änderung an der mindful7777-Website auf GitHub Pages – Seite anlegen oder ändern, Bilder von PNG nach WebP wandeln, Alt-Texte, Icons an Überschriften, Meta- und Open-Graph-/X-Tags, sitemap.xml, Prüfskripte, Commit-Konvention und Pull Request. Verwenden bei jeder Website-, Blog-, Bild- oder SEO-Änderung im Repo mindful7777, auch wenn nur „lad das Bild hoch“, „neue Seite“ oder „mach die Seite live“ gesagt wird.
---

# Website-Update (mindful7777, GitHub Pages)

Live: https://intelligentresponder-max.github.io/mindful7777/ · Deploy: `.github/workflows/deploy.yml`
(jeder Merge auf `main` geht automatisch live). Repo ist öffentlich: nie Passwörter, Tokens oder Kundendaten committen.

## Ablauf
1. **Branch, nie direkt auf `main`.** Änderungen als Pull Request (auch geplante/automatische Läufe).
2. **Vor Inhalt lesen:** `knowledge/verbotene_phrasen.md`, `knowledge/markenrichtlinie.md`, `docs/content-workflow.md`,
   bei Sprachen `docs/mehrsprachigkeit.md`. DE und EN auf jeder Seite.
3. **Seite schreiben** nach Vorlage (`docs/content-workflow.md`): `<title>` ≤ 60 Zeichen, `meta description` ≤ 155,
   `canonical`, `og:title`, `og:description`, `og:image` (1200 × 630, vorhandenes Bild aus `assets/images/`).
   Jede öffentliche Seite höchstens 1 Klick vom Buch (`buch.html`). Keine Preise, keine Zahlungslinks (einzige Ausnahme: `sock-anchor-app.html`).
4. **Bilder** (siehe unten), dann die Skripte laufen lassen:
   ```bash
   python3 scripts/icons_einsetzen.py      # Icon an jeder Überschrift
   python3 scripts/social_meta.py          # twitter:card, Titel, Beschreibung, Bild-Alt-Text
   python3 scripts/bild_slots.py           # Bild-Slots, docs/bild-prompts.md, Bilder in sitemap.xml
   ```
5. **sitemap.xml:** neue Seite als `<url>` mit `lastmod` = heute eintragen; Bild-Einträge erzeugt `bild_slots.py`.
6. **Prüfen** (müssen grün sein, laufen auch im PR):
   ```bash
   python3 scripts/medien_check.py
   python3 scripts/icons_einsetzen.py --check
   python3 scripts/social_meta.py --check
   python3 -I -B scripts/link_checker.py   # 0 tote lokale Pfade; reports/ danach zurücksetzen
   ```
   Dazu bei 390 px Breite: kein Querscrollen, keine JS-Fehler, Sprachumschalter funktioniert.
7. **Commit:** `typ: beschreibung` (feat, fix, docs, chore, content), dann Push und Draft-PR.

## Bilder: PNG → WebP
Jedes Bild steht in `assets/bilder.json` (feste ID, Alt DE/EN, Quelle, Lizenz). Eine ID gilt für immer.
Kein Hotlinking: Bilder immer selbst hosten. Konvertieren (1600 px + 800 px für srcset):
```bash
python3 .claude/skills/website-update/scripts/png_zu_webp.py BILD.png ID
```
Das Skript legt `assets/images/ki/ID.webp` und `ID-800.webp` an. Danach:
- in `assets/bilder.json`: `status: fertig`, `quelle`, `lizenz`, `abgerufen_am`
- bei Web-Slots: ID in `assets/bild-slots.js` bei `FERTIG` eintragen (`'ID': 'webp'`)
- `python3 scripts/bild_slots.py` und `python3 scripts/medien_check.py`

## Alt-Texte
Beschreiben, was zu sehen ist und warum es dort steht; ≤ 125 Zeichen; ohne „Bild von“; kein Keyword-Stapeln.
Diagramme: kurzer Alt-Text + Kernaussage als Bildunterschrift. Dekorativ: `alt=""` + `aria-hidden="true"`.
`<img>` immer mit `width`, `height`, `decoding="async"`, `loading="lazy"` (außer erstes Bild).

## Icons
Lucide, selbst gehostet in `assets/icons/`, Vokabular `assets/icons/vokabular.json`. Neues Thema → Stichwort dort ergänzen,
nicht das SVG von Hand ändern. Tabu: Esoterik-Motive (Liste in `docs/icons.md`).
