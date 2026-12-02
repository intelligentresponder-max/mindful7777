---
zweck: Markenrichtlinie mindful7777 — Ton, Sprache, Design, Pflichtbestandteile
agenten: content, visual, coaching
stand: 02.12.2026
verantwortlich: André
quellen: CLAUDE.md, knowledge/disclaimer.md, knowledge/discord-onboarding-ffm777.md
---

# mindful7777 — Markenrichtlinie

**Tagline:** WHY NOT? BE THE CHANGE.
**Zielgruppe:** High-Performer, Biohacker, Selbstoptimierer.
**Rolle der Website (seit 30.11.2026):** Infoseite zum Buch (Amazon), Blog, VIP-Bereich für Leser.

## 1. Ton

- Wissenschaftlich, transparent, funktional. Keine Manipulation.
- Regeln und Strukturen immer über Nutzen und gemeinsames Ziel rahmen, nie als starre Vorgabe fordern.
  - Nicht: „Du musst jeden Abend üben.“
  - Sondern: „Wer abends 7 Minuten übt, verankert den Reset schneller.“
- Zustimmung und Ausstieg sind in jeder Übung ausdrücklich möglich.
- Zahlen nur mit Quelle oder klar als Beispiel/Schätzung gekennzeichnet.

## 2. Wortschatz

Immer bevorzugen: Vagus-Nerv, Klassische Konditionierung (Pavlov), Brainwave-Transition,
Beta / Alpha / Theta, messbar, reproduzierbar, on demand, Protokoll, Reset, Anker,
Kalibrierung, Stack, HRV.

Verbotsliste: `knowledge/verbotene_phrasen.md` (vor jedem Output prüfen).

## 3. Sprachen

- Website: DE und EN, FR und RU in Vorbereitung (RU prüft ein Muttersprachler).
- Regeln für Umschalter, hreflang und Screenreader: `docs/mehrsprachigkeit.md`
  (`assets/lang.js` nicht für neue Seiten – kollidiert mit `.lang` in `assets/style.css`).
- Neue Inhalte zuerst DE, dann EN.

## 4. Design (ACCIO v1)

| Token | Wert | Einsatz |
|---|---|---|
| `--bg` | `#1B2845` | Haupthintergrund (Mitternachtsblau) |
| `--surface` | `#243358` | Karten, Flächen |
| `--gold` | `#D4A574` | Akzent, CTAs |
| `--beige` | `#F7F4EE` | Fließtext, helle Flächen |
| `--muted` | `rgba(247,244,238,0.55)` | Nebentext |

- Schriften: Playfair Display (H1/H2), DM Sans (Text, Buttons), DM Mono (Code, Skripte).
  DM Sans/DM Mono haben kein Kyrillisch: Manrope/JetBrains Mono springen nur dafür ein (`assets/style.css`).
- Gold-Spirale-Wasserzeichen: 38 % Deckkraft, fixed unten rechts, auf allen öffentlichen Seiten.
- VIP-Dokumente: Wasserzeichen „VERTRAULICH“ diagonal, 20 % Grau.
- Bildrahmen: 1px solid `#D4A574` oder auf Beige-Hintergrund.
- Bilder nur lokal gehostet (`assets/images/stock/`, Nachweis in `CREDITS.md`), keine Logos/Marken Dritter;
  Alt-Text beschreibt, was zu sehen ist.
- Klickflächen mindestens 44 × 44 px (Padding, nicht Schriftgröße).

### Icons und Bilder (Dauerregel seit 02.12.2026)

- **Jede Überschrift bekommt mindestens ein Icon, das zeigt, worum es im Abschnitt geht.** Das gilt für das
  Amazon-Buch, die Website, den Blog, PDFs, E-Mails und alle künftigen Texte.
- **Jedes Kapitel und jeder längere Artikel hat Bilder, die den Text unterstützen.** Jedes Bild hat eine feste ID,
  eine geklärte Lizenz und einen Alt-Text, der es blinden Menschen beschreibt.
- Icon-Set: Lucide (ISC), selbst gehostet in `assets/icons/`. Gleiches Thema = immer dasselbe Icon
  (`assets/icons/vokabular.json`). Tabu: `sparkles`, `wand-sparkles`, `gem`, `flame`, `infinity`, `eye`,
  `sun-moon`, `orbit`, `flower` – nichts, was nach Magie, Aura oder Kosmos aussieht.
- Alle Bilder stehen in `assets/bilder.json` (Lizenz, Alt-Text DE/EN). Diagramme als SVG aus Code.
- Details und Werkzeuge: `docs/icons.md`.

## 5. Sub-Brand Ares Transformation

Ares Transformation ist die Sport-Linie von mindful7777 mit eigenem Design (Schwarz/Orange).
Ares-Seiten tragen sichtbar den Hinweis „Eine Linie von mindful7777“ und verlinken zurück auf die Startseite.

## 6. Pflichtbestandteile

- Disclaimer aus `knowledge/disclaimer.md` auf jedem Audio, PDF und jeder Landingpage.
- Footer mit Impressum und Datenschutz auf jeder öffentlichen Seite.
- Keine Preise und keine Zahlungslinks auf den Seiten (Stand 17.11.2026): Bestellung per E-Mail.
- Absolute URLs immer mit `https://intelligentresponder-max.github.io/mindful7777/`.
