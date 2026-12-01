# Mehrsprachigkeit: DE · EN · (FR)
Stand 2026-12-01 · gilt für alle neuen Seiten und für den Ausbau auf Französisch

## Ziel
Jede öffentliche Seite gibt es auf **Deutsch und Englisch**; **Französisch** kommt
schrittweise dazu. Drei Dinge müssen dabei immer stimmen:
1. **Leser:** Umschalter sichtbar, Wahl wird gemerkt (`localStorage` `m7_lang`, `?lang=xx` in der URL).
2. **Screenreader:** `<html lang>` (bzw. `lang` am Block) entspricht der *angezeigten* Sprache,
   Sprachknöpfe haben vorlesbare Namen (`aria-label="Deutsch|English|Français"`, `lang`, `aria-pressed`).
3. **Suchmaschinen:** Jede Sprachfassung, die gefunden werden soll, hat eine **eigene URL**
   mit `hreflang`-Verweisen (siehe unten).

## Bestand (Audit 2026-12-01, 65 indexierbare Seiten)
| Verfahren | Seiten | Sprachen | FR nachrüsten |
|---|---|---|---|
| **i18n-Wörterbuch** (`data-i18n` + `const i18n={en:{…},fr:{…}}`, DE steht im HTML) – z. B. `index.html`, `blog/01–07`, `buch.html`, `vip.html`, `vip/index.html`, `glossar.html` | 13 | DE/EN, Blog 01–07 schon mit FR | `fr:{…}` ergänzen + FR-Knopf – **einfach** |
| **Eigene Datei je Sprache** (`seite.html` + `seite-en.html`, gegenseitige `hreflang`-Links) – z. B. `afterwork`, `impressum`, `datenschutz`, `blog/*-de.html` | 21 (17 Paare) | DE/EN | `seite-fr.html` anlegen, `hreflang` in **allen** Fassungen ergänzen – **SEO-stark** |
| **Inline-Spans** (`<span data-l="en" class="il">` bzw. `inline-lang`) – `sock-anchor-ebook`, `sock-anchor-protocol` u. a. | 6 | DE/EN | erst auf i18n-Wörterbuch umbauen, dann FR – **aufwendig** |
| **Nur eine Sprache** | ~25 | DE oder EN | je Seite entscheiden |

Gemeinsame Bausteine, die schon **3-sprachig** sind bzw. jede Sprache mit Wörterbuch annehmen:
- `assets/thema-vorschlagen.js` – DE/EN/FR fertig; folgt `<html lang>`.
- `buch.html`, `vip.html`, `vip/index.html` – nehmen jede Sprache an, für die ein `i18n`-Eintrag
  existiert (sonst Deutsch). Impressum/Datenschutz: DE → deutsche, alle anderen → englische Fassung.
- `assets/buch-config.js` – `untertitel.fr` und `amazonFr` vorbereitet.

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

## Französisch einführen – Reihenfolge
1. **Rechtliches zuerst:** `impressum-fr.html`, `datenschutz-fr.html` (Übersetzung prüfen lassen).
   Danach in `thema-vorschlagen.js`, `buch.html`, `vip.html`, `vip/index.html` die Regel
   „nicht DE → EN“ um `fr → -fr.html` erweitern.
2. **Kernseiten:** `buch-fr.html` (bzw. `fr:{…}` in `buch.html`), `vip.html` (`fr:{…}`), Startseite.
3. **Blog:** Artikel 01–07 haben FR schon im Wörterbuch – für Suchtreffer als eigene
   `-fr.html`-Dateien ausspielen; neue Artikel direkt dreisprachig anlegen.
4. **Kit:** eigene Willkommensmail auf Französisch (Tag/Formular „fr“), siehe `docs/kit-vip-einrichtung.md`.
5. **Sitemap:** `-fr.html`-Seiten eintragen.

## Markenregeln auf Französisch (zusätzlich zu `knowledge/verbotene_phrasen.md`)
Nicht verwenden: *énergie, guérison/guérir, vibration, univers, manifestation, loi de l’attraction,
âme, spirituel, divin, « lâcher prise », « ouvre ton cœur »*.
Stattdessen: *nerf vague, conditionnement classique (Pavlov), transition des ondes cérébrales,
bêta/alpha/thêta, mesurable, reproductible, à la demande, protocole, reset, ancre, calibrage, stack, VFC (HRV)*.
Anrede: **tu** (analog zum Deutschen „du“).

## Prüfen (vor jedem Merge)
- Browser: jede Sprache anklicken → Text wechselt, `<html lang>` wechselt, keine JS-Fehler, 390 px ohne Querscrollen.
- Alle Fassungen verweisen per `hreflang` aufeinander (inkl. `x-default`).
- Markencheck in jeder Sprache.
