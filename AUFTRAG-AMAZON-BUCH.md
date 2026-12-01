# Auftrag für Claude Code — mindful7777: Website auf Amazon-Buchverkauf ausrichten

Stand: 01.12.2026 · Repo `intelligentresponder-max/mindful7777` · Live: https://intelligentresponder-max.github.io/mindful7777/
Kontext lesen: `CLAUDE.md`, `knowledge/verbotene_phrasen.md`, `knowledge/markenrichtlinie.md`, `docs/ux-review-2026-12.md`.

## Freigabe durch André (gilt ab sofort)

- Du darfst PRs **selbst mergen**, sobald André einen Befehl gibt (z. B. „mach weiter“, „los“, „7*7“). Eine extra Freigabe für jeden einzelnen Merge braucht es nicht.
- Bei Wahlmöglichkeiten entscheidest du **proaktiv für die Lösung, die am meisten Buchverkäufe auf Amazon bringt**. Begründe kurz im PR-Text.
- André ist nicht bei GitHub angemeldet: Alles läuft über dich (Branch → PR → Merge → Live-Prüfung).
- Ohne Freigabe bleiben verboten: erfundene Rezensionen, Testimonials, Verkaufszahlen oder „Bestseller“-Angaben (Amazon-Richtlinien, UWG); Preise oder Zahlungslinks auf den Seiten (Entscheidung 17.11.2026); Passwörter oder Secrets im Repo; Löschen von Dateien (stattdessen nach `archiv/`).

## Arbeitsweise

- Ein Branch je Schritt, ein Commit je Schritt, PR öffnen, mergen, danach live prüfen (GitHub-Pages-Deploy abwarten).
- Vor jedem Merge: `python3 scripts/link_checker.py` (keine neuen toten lokalen Links), Handy-Breite 390 px ohne seitlichen Überlauf, keine JS-Fehler, Verbotswort-Grep aus `knowledge/verbotene_phrasen.md`.
- Jeder neue Text DE und EN.
- Am Ende eine kurze Zusammenfassung für André: maximal 5 Zeilen, ohne Fachbegriffe.

---

## Schritt 1 — PR #13 mergen

PR #13 („UX-Review: restliche Punkte 2–7 umgesetzt“), Branch `claude/ux-review-rest`. Er ist konfliktfrei. Mergen, danach live prüfen: `sock-anchor-ebook.html` zeigt „Wie du in Hypnose gehst“, und `blog/index.html` zeigt „eine Linie von mindful7777“.

## Schritt 2 — Buch-Box in alle Blogartikel (größter Hebel)

Befund: **0 von 36 Blogartikeln verlinken auf `buch.html`**. Der Blog ist die Hauptquelle für Besucher von Google.

- Neue Datei `assets/buch-cta.js`. Sie liest `window.MINDFUL_BUCH` (aus `assets/buch-config.js`) und hängt am Ende von `<article>` (sonst vor `<footer>`) eine Box an: Buchtitel, ein Satz Nutzen passend zum Artikelthema, Button.
  - Amazon-Link leer: „Erscheint bald – vormerken + VIP-Bonus“ → `buch.html#bonus`.
  - Amazon-Link gesetzt: „Bei Amazon ansehen“ → Amazon (DE-Seiten → amazonDe, EN-Seiten → amazonCom, Fallback gegenseitig), darunter ein Zweitlink „VIP-Bonus für Leser“ → `buch.html#bonus`.
- Zusätzlich eine kurze Inline-Zeile nach dem ersten Drittel des Artikels („Das komplette Protokoll steht im Buch → …“).
- Beide Scripts (`buch-config.js` + `buch-cta.js`) in alle Dateien `blog/*.html` und `funnel/blog*.html` einbinden. Ausnahmen: `blog/10-wenn-es-lange-schwer-ist.html` und `blog/11-emotionale-flashbacks.html` bekommen nur eine zurückhaltende Box ohne Verkaufston (Krisenthemen).
- Design: ACCIO (Navy/Gold). Auf Ares-Seiten Orange-Variante per Klasse.
- **Fertig, wenn:** jede Blogseite genau eine Box hat und der Link je nach Konfig korrekt wechselt (beide Zustände testen).

## Schritt 3 — Buch als Haupt-CTA überall

