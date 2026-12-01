# Claude-Projekt „mindful7777“ einrichten (PC) und vom Handy nutzen

Ziel: Am PC einmal ein Projekt in Claude anlegen, das Marke, Regeln und Vorlagen kennt.
Danach schreibst du Inhalte bequem in der Claude-App am Handy, und Claude Code stellt sie
auf die Website.

Zwei Werkzeuge, zwei Aufgaben:
| | **Claude-Projekt** (claude.ai → Projekte) | **Claude Code** (claude.ai/code bzw. „Code“ in der App) |
|---|---|---|
| Wofür | Ideen sammeln, Artikel entwerfen, Texte prüfen | Dateien im Repo ändern, veröffentlichen (Branch + PR) |
| Kennt | Projektwissen (Regeln, Vorlagen) | das ganze Repo + Cloud-Umgebung „mindful7777“ |
| Ändert das Repo | nein | ja |

Menünamen in Claude ändern sich gelegentlich – wenn ein Begriff nicht exakt passt,
such den sinngleichen Eintrag.

---

## Teil A – am PC (einmalig, ca. 10 Minuten)

1. **claude.ai** im Browser öffnen → links **Projekte** → **Neues Projekt**.
   Name: `mindful7777`, Beschreibung: „Inhalte für Website, Blog und VIP-Bereich“.
2. **Anweisungen** des Projekts öffnen und den Text aus
   `docs/claude-projekt/projekt-anweisungen.md` einfügen (alles unter der Linie).
3. **Projektwissen** hinzufügen – diese Dateien:
   - `CLAUDE.md`
   - `knowledge/verbotene_phrasen.md`
   - `knowledge/markenrichtlinie.md`
   - `knowledge/glossar.md`
   - `knowledge/disclaimer.md`
   - `docs/claude-projekt/content-vorlagen.md`

   **Weg 1 (empfohlen): über GitHub.** Im Projektwissen „Hinzufügen“ → **GitHub** wählen,
   das Repo `intelligentresponder-max/mindful7777` verbinden und genau diese Dateien
   anhaken. Vorteil: Ändern sich die Dateien im Repo, kannst du sie im Projekt
   aktualisieren, statt neu hochzuladen.
   **Weg 2: hochladen.** Dateien auf GitHub öffnen → „Download raw file“ → im Projekt hochladen.
4. **Test-Chat im Projekt:** „Gib mir 3 Ideen-Notizen zum Thema Schlaf.“
   Prüfe: Antwort auf DE + EN? Ideen-Format? Am Ende „Markencheck“?
   Wenn ja, ist das Projekt fertig.

## Teil B – am Handy (laufend)

**Voraussetzung:** Claude-App installiert, mit demselben Konto angemeldet. Projekte
erscheinen automatisch auch in der App.

### Idee festhalten (1 Minute)
App → **Projekte** → `mindful7777` → neuer Chat → „Idee: …“ (gern per Spracheingabe).

### Artikel schreiben
1. Im Projekt-Chat: „Artikel zu <Thema>“ – Claude fragt kurz nach und liefert den Entwurf
   nach Vorlage (DE + EN) plus am Ende den Block **„Übergabe an Claude Code“**.
2. Lesen, Änderungen im Chat wünschen, bis es passt.
3. Den Übergabe-Block kopieren.

### Veröffentlichen
1. App → **Code** (oder im Browser claude.ai/code) → neue Sitzung mit dem Repo
   `intelligentresponder-max/mindful7777` und der Umgebung **mindful7777**.
2. Übergabe-Block einfügen und senden.
3. Claude Code legt die Seite an, prüft Marke, Links und Handy-Ansicht und öffnet einen
   **Pull Request**. Du schaust ihn an und tippst auf **Merge** – danach ist der Artikel
   in wenigen Minuten live.

### Themenvorschläge von Lesern
Kommen per Mail an mindful7777@gmail.com („Themenvorschlag: …“). Mail-Text in den
Projekt-Chat kopieren: „Mach daraus eine Ideen-Notiz.“

## Was nicht ins Projekt gehört
- **Das VIP-Passwort** – nie ins Projektwissen, nie in einen Projekt-Chat.
  VIP-Inhalte änderst du nur in einer Claude-Code-Sitzung (Anleitung:
  `docs/kit-vip-einrichtung.md`).
- Private Klientendaten (`sessions/leo7.html`, Coaching-Notizen).

## Pflege
Ändern sich Regeln oder Vorlagen: zuerst die Datei im Repo ändern (über Claude Code),
dann im Projektwissen aktualisieren (bei Weg 1 einmal „synchronisieren“/neu auswählen).
