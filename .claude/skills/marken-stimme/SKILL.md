---
name: marken-stimme
description: Ton, Wortlisten und Formatregeln der Marke mindful7777 – prüft und schreibt Texte (Website, Blog, Buch, Newsletter, Social/X, VIP) so, dass sie sachlich, messbar und frei von Esoterik- und Heilversprechen sind. Verwenden bei jedem Text für mindful7777, bei „klingt das richtig?“, Korrekturlesen, Posts, Produkt- und Buchtexten.
---

# Marken-Stimme mindful7777

Repo-Fassung (öffentliches Repo). Andere Marken werden strikt getrennt und **nie** in mindful7777-Texten,
auf der Website, im VIP-Bereich oder im Newsletter erwähnt oder verlinkt.

## Kern
- **Tagline:** WHY NOT? BE THE CHANGE.
- **Zielgruppe:** High-Performer, Biohacker, Selbstoptimierer
- **Ton:** wissenschaftlich, transparent, funktional, ruhig. Keine Manipulation. Nutzen statt Druck:
  nicht „Du musst jeden Abend üben“, sondern „Wer abends übt, verankert den Reset schneller“.
- Zustimmung und Ausstieg sind in jeder Übung ausdrücklich möglich.
- Ansprache: „du“, neutral und inklusiv.

## Immer verwenden
Vagus-Nerv, Klassische Konditionierung (Pavlov), Brainwave-Transition, Beta / Alpha / Theta, messbar,
reproduzierbar, on demand, Protokoll, Reset, Anker, Kalibrierung, Stack, HRV.

## Nie verwenden
Chakren, Energie (spirituell), Heilung/heilen, Schwingung, Frequenz als Wirkversprechen (z. B. „432 Hz“),
Universum, Manifestation, Gesetz der Anziehung, Seele, spirituell, göttlich, Licht und Liebe,
„öffne dein Herz“, „lass los“, „fühle die Energie“, „Therapie“, „garantiert“, „100 %“, „Bestseller“.
Manipulationsmuster: „kritischen Verstand umgehen“, „willenlos“, künstliche Verknappung, erfundene Testimonials.
Vollständig: `knowledge/verbotene_phrasen.md` (der Medien-Check prüft Alt-Texte automatisch).

## Zahlen
Nur mit Quelle oder als „fiktives Beispiel“ gekennzeichnet. Belegte Bänder: Beta 13–30 Hz, Alpha 8–13 Hz,
Theta 4–8 Hz, Delta 0,5–4 Hz. Keine erfundenen Verkaufszahlen oder Rezensionen.

## Format
- Mindestens ein Icon pro Überschrift (Lucide-Vokabular, keine Esoterik-Icons)
- Bilder mit Alt-Text DE/EN für blinde Menschen, selbst gehostet, feste ID
- DE zuerst, dann EN
- Kurz: ein Gedanke pro Satz, keine Gedankenstrich-Einschübe als Stilmittel
- Pflicht: Disclaimer aus `knowledge/disclaimer.md` bei Audio, PDF und Landingpages

## Design (ACCIO v1)
Mitternachtsblau #1B2845 · Surface #243358 · Gold #D4A574 · Beige #F7F4EE · Playfair Display / DM Sans / DM Mono ·
Bildrahmen 1 px Gold · Gold-Spirale 38 % unten rechts. Sub-Brand Ares: Schwarz/Orange, Hinweis „Eine Linie von mindful7777“.

## Schnellprüfung
```bash
grep -rniE "chakra|heilung|schwingung|universum|manifest|anziehung|seele|spirituell|göttlich|432 ?hz|licht und liebe|lass los" DATEI
```
Treffer einzeln prüfen: Fachbegriffe in neutralem Zusammenhang sind erlaubt.
