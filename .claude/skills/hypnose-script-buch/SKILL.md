---
name: hypnose-script-buch
description: Schreibt, prüft und ordnet Hypnose-Skripte und Buchkapitel für das mindful7777-Buch „Reset on Demand“ ein (Pre-Talk, Set-Up, Schnellinduktion, Vertiefung, Anker, Ausleitung) – mit Sicherheitsregeln, Markenregeln, Icon an jeder Überschrift, Bild-Slot mit Alt-Text und WebP-Prompt, DE zuerst, dann EN. Verwenden, sobald ein Skript, eine Induktion, eine Suggestion, ein Anker oder ein Buchkapitel geschrieben, überarbeitet oder ins Manuskript (docs/buch/) übernommen werden soll.
---

# Hypnose-Script-Buch (mindful7777)

Repo-Fassung. Diese Datei liegt in einem **öffentlichen** Repo: keine anderen Marken, keine Kundendaten,
keine Zugangsdaten hier eintragen. Andere Buchprojekte werden außerhalb dieses Repos gepflegt.

## Wo was liegt
- Manuskript: `docs/buch/manuskript/` (Kapitel-Dateien), Gesamtfassung bauen und prüfen:
  `python3 scripts/buch_zusammenbauen.py` (Icons, Bild-IDs, Verbotswörter)
- Skript-Teil „Reset on Demand“: `docs/buch/manuskript/` (Prolog + Teil V), englische Fassung `docs/buch/en/`
- Gliederung und Entscheidungen: `docs/buch/gliederung.md`
- Bilder: `assets/bilder.json` (ID, Alt DE/EN, Prompt, Lizenz), Prompts erzeugen: `python3 scripts/bild_prompts.py`
- Titel, Untertitel, Kapitelliste für die Website: nur `assets/buch-config.js`

## Ablauf jeder Session (Impromptu)
1. Pre-Talk und Rapport: Aufklärung, Rahmen, Vertrauen
2. Set-Up: Vorübungen und Suggestibilitätstests (magnetische Finger, Buch und Ballon, klebende Hände)
3. Schnellinduktion – nur nach erfolgreichem Set-Up (Hand-Drop, Drei-Atemzüge)
4. Vertiefung (Wärmewelle, Countdown 10–1, Reset-Raum)
5. Suggestionen und Anker (Konditionierung nach Pavlov)
6. Ausleitung (Count-up 1–10), immer vollständig

## Sicherheitsregeln (nicht verhandelbar)
- Nur ab 18, Zustimmung vorab, vereinbartes Stopp-Signal
- Induktion nur sitzend mit Lehne, nie stehend
- Keine Erinnerungsarbeit; ungerichtet fragen („Was nimmst du jetzt wahr?“), nie Vorannahmen („Wie sah … aus?“)
- Keine Auslöser, die ohne Zustimmung oder an unsicheren Orten wirken (nie beim Autofahren, nie an Maschinen)
- Keine Besitz- oder Willenlosigkeits-Suggestionen, nichts „gegen den Willen“
- Ausschluss: Epilepsie, Psychose, akute psychische Krise → Verweis an Fachleute
- Jede Suggestion wird aufgelöst; nur der bewusst gesetzte Anker bleibt, unter Kontrolle der Person
- Fremdtexte nie 1:1 übernehmen, nur Technik in eigenen Worten, ohne Namen

## Markenregeln
Tagline: WHY NOT? BE THE CHANGE.
Ja: Vagus-Nerv, Pavlov, Brainwave-Transition, Beta/Alpha/Theta, messbar, reproduzierbar, on demand,
Protokoll, Reset, Anker, Kalibrierung, Stack, HRV.
Nein (vollständig: `knowledge/verbotene_phrasen.md`): Chakren, Energie, Heilung, Schwingung, Frequenz als
Wirkversprechen, Universum, Manifestation, Seele, spirituell, göttlich, „lass los“, Heilversprechen, „Therapie“.
Zahlen nur belegt (Theta 4–8 Hz, Alpha 8–13 Hz, Beta 13–30 Hz) oder als „fiktives Beispiel“ gekennzeichnet.

## Format jedes Kapitels
- Über jeder Überschrift `<!-- icon: name -->` (Vokabular: `assets/icons/vokabular.json`, Tabu-Icons beachten)
- Deutsch zuerst; Englisch in `docs/buch/en/`
- Skript in Anführungszeichen, Regieanweisung kursiv in Klammern, danach **Kalibrierung:** (woran man die Wirkung erkennt)
- Ein Bild-Slot pro Kapitel: `<!-- bild: ID -->`, Eintrag in `assets/bilder.json` mit Alt-Text DE/EN
  (beschreibt, was zu sehen ist und warum; ≤ 125 Zeichen, ohne „Bild von“)
- Bild-Prompt (EN): flache Editorial-Illustration, Mitternachtsblau #1B2845, Gold #D4A574, Beige #F7F4EE,
  kein Text im Bild, 1 px Goldrahmen, 16:9; Buchfassung zusätzlich in Graustufen prüfen
- Am Kapitelende Protokoll-Box (`list-checks`) und Messpunkt (`ruler`)
- Nach dem Einfügen: Kapitelnummern, Querverweise und `python3 scripts/buch_zusammenbauen.py --check`

## Bilder
PNG erzeugen → WebP (1600 px + 800 px) → `assets/images/ki/<ID>.webp`, im Manifest `status: fertig` + Lizenz,
bei Web-Slots die ID in `assets/bild-slots.js` bei `FERTIG` eintragen. Buchfassung: `buch/bilder/<ID>.png`, 300 dpi, Graustufen.

## Antworten
Kurz, auf Deutsch, Ergebnis zuerst, mit einem konkreten nächsten Schritt.
