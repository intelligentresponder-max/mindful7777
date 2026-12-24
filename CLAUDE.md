# mindful7777 — Claude Code Kontext v2

## Brand-Regeln (KRITISCH — bei jedem Output prüfen)

### ❌ Niemals verwenden
Chakren, Energie, Heilung, Schwingung, Frequenz, Universum, Manifestation,
Gesetz der Anziehung, Seele, spirituell, göttlich, Licht und Liebe,
"öffne dein Herz", "lass los", "fühle die Energie"

### ✅ Immer verwenden
Vagus-Nerv, Klassische Konditionierung (Pavlov), Brainwave-Transition,
Beta / Theta / Alpha, messbar, reproduzierbar, on demand,
Protokoll, Reset, Anker, Kalibrierung, Stack, HRV

Tagline: WHY NOT? BE THE CHANGE.
Zielgruppe: High-Performer, Biohacker, Selbstoptimierer
Verbotsliste vollständig: knowledge/verbotene_phrasen.md
Markenrichtlinie: knowledge/markenrichtlinie.md

## ACCIO Design-System (v1)

```
Primärfarben:
--bg:          #1B2845  (Mitternachtsblau — Haupthintergrund)
--surface:     #243358  (Oberflächen, Karten)
--gold:        #D4A574  (Akzent, CTAs, Überschriften-Akzent)
--beige:       #F7F4EE  (Fließtext, helle Flächen)
--muted:       rgba(247,244,238,0.55)

Typografie:
--font-serif:  "Playfair Display" (H1/H2 Überschriften)
--font-sans:   "DM Sans" (Body, Buttons, Labels)
--font-mono:   "DM Mono" (Code, Skript-Blöcke)

Sonderregeln:
- Gold-Spirale Watermark: 38% Opacity, fixed bottom-right
- VIP-Dokumente: "VERTRAULICH" Wasserzeichen diagonal, 20% Grau
- Alle öffentlichen Assets: QR-Code zu mindful7777.de/start
- Bild-Rahmen: 1px solid #D4A574 ODER auf Beige-Hintergrund
```

Globales CSS: assets/style.css
Sprachen: DE/EN auf allen Seiten, FR + RU in Vorbereitung (RU prüft ein Muttersprachler:
docs/uebersetzung-pruefliste.md) — Regeln: docs/mehrsprachigkeit.md
(assets/lang.js nicht für neue Seiten: kollidiert mit .lang in style.css)

## Plattformen & Payment-Links

| Plattform | URL | Zweck |
|-----------|-----|-------|
| GitHub Pages | intelligentresponder-max.github.io/mindful7777 | Hosting |
| Amazon (KDP) | Buch-Links in assets/buch-config.js | Verkauf des Buchs – einziger Kaufweg |
| Kit | Formular-ID in assets/buch-config.js | Leser-Bonus: Double-Opt-in → Mail mit VIP-Passwort |
| Throne | throne.com/mindful7777 | Wishlist / Support |
| Discord | FFM-777 Server | Community |
| Stripe + Cal.com | Konto „mindful7777“ (Stripe); Buchungslink in `assets/buch-config.js` → `buchung.fernsitzung` | Fernsitzungen online buchen und bezahlen (06.12.2026). Knopf „Fernsitzung buchen“ (`assets/termin-link.js`, `data-termin`) bleibt unsichtbar, bis der Link gesetzt ist. Preise nur auf der Buchungsseite, nicht auf mindful7777. Vor dem Freischalten: Datenschutz um Stripe/Cal.com ergänzen, Widerrufsbelehrung + Storno-Regel auf der Buchungsseite. Studio-Termine laufen über die Studio-Website. |
| Telegram | Bot (Cloudflare Worker), Code: tools/telegram-bot/ | /start-Menü mit Links, DE/EN/FR/RU, speichert nichts |
| Studio Stillpunkt | eigene Website (Repo `studio-stillpunkt`, privat, Adresse folgt) | Massage + Hypnose vor Ort in Frankfurt. Querverlinkung erwünscht (05.12.2026): Studio verlinkt Buch/Blog/Fernsitzungen; mindful7777 zeigt „Lieber vor Ort in Frankfurt?“ auf den Fernsitzungs-Seiten, sobald `studio.url` in `assets/buch-config.js` gesetzt ist (`assets/studio-link.js`). Keine Studio-Preise auf mindful7777. |

Gumroad und Ko-fi sind abgelöst und werden nicht mehr verlinkt (Ko-fi entfernt
17.11.2026). Ausnahme: `intern/links_0.html` und `intern/links_2.html` verlinken
bewusst noch auf das Gumroad-Verkäufer-Dashboard für Andrés eigene
Verwaltung/Historie, nicht für Kunden. Keine Preise und keine Zahlungslinks auf
den Seiten (Entscheidung 17.11.2026). **Einzige Ausnahme** (André, 24.12.2026):
`sock-anchor-app.html` behält den Stripe-Knopf „Ab 5 € unterstützen“ (freiwillige Unterstützung).

