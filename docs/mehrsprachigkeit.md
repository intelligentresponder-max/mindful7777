# Mehrsprachigkeit: DE · EN · (FR · RU)
Stand 2026-12-01 · gilt für alle neuen Seiten und für den Ausbau auf Französisch und Russisch

## Ziel
Jede öffentliche Seite gibt es auf **Deutsch und Englisch**; **Französisch** und **Russisch**
kommen schrittweise dazu. Russische Texte prüft ein Muttersprachler (Ablauf unten). Drei Dinge müssen dabei immer stimmen:
1. **Leser:** Umschalter sichtbar, Wahl wird gemerkt (`localStorage` `m7_lang`, `?lang=xx` in der URL).
2. **Screenreader:** `<html lang>` (bzw. `lang` am Block) entspricht der *angezeigten* Sprache,
   Sprachknöpfe haben vorlesbare Namen (`aria-label="Deutsch|English|Français|Русский"`, `lang`, `aria-pressed`).
3. **Suchmaschinen:** Jede Sprachfassung, die gefunden werden soll, hat eine **eigene URL**
   mit `hreflang`-Verweisen (siehe unten).

## Bestand (Audit 2026-12-01, 65 indexierbare Seiten)
| Verfahren | Seiten | Sprachen | FR nachrüsten |
|---|---|---|---|
| **i18n-Wörterbuch** (`data-i18n` + `const i18n={en:{…},fr:{…}}`, DE steht im HTML) – z. B. `index.html`, `blog/01–07`, `buch.html`, `vip.html`, `vip/index.html`, `glossar.html` | 13 | DE/EN, Blog 01–07 schon mit FR | `fr:{…}` ergänzen + FR-Knopf – **einfach** |
| **Eigene Datei je Sprache** (`seite.html` + `seite-en.html`, gegenseitige `hreflang`-Links) – z. B. `afterwork`, `impressum`, `datenschutz`, `blog/*-de.html` | 21 (17 Paare) | DE/EN | `seite-fr.html` anlegen, `hreflang` in **allen** Fassungen ergänzen – **SEO-stark** |
| **Inline-Spans** (`<span data-l="en" class="il">` bzw. `inline-lang`) – `sock-anchor-ebook`, `sock-anchor-protocol` u. a. | 6 | DE/EN | erst auf i18n-Wörterbuch umbauen, dann FR – **aufwendig** |
| **Nur eine Sprache** | ~25 | DE oder EN | je Seite entscheiden |

Gemeinsame Bausteine, die schon **4-sprachig** sind bzw. jede Sprache mit Wörterbuch annehmen:
- `tools/telegram-bot/worker.js` – Telegram-Bot DE/EN/FR/RU (Sprache aus Telegram, Knopf zum Wechseln).
- `assets/thema-vorschlagen.js` – DE/EN/FR/RU fertig; folgt `<html lang>`.
- `buch.html`, `vip.html`, `vip/index.html` – nehmen jede Sprache an, für die ein `i18n`-Eintrag
  existiert (sonst Deutsch). Impressum/Datenschutz: DE → deutsche, alle anderen → englische Fassung.
- `assets/buch-config.js` – `untertitel.fr/.ru`, `amazonFr`, `amazonRu` vorbereitet (Amazon hat keinen russischen Shop; RU nutzt sonst `amazonCom`).
- `buch.html` – Amazon-Knopf in DE/EN/FR/RU beschriftet.

Hinweis: `assets/lang.js` (Blöcke mit Klasse `.lang`) **nicht** für neue Seiten nutzen –
die Klasse `.lang` ist in `assets/style.css` der Umschalter-Container und kollidiert.

## Standard für neue Seiten
- **Inhaltsseiten, die gefunden werden sollen** (Blog, Buch, Angebote):
  eine Datei pro Sprache – `slug.html` (DE), `slug-en.html`, später `slug-fr.html` –
  und im `<head>` jeder Fassung **alle** Verweise:
  ```html
  <link rel="alternate" hreflang="de" href="https://intelligentresponder-max.github.io/mindful7777/slug.html">
  <link rel="alternate" hreflang="en" href="https://intelligentresponder-max.github.io/mindful7777/slug-en.html">
  <link rel="alternate" hreflang="fr" href="https://intelligentresponder-max.github.io/mindful7777/slug-fr.html">
  <link rel="alternate" hreflang="x-default" href="https://intelligentresponder-max.github.io/mindful7777/slug.html">
  ```
  Canonical zeigt jeweils auf **sich selbst**. Der Umschalter ist ein Link auf die andere Datei
  (`<a href="slug-en.html" hreflang="en" lang="en" aria-label="English">EN</a>`).
