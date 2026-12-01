# UX-Review mindful7777 · Dezember 2026

Geprüft wurden alle 88 öffentlichen HTML-Seiten (ohne `archiv/`, `intern/`, `sessions/`, `tools/`), automatisiert per Playwright bei 390 px (Handy) und 1280 px (Desktop) mit geladenen Webfonts, dazu Sichtprüfung der Kernseiten (Startseite, Buch, VIP, eBook, Blog, Sock-Anchor).

## Behoben in diesem Durchgang

| Problem | Seite(n) | Wirkung für Nutzer | Fix |
|---|---|---|---|
| Einleitungsabsatz doppelt (verwaister Textknoten unter dem Lead) | `blog/02`, `03`, `04`, `05`, `06` | Leser sehen den ersten Absatz zweimal – wirkt fehlerhaft, direkt im Einstieg | Doppelte Zeile entfernt |
| `title`-Tooltip bricht ab, weil ein gerades `"` im Begriff („Ruhe-Nerv") das Attribut schließt | `blog/03`, `blog/06` | Glossar-Tooltip zeigt nur ein Fragment, Rest des Attributs wird ungültiges HTML | `"` → `“` |
| Seitlicher Überlauf auf dem Handy (558 px bei 390 px Breite) | `mindful7777-pdf-maker.html` | Formular rutscht aus dem Bildschirm, seitliches Wischen | Grid-Spalte `minmax(0,1fr)` |
| Kaum Bilder in langen Artikeln, 0 im eBook und auf der Buchseite | 44 Seiten | Textwüsten, schwache Scanbarkeit, wenig Vertrauen in Produkt/Methode | 94 Bild-Slots mit Prompts, siehe `docs/bild-prompts.md` |

Ergebnis danach: alle 88 Seiten bei 390 px ohne seitlichen Überlauf, keine JS-Fehler (außer zwei bekannten Weiterleitungsseiten, s. u.), 0 tote lokale Links.

## Empfehlungen (nicht umgesetzt – brauchen eine inhaltliche Entscheidung)

Sortiert nach Wirkung.

1. **„432 Hz“ widerspricht dem Markenversprechen „messbar, science-based“.**
   `ares-transformation(-en).html` (Tabelle „Theta (432 Hz)“, Ticker „432 HZ RESET“) und `blog/index.html` („4–8 Hz · 432 Hz Reset“). Theta liegt bei 4–8 Hz; 432 Hz ist ein Esoterik-Topos und für die Zielgruppe (Biohacker, High-Performer) ein Glaubwürdigkeitskiller. Vorschlag: „Theta (4–8 Hz)“ bzw. Ticker „THETA RESET“.
2. **Markenregeln liegen nicht im Repo.** `knowledge/verbotene_phrasen.md` und `knowledge/markenrichtlinie.md` sind leere Dateien, obwohl `CLAUDE.md` sie als Pflichtlektüre nennt. Damit kann niemand (Mensch oder Agent) gegen die vollständige Liste prüfen. Inhalt nachtragen.
3. **Funnel-Seiten ohne Meta-Description** (Google zeigt dann zufällige Textschnipsel): `funnel/quiz.html`, `apply.html`, `onboarding.html`, `private*.html`, `result-*.html`, `model-form(-en).html`, `vip/index.html`. Je ein Satz mit Nutzen + Keyword reicht.
4. **Zu kleine Tap-Ziele (< 24 px hoch)** – v. a. Sprachumschalter und Footer-Links: `fernsitzungen.html` (11), `index.html` (9), `blog/fernsitzungen.html` (7), `funnel/blog(-en).html`, `onboarding-fragebogen.html`, `verkaufsgespraech-als-copy.html` (je 6). Empfehlung: min. 44 × 44 px Klickfläche (Padding, nicht Schriftgröße).
5. **eBook-Titel auf Englisch auf der deutschen Ansicht** (`sock-anchor-ebook.html`: „How to Go Into Hypnosis“). Für DE-Leser einen deutschen Titel setzen, z. B. „Hypnose in 20 Minuten verstehen und anwenden“.
6. **Doppelte H1** auf `fernsitzungen.html`, `blog/fernsitzungen.html`, `lead-magnet.html` (DE+EN-Block in einer Datei), `verkaufsgespraech-als-copy.html`, `funnel/private.html`, `mindful7777-pdf-maker.html`. Für SEO/Screenreader je Sprache nur eine H1 im DOM bzw. die ausgeblendete Sprache mit `hidden` statt nur per CSS.
7. **Zwei Design-Welten:** `blog/index.html` ist im Ares-Design (Schwarz/Orange), der Blog-Hub auf der Startseite im mindful7777-Design (Mitternachtsblau/Gold). Für Leser wirkt das wie zwei Marken. Entscheiden, ob Ares eine eigene Sub-Brand bleibt – dann klar so kennzeichnen.

## Hinweise zur Prüfung

- `vip/gluecksrad.html` und `00-blog-index.html` erscheinen im Audit mit Fehlern, sind aber Weiterleitungen (VIP-Guard bzw. Redirect auf `index.html#blog`) – kein Handlungsbedarf.
- Das Gold-Spiral-Wasserzeichen (fixed, unten rechts, 38 %) liegt auf dem Handy teilweise über Fließtext. Laut Designsystem gewollt; bei Beschwerden auf 24 px verkleinern.