- `index.html`: Der hervorgehobene Haupt-Button (`btn-magic`) führt aufs Buch, der Quiz-Button wird zweitrangig.
- Einen Buch-Link in die Nav (falls fehlt) und den Footer aller öffentlichen Seiten, mit Vorrang für `vip.html`, `sock-anchor-protocol.html`, `lead-magnet.html`, `ares-transformation(-en).html`, `fernsitzungen.html`, `glossar.html`.
- `sock-anchor-ebook.html` und `lead-magnet.html` als **Leseprobe zum Buch** rahmen: Hinweis oben und Box am Ende („Weiter im Buch“). Kein Inhalt löschen.
- `onboarding/index.html` und `funnel/onboarding.html`: Auf der Ergebnisseite steht das Buch als nächster Schritt.
- **Fertig, wenn:** jede öffentliche Seite höchstens 1 Klick vom Buch entfernt ist (Link-Graph prüfen, Zahl im PR nennen).

## Schritt 4 — `buch.html` verkaufsstark und SEO-fest

- JSON-LD `Book` (name, author André Schwarz, inLanguage, description, image, url; `isbn`/`offers` nur, wenn in `buch-config.js` gefüllt → Felder `isbn`, `asin` dort ergänzen, leer lassen).
- Abschnitt „Was du nach dem Lesen kannst“: 3–5 konkrete, messbare Ergebnisse (ohne Heilsversprechen, mit Disclaimer aus `knowledge/disclaimer.md`).
- Abschnitt „Blick ins Buch“: Inhaltsverzeichnis als Platzhalter-Liste aus `buch-config.js` (Feld `kapitel: []`). Leer = Abschnitt ausgeblendet.
- Abschnitt „Über den Autor“: nur Fakten, die André bestätigt hat (Platzhalter mit `<!-- TODO André -->`, ausgeblendet solange leer).
- Platz für Rezensionen: nur echte Amazon-Zitate mit Quelle, Feld `rezensionen: []` in der Konfig. Leer = unsichtbar.
- Klebender Kauf-Button unten auf dem Handy (erscheint nach dem Hero).
- og:image eigenes Buch-Motiv (`assets/images/og-buch.jpg`, ACCIO-Karte mit Titel, 1200×630).
- **Fertig, wenn:** Rich-Results-taugliches JSON-LD (Syntax prüfen) und alle leeren Felder sauber ausgeblendet sind.

## Schritt 5 — Launch-Schalter testen

Simuliere den Erscheinungstag: `amazonDe`/`amazonCom` testweise mit `https://www.amazon.de/dp/TEST000000` füllen und prüfen, ob alle Buttons auf allen Seiten umschalten (`buch.html`, Buch-Boxen, `vip/index.html`, Startseite). Danach auf leer zurücksetzen und **nicht** committen. Im PR dokumentieren: „Am Erscheinungstag nur `assets/buch-config.js` ändern“.

## Schritt 6 — Aufräumen, das Vertrauen kostet

- Seiten mit Preisresten oder „77,77 €“ suchen und neutralisieren (Entscheidung 17.11.2026).
- `CLAUDE.md` aktualisieren: veraltete Zeilen zu Ko-fi/Gumroad/VIP 77,77 €/Mo korrigieren, neuer Abschnitt „Buch-CTA-System“ (`buch-cta.js`, Launch-Schalter).
- `sitemap.xml`: `buch.html` mit Priorität 1.0 und aktuellem `lastmod`.
- **Fertig, wenn:** `grep -rn "77,77\|€/Mo" --include=*.html . | grep -v archiv/ | grep -v intern/` leer ist.

## Schritt 7 — Bericht an André

5 Zeilen: was live ist, die Zahl der Seiten mit Buch-Link vorher und nachher, und was André selbst tun muss (siehe unten).

---

## Nur André kann (außerhalb des Repos) — in den Bericht übernehmen

1. Buch bei Amazon KDP veröffentlichen. Danach ASIN/Links in `assets/buch-config.js` eintragen lassen („Buch ist live: <Link>“).
2. Amazon Author Central: Autorenprofil mit Website-Link anlegen.
3. Optional: Amazon Attribution (über Amazon Ads, für KDP-Autoren), um zu messen, welche Seite Verkäufe bringt.
4. Kit: Formular 9493952 heißt noch „Get my free book now“ → in Kit auf „Leser-Bonus mindful7777“ umbenennen.