### Buch (Amazon) + VIP für Leser — Stand 01.12.2026
- **Titel seit 05.12.2026: „Reset on Demand“** – Das Hypnose-Protokoll für High-Performer (vorher Arbeitstitel
  „Das mindful7777-Protokoll“). Manuskript: `docs/buch/manuskript/` (Vorwort, Prolog, Kapitel 1–18, Anhang),
  Teil V = Andrés Skripte; EN-Fassung entsteht in `docs/buch/en/`. Bauen/prüfen: `python3 scripts/buch_zusammenbauen.py`
- Rolle der Website: Infoseite zum Buch (Amazon), Blog, VIP-Bereich für Leser
- buch.html: Buchseite, Amazon-Button + Kit-Anmeldung (Leser-Bonus)
- assets/buch-config.js: EINZIGE Stelle für Titel, Amazon-Links (noch leer), ISBN/ASIN,
  Kapitel, echte Rezensionen, Autor-Bio, Kit-Formular-ID (leere Felder = Abschnitt unsichtbar)
- VIP-Bereich ist KOSTENLOS für Leser (keine Mitgliedschaft, kein Preis)
- vip/index.html: Passwortabfrage; Inhalt nur verschlüsselt in vip/inhalt.enc.json
- Pflege/Passwortwechsel: node scripts/vip-tresor.mjs (Anleitung docs/kit-vip-einrichtung.md)
- vip/_quelle/ = Klartext, gitignored — Passwort NIE ins Repo (Repo ist öffentlich)
- Passwort-Mail verschickt Kit automatisch nach Double-Opt-in

### Buch-CTA-System (seit 01.12.2026)
- Ziel der Website: Buchverkäufe auf Amazon. Jede öffentliche Seite ist höchstens
  1 Klick vom Buch entfernt (Footer-Link überall, Nav auf den wichtigsten Seiten).
- assets/buch-cta.js (nach buch-config.js einbinden):
  - Blogartikel: Buch-Box am Ende + Zwischenzeile nach dem ersten Drittel,
    Nutzen-Satz je Artikel (Liste NUTZEN im Skript); Blog 10/11 ruhige Variante
  - data-box="off": nur Launch-Schalter (index.html, onboarding/, vip/index.html)
  - data-variante="leseprobe": Hinweis oben + „Weiter im Buch“ (eBook, Lead Magnet)
  - Links mit data-buch-cta springen am Erscheinungstag automatisch auf Amazon
- LAUNCH-SCHALTER: Am Erscheinungstag NUR assets/buch-config.js ändern
  (amazonDe, amazonCom, asin, isbn). Alles andere schaltet automatisch um.
- Leseproben: sock-anchor-ebook.html, lead-magnet.html (self-hosted)
- Verboten ohne Freigabe: erfundene Rezensionen/Testimonials/Verkaufszahlen,
  „Bestseller“, Preise oder Zahlungslinks (Ausnahme: `sock-anchor-app.html`, siehe oben), Secrets im Repo, Löschen (→ archiv/)

### Plattform-Regeln
- Gumroad/Ko-fi werden nicht mehr verlinkt; der einzige Kaufweg ist das Buch auf Amazon
- Throne für Wishlist-Items und Community-Support
- Alle Download-Produkte: ZIP mit PDF + MP3 + README.txt

## Technisches Setup

### Geräte & Pfade
- Git Bash (Windows): ~/Projects/mindful7777/
  → Username hat Leerzeichen: "/c/Users/Holy New/..."
- Termux (Android): ~/mindful7777/ | Downloads: ~/storage/shared/Download/

### Git Standard-Workflow
```bash
git add .
git commit -m "typ: beschreibung"
git pull origin main --rebase
git push origin main
```
Remote-ahead Fix: git pull origin main --rebase && git push origin main

### Tools
```bash
pip install reportlab pillow matplotlib numpy --break-system-packages
pkg install ffmpeg nodejs
npm install -g @anthropic-ai/claude-code
```

## Vollständige Repo-Struktur

