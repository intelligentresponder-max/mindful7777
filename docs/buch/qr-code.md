# QR-Code Leser-Bonus – fürs Buch

**Ziel:** Leserinnen und Leser kommen aus dem gedruckten Buch direkt zur Anmeldung für den kostenlosen VIP-Bereich.

| Ausgabe | QR-Ziel (fester Kurzlink) | leitet weiter auf |
|---|---|---|
| Deutsch | `https://intelligentresponder-max.github.io/mindful7777/bonus/` | `buch.html#bonus` |
| Englisch | `https://intelligentresponder-max.github.io/mindful7777/bonus/en/` | `buch.html?lang=en#bonus` |

**Warum ein Kurzlink?** Gedruckte QR-Codes lassen sich nicht mehr ändern. Das Ziel steht in `bonus/index.html` bzw. `bonus/en/index.html` und kann jederzeit angepasst werden – **die Adresse `/bonus/` darf nie gelöscht oder umbenannt werden.** Wird später eine eigene Domain (z. B. mindful7777.de) mit GitHub Pages verbunden, leitet GitHub die alte Adresse automatisch weiter; der gedruckte Code funktioniert weiter.

## Dateien (`assets/images/qr/`)
| Datei | Einsatz |
|---|---|
| `qr-leserbonus-de.svg` / `-en.svg` | **Druck** (Vektor, beliebig skalierbar) – bevorzugt |
| `qr-leserbonus-de.png` / `-en.png` | 1200 × 1200 px, reicht bei 300 dpi bis ca. 10 cm |
| `qr-leserbonus-de-druck.png` / `-en-druck.png` | Fertige Karte mit Beschriftung und Kurzlink |

Farbe: Mitternachtsblau #1B2845 auf Weiß (gute Scanbarkeit). Fehlerkorrektur Q (25 %). Geprüft: maschinell lesbar, auch verkleinert auf 2,5 cm bei 300 dpi.

## Platzierung im Buch (Vorschlag)
- Ende von Teil I (nach dem 60-Sekunden-Test) – „Dein Messblatt und der Atem-Timer warten im Leser-Bonus“
- Ende von Teil II, III und IV jeweils kurz
- Impressum-Seite und Rückumschlag

## Druckregeln
- **Mindestgröße 2,5 × 2,5 cm**, empfohlen 3 × 3 cm.
- Weißen Rand rund um den Code frei lassen (in den Dateien enthalten – nicht wegschneiden).
- Nicht farbig hinterlegen, nicht über Fotos legen.
- **Kurzlink immer als Text darunter drucken** – für alle, die nicht scannen können oder wollen.