- **Werkzeuge, Funnel, Login-Seiten** (nicht für die Suche wichtig): eine Datei mit
  i18n-Wörterbuch nach dem Muster von `vip.html`. `setLang()` muss `document.documentElement.lang`
  setzen und `aria-pressed` der Knöpfe pflegen.
- Warum nicht überall Wörterbuch? Suchmaschinen indexieren pro URL in der Regel nur die Sprache,
  die ohne Klick erscheint (hier Deutsch). Englisch/Französisch per JavaScript sind für Leser da,
  bringen aber kaum Suchtreffer.

## Schriften (wichtig für Russisch)
DM Sans und DM Mono haben **keine kyrillischen Zeichen**, Playfair Display schon.
`assets/style.css` lädt deshalb **Manrope** und **JetBrains Mono** als Ausweichschriften;
der Browser holt sie nur für Zeichen, die in DM Sans/DM Mono fehlen (DE/EN laden nichts zusätzlich).
Seiten mit eigenem Schrift-Import (ohne `style.css`) müssen bei einer RU-Fassung dieselben
Familien ergänzen: `&family=Manrope:wght@400;500;700&family=JetBrains+Mono:wght@400;500` und
im `font-family` jeweils direkt hinter `"DM Sans"` bzw. `"DM Mono"` eintragen.

## Französisch / Russisch einführen – Reihenfolge
1. **Rechtliches zuerst:** `impressum-fr.html`/`-ru.html`, `datenschutz-fr.html`/`-ru.html`
   (Übersetzung prüfen lassen). Danach in `thema-vorschlagen.js`, `buch.html`, `vip.html`,
   `vip/index.html` die Regel „nicht DE → EN“ um `fr → -fr.html` / `ru → -ru.html` erweitern
   und im Telegram-Bot `SITE_LANG` auf `fr`/`ru` umstellen.
2. **Kernseiten:** `buch-fr.html`/`buch-ru.html` (bzw. `fr:{…}`/`ru:{…}` in `buch.html`), `vip.html`, Startseite.
3. **Blog:** Artikel 01–07 haben FR schon im Wörterbuch – für Suchtreffer als eigene
   `-fr.html`-Dateien ausspielen; neue Artikel direkt dreisprachig anlegen.
4. **Kit:** eigene Willkommensmail je Sprache (Tag/Formular „fr“, „ru“), siehe `docs/kit-vip-einrichtung.md`.
5. **Sitemap:** `-fr.html`/`-ru.html`-Seiten eintragen; `hreflang="ru"` in allen Fassungen.

## Prüfung durch Muttersprachler (RU, FR)
1. Neue Texte als Entwurf anlegen; `docs/uebersetzung-pruefliste.md` aktualisieren
   (Tabelle: Schlüssel · Deutsch · Entwurf · Korrektur).
2. Liste an den Prüfer geben; Korrekturen eintragen, Markencheck, Tests (`tools/telegram-bot`: `npm test`).
3. Erst danach Sprache sichtbar schalten (Knopf auf der Website, Telegram-Befehlsmenü).

## Markenregeln auf Französisch (zusätzlich zu `knowledge/verbotene_phrasen.md`)
Nicht verwenden: *énergie, guérison/guérir, vibration, univers, manifestation, loi de l’attraction,
âme, spirituel, divin, « lâcher prise », « ouvre ton cœur »*.
Stattdessen: *nerf vague, conditionnement classique (Pavlov), transition des ondes cérébrales,
bêta/alpha/thêta, mesurable, reproductible, à la demande, protocole, reset, ancre, calibrage, stack, VFC (HRV)*.
Anrede: **tu** (analog zum Deutschen „du“).

## Markenregeln auf Russisch
Nicht verwenden: *энергия, исцеление/исцелять, вибрации, частоты (в эзотерическом смысле),
вселенная, манифестация, закон притяжения, душа, духовный, божественный, «свет и любовь»,
«открой своё сердце», «отпусти»*.
Stattdessen: *блуждающий нерв, классическое обусловливание (Павлов), переход мозговых волн,
бета/альфа/тета, измеримо, воспроизводимо, по запросу, протокол, reset, якорь, калибровка,
стек, ВСР (вариабельность сердечного ритма, HRV)*.
Anrede: **ты** (analog „du“). Keine Heilversprechen – wie im Deutschen.

## Prüfen (vor jedem Merge)
- Browser: jede Sprache anklicken → Text wechselt, `<html lang>` wechselt, keine JS-Fehler, 390 px ohne Querscrollen.
- Alle Fassungen verweisen per `hreflang` aufeinander (inkl. `x-default`).
- Markencheck in jeder Sprache.
