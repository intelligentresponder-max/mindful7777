# Content-Vorlagen mindful7777
Stand 2026-12-01 · Wissensdatei für das Claude-Projekt „mindful7777“

## 1. Blog-Artikel (Vorlage)

Vorbild im Repo: `blog/03-vagusnerv-atmung.html` (eine Datei, DE im HTML, EN im
`i18n`-Wörterbuch am Ende). Länge: 500–900 Wörter je Sprache.

Liefere den Entwurf in genau dieser Gliederung, zuerst DE, dann EN:

```
SLUG: 12-kurzer-thema-slug          (nächste freie Nummer, nur a–z, 0–9, -)
META-TITEL (≤ 60 Zeichen): …  | mindful7777
META-BESCHREIBUNG (≤ 155 Zeichen): …
EYEBROW (2–3 Wörter, z. B. „Körper & Nervensystem“): …
H1: …
UNTERZEILE (1–2 Sätze): …
LEAD (2–3 Sätze, holt den Leser bei seinem Problem ab): …

01 Zwischenüberschrift
   2 Absätze
02 Zwischenüberschrift
   2 Absätze
03 Zwischenüberschrift (Praxis: was du heute konkret tust)
   2 Absätze, gern eine kurze Schrittfolge

GLOSSAR (3–5 Begriffe): Begriff – Erklärung in einem Satz
CTA-ÜBERSCHRIFT (Frage): …
CTA-TEXT (1–2 Sätze, Sog statt Druck, keine Versprechen): …
CTA-ZIEL: buch.html | vip.html | stack-guide.html | anderer Artikel
DISCLAIMER: Standard aus disclaimer.md, bei Atem-/Körperthemen Hinweis auf Ärztin/Arzt
INTERNE LINKS: 1–2 passende bestehende Artikel
OG-BILD: vorhandenes Bild aus assets/images/ oder „neu nötig: Motiv …“
```

### Übergabe an Claude Code (am Ende jedes Artikels mitliefern)
```
Neuer Blog-Artikel für mindful7777 – bitte umsetzen:
1. blog/<SLUG>.html nach dem Muster von blog/03-vagusnerv-atmung.html anlegen
   (DE im HTML, EN im i18n-Wörterbuch, Glossar, CTA, Disclaimer, Footer),
   Text siehe unten. FR-Button weglassen, wenn kein FR-Text dabei ist.
2. Thema-vorschlagen-Skript einbinden (../assets/thema-vorschlagen.js).
3. Karte im Wissens-Cluster von index.html ergänzen (DE + EN-Wörterbuch).
4. sitemap.xml um den Artikel ergänzen (lastmod = heute).
5. Markencheck gegen knowledge/verbotene_phrasen.md, Link-Checker laufen lassen
   (python3 -I -B scripts/link_checker.py, Report nicht committen),
   im Browser bei 390 px prüfen, dann Branch + Draft-PR.
--- TEXT ---
<kompletter Entwurf DE + EN>
```

## 2. Ideen-Notiz (für unterwegs)
```
IDEE: <Titel in 5–8 Wörtern>
FÜR WEN: <Situation des Lesers>
KERN: <eine Aussage, die der Artikel belegt>
PROTOKOLL-BEZUG: Sock-Anchor | Vagus/Atmung | Konditionierung | Brainwave | HRV | Stack
QUELLE/ANLASS: <Themenvorschlag eines Lesers, eigene Beobachtung, Studie …>
FORMAT: Artikel | VIP-Inhalt | Social-Post | Buch-Kapitel
```

## 3. Social-Post (Instagram/Discord)
```
HOOK (1 Zeile)
3–5 kurze Zeilen Inhalt
CTA: „Mehr im Blog → Link“ oder „Leser-Bonus → vip.html“
Kurz-Disclaimer aus disclaimer.md (Abschnitt 2)
```

## 4. VIP-Inhalt (nur für Leser)
- Wird im Repo **verschlüsselt** gepflegt: `vip/_quelle/inhalt.html` → `node scripts/vip-tresor.mjs verschluesseln`.
- Entwurf hier als Karte liefern: `Kategorie | Titel | 1–2 Sätze | Link-Ziel`.
- Umsetzung nur in einer Claude-Code-Sitzung (braucht das Passwort, das **nie** ins Projekt gehört).
  Anleitung: `docs/kit-vip-einrichtung.md`.

## 5. Wo was liegt (Kurzfassung)
| Was | Datei |
|---|---|
| Startseite + Wissens-Cluster | `index.html` |
| Blog-Artikel | `blog/*.html`, ältere Funnel-Artikel `funnel/blog-*.html` |
| Buch (Titel, Amazon-Link, Kit-Formular) | `assets/buch-config.js` (einzige Stelle) |
| Leser-Bonus-Seite / VIP-Login | `vip.html` / `vip/` |
| Themenvorschläge der Leser | kommen per Mail an mindful7777@gmail.com |
| Bilder | `assets/images/`, Stock mit Nachweis in `assets/images/stock/CREDITS.md` |

Ausführlicher Ablauf inkl. SEO-Pflichtfeldern: `docs/content-workflow.md`.
Sprachen und dritte Sprache (FR): `docs/mehrsprachigkeit.md`.
