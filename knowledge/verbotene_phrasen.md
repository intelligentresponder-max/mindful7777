---
zweck: Vollständige Verbotsliste für alle mindful7777-Texte (Website, Blog, PDF, Audio-Skript, Social)
agenten: content, visual, coaching
stand: 01.12.2026
verantwortlich: André
quellen: CLAUDE.md (Brand-Regeln), knowledge/discord-onboarding-ffm777.md (Anti-Pattern), knowledge/disclaimer.md
---

# mindful7777 — Verbotene Phrasen

Vor jedem Output prüfen. Gilt für DE und EN (englische Entsprechungen in Klammern).
Französisch und Russisch: eigene Listen in `docs/mehrsprachigkeit.md` (Abschnitte „Markenregeln auf …“);
der Telegram-Bot-Test prüft die Liste in allen vier Sprachen.

## 1. Esoterik-Begriffe (niemals)

| Verboten | Stattdessen |
|---|---|
| Chakren (chakras) | Vagus-Nerv, Nervensystem |
| Energie (energy) im spirituellen Sinn | Aktivierung, Erregungsniveau, HRV |
| Heilung, heilen (healing) | Reset, Regulation, Erholung |
| Schwingung (vibration) | Rhythmus, Brainwave-Transition |
| Frequenz (frequency) als Wirkversprechen, z. B. „432 Hz“ | Beta / Alpha / Theta (Theta = 4–8 Hz) |
| Universum (universe) | — streichen |
| Manifestation, manifestieren | Ziel, Kalibrierung, Protokoll |
| Gesetz der Anziehung (law of attraction) | Klassische Konditionierung (Pavlov) |
| Seele (soul) | Unterbewusstsein, innerer Zustand |
| spirituell (spiritual) | messbar, reproduzierbar |
| göttlich (divine) | — streichen |
| Licht und Liebe (love and light) | — streichen |
| „öffne dein Herz“ (open your heart) | konkrete Anweisung zum Atem/Körper |
| „lass los“ (let go) | „lass die Schultern sinken“, „atme langsam aus“ |
| „fühle die Energie“ (feel the energy) | „spür, wie der Puls ruhiger wird“ |

## 2. Manipulations-Muster (niemals)

- „Kritischen Verstand umgehen“ (bypassing the critical mind) → transparent erklären, was passiert
- „ohne nachzudenken“ (without thinking), „gehorsam“, „willenlos“ (obedient, mindless) → Zustimmung und Ausstieg jederzeit
- In-Group/Out-Group-Druck („nur echte Mitglieder …“) → inklusiv formulieren
- Künstliche Verknappung und Zeitdruck ohne realen Grund
- Erfundene Testimonials oder Zahlen ohne Quelle

## 3. Heils- und Wirkversprechen (niemals)

- „heilt Angst / Depression / Trauma“, „garantiert“, „100 %“, „sofort geheilt“
- Jede Aussage, die Therapie, Medikamente oder ärztliche Behandlung ersetzt
- Passender Disclaimer aus `knowledge/disclaimer.md` ist Pflicht für jedes Audio, PDF und jede Landingpage

## 4. Schnellprüfung (Terminal)

```bash
grep -rniE "chakra|heilung|schwingung|universum|manifest|anziehung|seele|spirituell|göttlich|432 ?hz|licht und liebe|lass los" --include=*.html . | grep -v archiv/
```

Treffer einzeln prüfen: Fachbegriffe in neutralem Zusammenhang (z. B. „Energieverbrauch“ in einem Physiologie-Satz) sind erlaubt.
