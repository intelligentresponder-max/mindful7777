<!-- Marketing mindful7777 · KI-Entwurf (Claude, 06.12.2026) · André prüft und ergänzt -->

# Marketing mindful7777

Hier liegt alles, was wir bewerben. Ein Ort. Eine Marke. Kurze Sätze.

## Was wir bewerben

| Angebot | Ziel | Kurzlink | QR |
|---|---|---|---|
| Buch „Reset on Demand“ | Verkauf auf Amazon | `buch.html` | später `buch/` |
| Leser-Bonus | E-Mail-Liste (Kit) | `bonus/` | `qr-leserbonus-de` |
| Fernsitzung | Buchung über Cal.com | `termin/` | `qr-termin-de` / `-en` |
| Website | Erster Kontakt | `start/` | `qr-start` |
| Logbuch zum Mitmachen | Leser binden | `mitmachen.html` | – |

Alle Kurzlinks und QR-Codes stehen in `qr-register.json`.

## Die Ordner

| Datei | Inhalt |
|---|---|
| `kernbotschaften.md` | Tagline, Claims, Kurztexte, Autorentext (DE/EN) |
| `kanaele.md` | Jeder Kanal mit Ziel, Ton und Link |
| `flyer-und-karten.md` | Texte für Flyer A6, Poster A3, Visitenkarte |
| `social-posts.md` | 12 Posts zum Buch und zu den Fernsitzungen |
| `launch-plan.md` | Wochenplan bis zum Amazon-Start |
| `email-vorlagen.md` | Begrüßung Leser-Bonus, Termin-Nachfassen |
| `qr/fremd/` | QR-Codes von anderen Anbietern (nur digital nutzen) |

## Neuer Link, neuer QR-Code

1. Kurzlink-Seite anlegen (Vorlage: `termin/index.html`). Nur das Ziel darin ist änderbar.
2. Eintrag in `qr-register.json` mit `"erzeugen": true`.
3. `python3 scripts/qr_codes.py` laufen lassen. Fertig sind SVG, PNG und Druckkarte in `assets/images/qr/`.
4. Gedruckte Adressen nie löschen oder umbenennen.

Warum eigene Kurzlinks? Ein gedruckter Code lässt sich nicht ändern. Zeigt er auf unsere Seite, ändern wir nur das Ziel. Zeigt er auf Cal.com, sind wir von Cal.com abhängig.

## Regeln für jeden Text

- **Kurze Sätze.** Höchstens 15 Wörter. Ein Gedanke pro Satz.
- Marke prüfen: `knowledge/verbotene_phrasen.md`, `knowledge/markenrichtlinie.md`.
- Keine Preise auf der Website. Preise stehen nur auf der Cal.com-Buchungsseite.
- Keine erfundenen Bewertungen, Zahlen oder „Bestseller“.
- Kein Heilversprechen. Hypnose ersetzt keine Therapie.
- Jeder Post, jeder Flyer: ein Ziel, ein Link.
- Design: Mitternachtsblau `#1B2845`, Gold `#D4A574`, Beige `#F7F4EE`. Playfair Display + DM Sans.
- QR immer mit Kurzlink als Text darunter. Mindestens 2,5 × 2,5 cm.