```
mindful7777/
├── CLAUDE.md                        ← dieser Kontext
├── index.html                       ← Haupt-Landing Page
├── sock-anchor-protocol.html        ← Teaser + Blur-Gate
├── sock-anchor-ebook.html           ← Interaktives eBook
├── buch.html / vip.html             ← Buchseite + VIP-Bereich für Leser
├── upsell.html / lead-magnet.html / teaser-sock-anker.html
│
├── .github/workflows/               ← GitHub Actions (CNAME deploy)
│
├── agents/                          ← 4-Agenten-System
│   ├── coaching/                    ← Agent 04 (Cryptomator)
│   ├── content/                     ← Agent 02
│   ├── intelligence/                ← Agent 01
│   └── visual/                      ← Agent 03
│
├── assets/
│   ├── audio/                       ← MP3-Sessions
│   │   ├── sock-anchor-de.mp3       ← [TODO: produzieren]
│   │   └── sock-anchor-en.mp3       ← [TODO: produzieren]
│   ├── images/
│   ├── lang.js                      ← DE/EN Switcher
│   └── style.css                    ← Globales CSS
│
├── blog/                            ← 7 Blog-Artikel
├── content/audio/ coaching/ pdf/ video/
│
├── docs/
│   ├── mindful7777_briefing_v2.md
│   ├── mindful7777_publisher_handbuch.docx
│   └── setup_software_hardware.md
│
├── funnel/                          ← Quiz → Result-Seiten → VIP
│   ├── quiz.html
│   ├── result-skeptic/seeker/open/experienced.html
│   ├── private.html / private-vip.html
│   └── onboarding.html / apply.html
│
├── intern/                          ← Dashboard (auth.js geschützt)
│   ├── login.html / dashboard.html / auth.js
│   └── audio_0-3 / doc_0-3 / links_0-2 / notizen.html
│
├── knowledge/                       ← Brand-Wissensbasis
│   ├── verbotene_phrasen.md         ← IMMER prüfen vor Output
│   ├── markenrichtlinie.md
│   ├── glossar.md / discord-onboarding-ffm777.md
│   └── haeufige_suggestionen.md / klient_faq.md
│
├── outreach/email_templates/ social_media/
│
├── pages/                           ← Statische Seiten
│   └── about / blog / contact / discord / glossar / membership / newsletter / sessions
│
│
└── vip/                             ← VIP-Bereich
    ├── ares-transformation.html / -en.html
    └── [7777-1 bis 7777-7 — schrittweise aufbauen]
```

## eBook + Audio Bundle System

### Datei-Struktur Bundle
```
sock-anchor-bundle/
├── sock-anchor-ebook.pdf            ← reportlab aus ebook HTML
├── induktions-skript-de.pdf         ← Skript-only PDF
├── induktions-skript-en.pdf
├── sock-anchor-session-de.mp3       ← Theta Binaural + Voice DE
├── sock-anchor-session-en.mp3       ← Theta Binaural + Voice EN
└── README.txt                       ← mindful7777 WHY NOT? BE THE CHANGE.
```

### Audio-Produktion (Termux)
```bash
# Theta Base (10 Min)
ffmpeg -f lavfi -i "sine=frequency=200:duration=600" \
       -f lavfi -i "sine=frequency=206:duration=600" \
       -filter_complex "[0:a][1:a]amerge=inputs=2,pan=stereo|c0<c0|c1<c1" \
       -b:a 192k assets/audio/theta_base.mp3

# Voice + Binaural mischen
ffmpeg -i voice_raw.mp3 -i theta_base.mp3 \
       -filter_complex "[0:a]volume=1.0[v];[1:a]volume=0.3[b];[v][b]amix=inputs=2" \
       -af loudnorm -b:a 128k assets/audio/sock-anchor-de.mp3
```

## VIP-Passwort-System

vip/index.html entschlüsselt vip/inhalt.enc.json (PBKDF2-SHA256 310k → AES-GCM)
und legt den abgeleiteten Schlüssel als sessionStorage 'vip-access' ab.
Weitere vip/-Seiten nutzen den Guard nur als Komfort (kein Schutz):
```javascript
if (!sessionStorage.getItem('vip-access')) {
  window.location.href = '/mindful7777/vip/';
}
```

## Icons und Bilder (Dauerregel seit 02.12.2026)
- **Jede Überschrift bekommt mindestens ein Icon, das zeigt, worum es im Abschnitt geht** – Buch, Website,
  Blog, PDFs, E-Mails, alle künftigen Texte.
- **Jedes Kapitel und jeder längere Artikel hat Bilder, die den Text unterstützen.** Jedes Bild hat eine feste
  ID, eine geklärte Lizenz und einen Alt-Text, der es blinden Menschen beschreibt.
- Icons: Lucide (ISC), `assets/icons/`, Vokabular `assets/icons/vokabular.json`, einsetzen/prüfen mit
  `python3 scripts/icons_einsetzen.py [--check]`. Tabu-Icons (Esoterik) siehe `docs/icons.md`.
- Bilder: Manifest `assets/bilder.json` (einzige Quelle für ID, Lizenz, Alt DE/EN, Bildunterschrift).
  Eine ID gilt für immer. Kein Hotlinking.
