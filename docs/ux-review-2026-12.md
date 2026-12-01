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

1. ~~**„432 Hz“ widerspricht dem Markenversprechen.**~~ **Erledigt (01.12.2026):** auf `ares-transformation(-en).html` und `blog/index.html` durch „4–8 Hz“ ersetzt (Theta-Band).
2. ~~**Markenregeln liegen nicht im Repo.**~~ **Erledigt (01.12.2026):** `knowledge/verbotene_phrasen.md` und `knowledge/markenrichtlinie.md` aus CLAUDE.md, Disclaimer und Discord-Anti-Pattern gefüllt. `knowledge/verbotene_phrasen.md` und `knowledge/markenrichtlinie.md` sind leere Dateien, obwohl `CLAUDE.md` sie als Pflichtlektüre nennt. Damit kann niemand (Mensch oder Agent) gegen die vollständige Liste prüfen. Inhalt nachtragen.
3. ~~**Funnel-Seiten ohne Meta-Description**~~ **Erledigt (01.12.2026):** alle genannten Seiten haben eine Description; private Seiten und die leeren `result-*.html`-Vorlagen zusätzlich `noindex`. Neu gefunden: `funnel/onboarding.html` leitete auf diese leeren Vorlagen (BACKFALL7777-Platzhalter) – leitet jetzt auf `buch.html`. (Google zeigt dann zufällige Textschnipsel): `funnel/quiz.html`, `apply.html`, `onboarding.html`, `private*.html`, `result-*.html`, `model-form(-en).html`, `vip/index.html`. Je ein Satz mit Nutzen + Keyword reicht.
4. ~~**Zu kleine Tap-Ziele (< 24 px hoch)**~~ **Erledigt (01.12.2026):** Nav-/Footer-Links per `<style id="m7-tap">` auf 44 px Klickhöhe ohne Layoutverschiebung; übrig sind nur Links im Fließtext. – v. a. Sprachumschalter und Footer-Links: `fernsitzungen.html` (11), `index.html` (9), `blog/fernsitzungen.html` (7), `funnel/blog(-en).html`, `onboarding-fragebogen.html`, `verkaufsgespraech-als-copy.html` (je 6). Empfehlung: min. 44 × 44 px Klickfläche (Padding, nicht Schriftgröße).
5. ~~**eBook-Titel auf Englisch auf der deutschen Ansicht**~~ **Erledigt (01.12.2026):** DE-Titel „Wie du in Hypnose gehst“. (`sock-anchor-ebook.html`: „How to Go Into Hypnosis“). Für DE-Leser einen deutschen Titel setzen, z. B. „Hypnose in 20 Minuten verstehen und anwenden“.
6. ~~**Doppelte H1**~~ **Geprüft (01.12.2026), kein Handlungsbedarf:** die jeweils andere Sprache ist `display:none` und damit für Screenreader unsichtbar; mehrere H1 sind für Google laut eigener Aussage kein Problem. auf `fernsitzungen.html`, `blog/fernsitzungen.html`, `lead-magnet.html` (DE+EN-Block in einer Datei), `verkaufsgespraech-als-copy.html`, `funnel/private.html`, `mindful7777-pdf-maker.html`. Für SEO/Screenreader je Sprache nur eine H1 im DOM bzw. die ausgeblendete Sprache mit `hidden` statt nur per CSS.
7. ~~**Zwei Design-Welten:**~~ **Erledigt (01.12.2026):** Ares bleibt Sub-Brand; Logo auf `blog/index.html` und `ares-transformation(-en).html` trägt „eine Linie von mindful7777“ und verlinkt zur Startseite. `blog/index.html` ist im Ares-Design (Schwarz/Orange), der Blog-Hub auf der Startseite im mindful7777-Design (Mitternachtsblau/Gold). Für Leser wirkt das wie zwei Marken. Entscheiden, ob Ares eine eigene Sub-Brand bleibt – dann klar so kennzeichnen.

## Hinweise zur Prüfung

- `vip/gluecksrad.html` und `00-blog-index.html` erscheinen im Audit mit Fehlern, sind aber Weiterleitungen (VIP-Guard bzw. Redirect auf `index.html#blog`) – kein Handlungsbedarf.
- Das Gold-Spiral-Wasserzeichen (fixed, unten rechts, 38 %) liegt auf dem Handy teilweise über Fließtext. Laut Designsystem gewollt; bei Beschwerden auf 24 px verkleinern.
