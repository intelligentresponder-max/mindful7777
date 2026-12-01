# mindful7777 Telegram-Bot

Wer dem Bot `/start` schickt, bekommt ein Willkommensmenü mit Knöpfen:
**Buch · VIP-Bereich für Leser · Blog · Einzelsitzung · Sprache**.
Sprache automatisch aus Telegram (DE/EN/FR/RU, sonst EN), wechselbar per Knopf
oder `/sprache`. Der Bot **speichert nichts** und loggt keine Nachrichten.

Läuft als Cloudflare Worker (kostenloser Tarif reicht), wie `tools/trance-forge/worker`.

| Datei | Zweck |
|---|---|
| `worker.js` | Bot-Logik und alle Texte (`TEXT`) |
| `test/bot.test.mjs` | Tests – `npm test` |
| `wrangler.toml` | Cloudflare-Konfiguration (ohne Geheimnisse) |

---

## Einrichtung (einmalig, ca. 15 Minuten, am PC)

### 1. Bot bei Telegram anlegen
In Telegram **@BotFather** öffnen → `/newbot` → Name `mindful7777` → Benutzername,
z. B. `mindful7777_bot` (muss auf `bot` enden). BotFather schickt den **Token**
(`123456:ABC…`). Den Token niemandem schicken und nirgends ins Repo schreiben.

Optional bei BotFather: `/setdescription`, `/setabouttext`, `/setuserpic` (Logo).

### 2. Cloudflare vorbereiten
Kostenloses Konto auf cloudflare.com, dann im Terminal (Node.js nötig):

```bash
npm install -g wrangler
```

```bash
wrangler login
```

### 3. Geheimnisse hinterlegen
Im Ordner `tools/telegram-bot`:

```bash
cd tools/telegram-bot
```

Token von BotFather einfügen, wenn gefragt:

```bash
wrangler secret put TG_BOT_TOKEN
```

Ein frei gewählter Zufallswert (nur Buchstaben, Ziffern, `_` und `-`, 20–256 Zeichen),
z. B. erzeugt mit:

```bash
node -e "console.log(require('crypto').randomBytes(24).toString('hex'))"
```

```bash
wrangler secret put TG_WEBHOOK_SECRET
```

Den Zufallswert für Schritt 5 kurz bereithalten.

### 4. Veröffentlichen

```bash
wrangler deploy
```

Wrangler zeigt die Adresse, z. B. `https://mindful7777-telegram-bot.<dein-name>.workers.dev`.
Kontrolle im Browser: `…workers.dev/health` zeigt `ok`.

### 5. Telegram mit dem Worker verbinden
`<TOKEN>`, `<WORKER-URL>` und `<SECRET>` ersetzen (einmalig, in einer Zeile):

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/setWebhook" -d "url=<WORKER-URL>/telegram" -d "secret_token=<SECRET>" -d "allowed_updates=[\"message\",\"callback_query\"]"
```

Antwort muss `"ok":true` enthalten. Prüfen:

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/getWebhookInfo"
```

### 6. Befehlsmenü in Telegram (optional, empfohlen)

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/setMyCommands" -H "content-type: application/json" -d '{"commands":[{"command":"start","description":"Menü öffnen"},{"command":"sprache","description":"Sprache wählen"}],"language_code":"de"}'
```

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/setMyCommands" -H "content-type: application/json" -d '{"commands":[{"command":"start","description":"Open the menu"},{"command":"language","description":"Choose a language"}]}'
```

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/setMyCommands" -H "content-type: application/json" -d '{"commands":[{"command":"start","description":"Открыть меню"},{"command":"language","description":"Выбрать язык"}],"language_code":"ru"}'
```

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/setMyCommands" -H "content-type: application/json" -d '{"commands":[{"command":"start","description":"Ouvrir le menu"},{"command":"language","description":"Choisir la langue"}],"language_code":"fr"}'
```

### 7. Testen
Bot in Telegram öffnen (`t.me/<benutzername>`) → **Start**. Menü erscheint;
„🌐 Sprache“ → Русский → Menü auf Russisch.

### 8. Auf der Website verlinken
In `assets/buch-config.js` bei `telegramBot` den Benutzernamen ohne `@` eintragen
(z. B. `'mindful7777_bot'`). Dann erscheint auf Buch- und VIP-Seite der Link
„Auch auf Telegram“ (`https://t.me/<benutzername>?start=web`).

---

## Texte ändern
Alle Texte stehen in `worker.js` unter `TEXT` (de/en/fr/ru). Nach Änderungen:

```bash
npm test
```

```bash
wrangler deploy
```

FR/RU sind Entwürfe – vor dem Start von Muttersprachlern prüfen lassen
(`docs/uebersetzung-pruefliste.md`). Markenregeln: `knowledge/verbotene_phrasen.md`;
der Test prüft die Verbotsliste in allen vier Sprachen.

## Datenschutz
Der Bot verarbeitet nur, was Telegram bei jeder Nachricht mitschickt (Chat-ID,
Sprache, Nachrichtentext), um sofort zu antworten, und speichert nichts.
Abschnitt „Telegram-Bot“ in `datenschutz.html` / `datenschutz-en.html`.

## Bot abschalten

```bash
curl -s "https://api.telegram.org/bot<TOKEN>/deleteWebhook"
```