- Prüfung: `python3 scripts/medien_check.py` (auch als GitHub Action bei jedem PR).

## Bild-Slots (seit 12/2026)
- Geplante Bilder stehen als unsichtbare `<figure class="m7-bild" data-bild="ID">` in den Seiten.
- Platzierung: `scripts/bild_slots.py` (PLATZ); Angaben je Bild: `assets/bilder.json`. Das Script schreibt
  `docs/bild-prompts.md` und die Bild-Einträge in `sitemap.xml` (nicht von Hand ändern).
- Prompts + kostenlose Stock-Suche für Web und Buch: `python3 scripts/bild_prompts.py` → `docs/bild-auftrag.md`.
- Linien-Illustrationen statt KI-Fotos (einheitlicher Stil, Lucide-Icons): `python3 scripts/illustrationen.py` (Buch-PNG + Web-WebP, setzt bilder.json auf fertig; braucht rsvg-convert).
- Diagramme als SVG aus Code: `python3 scripts/diagramme.py` + `node scripts/buch-export.mjs`
  (Buch: `buch/bilder/`, Icons fürs Buch/Kindle: `buch/icons/`).
- Bild fertig: `assets/images/ki/ID.webp` (1600 px) + `ID-800.webp` ablegen, ID in `assets/bild-slots.js` bei
  `FERTIG` eintragen, in `assets/bilder.json` status `fertig` + Lizenz setzen.

## Arbeitsweise Inhalte (André, 05.12.2026)
- Die Texte im Repo (Buch-Manuskript, viele Seiten- und Blogtexte) sind **überwiegend KI-Entwürfe** (Claude).
  André überarbeitet sie später und fügt **sehr viel eigenen Content** hinzu.
- André legt sein eigenes Material derzeit im Archiv ab (`archiv/`). Archiv-Inhalte nie löschen oder
  überschreiben; sie sind Quelle für spätere Überarbeitungen.
- Andrés eigene Texte haben Vorrang vor KI-Entwürfen. Herkunft im Dateikopf kennzeichnen
  („KI-Entwurf (Claude, Datum)“ bzw. „Text von André“), damit später klar ist, was zu überarbeiten ist.
- Ersetzte Fassungen kommen nach `archiv/` (z. B. `archiv/buch/`), nicht löschen.
- Fremdtexte nie 1:1 übernehmen, auch nicht übersetzt: nur Technik in eigenen Worten (Beispiel: Prolog
  „Scheibenwischer“ → ersetzt durch „Der Lautstärkeregler“, alte Fassung in `archiv/buch/`).

## Marketing (seit 06.12.2026)
- Ordner `marketing/`: Kernbotschaften, Kanäle, Flyer/Karten, Social-Posts, Launch-Plan, E-Mail-Vorlagen. Kurze Sätze (≤ 15 Wörter).
- Alle Kurzlinks und QR-Codes: `marketing/qr-register.json` → `python3 scripts/qr_codes.py` (SVG, PNG, Druckkarte, bilder.json).
- Feste Kurzlinks für Druck: `/bonus/`, `/termin/` (Fernsitzung), `/start/` (Startseite). Adressen nie ändern, nur das Ziel.
- Design-System (Farben, Schrift, Logo, QR, Bildstil): Artifact „mindful7777 Design System“.

## Skills (Claude Code, im Repo)
- `.claude/skills/hypnose-script-buch/` – Skripte und Buchkapitel (Sicherheits- und Markenregeln, Format)
- `.claude/skills/website-update/` – Website-Ablauf, PNG → WebP (`scripts/png_zu_webp.py`), Meta/OG, Sitemap, Prüfskripte
- `.claude/skills/marken-stimme/` – Ton und Wortlisten mindful7777
- Repo ist öffentlich: andere Marken, Kunden- oder Gesundheitsdaten, Adressen und Zugangsdaten gehören nicht in
  Skills, Doku oder Code dieses Repos. Die App-Fassungen der Skills (mit allen Marken) pflegt André in der Claude-App.

## Wichtige Einzeldateien

- knowledge/verbotene_phrasen.md → VOR jedem Content-Output lesen
- assets/buch-config.js → Launch-Schalter (Amazon-Links), einzige Pflegestelle fürs Buch
- assets/style.css → VOR Stil-Änderungen lesen
- docs/icons.md → Icon- und Bildregeln, Werkzeuge
- assets/bilder.json → alle Bilder mit Lizenz und Alt-Text
- docs/mehrsprachigkeit.md → Sprachumschaltung, hreflang, Screenreader (neue Seiten)
- docs/content-workflow.md → Ablauf + SEO-Pflichtfelder für neue Inhalte
- intern/auth.js → Login-Logik, nicht ändern ohne Test
