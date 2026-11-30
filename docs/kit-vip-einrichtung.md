# VIP-Zugang für Buchleser: Einrichtung in Kit

**Ablauf für Leser:** Buch → `buch.html#bonus` → E-Mail eintragen → Bestätigungsmail
(Double-Opt-in) → automatische Willkommensmail mit VIP-Passwort → `vip/` → Passwort eingeben.

**Was im Repo liegt** (alles öffentlich lesbar, deshalb nie das Passwort hier eintragen):

| Datei | Zweck |
|---|---|
| `assets/buch-config.js` | Titel, Amazon-Links, Kit-Formular-ID – **einzige Stelle zum Pflegen** |
| `buch.html` | Buchseite mit Anmeldeformular (postet an Kit) |
| `vip/index.html` | Passwortabfrage, entschlüsselt den Inhalt im Browser |
| `vip/inhalt.enc.json` | VIP-Inhalt, verschlüsselt (AES-GCM, PBKDF2) |
| `vip/_quelle/inhalt.html` | Klartext zum Bearbeiten – **nur lokal**, steht in `.gitignore` |
| `scripts/vip-tresor.mjs` | Ver-/Entschlüsseln, Passwortwechsel |

---

## 1. Formular in Kit vorbereiten (einmalig)

Die Buchseite nutzt das bestehende Formular **9493952** („Get my free book now“).
Ein eigenes Formular ist sauberer: In Kit **Grow → Landing Pages & Forms → Create new → Form**
„Buch-Bonus“ anlegen und dessen ID (Zahl in der URL) in `assets/buch-config.js` bei
`kitFormId` eintragen.

Im Formular unter **Settings**:
1. **Incentive → „Send incentive email“ einschalten** (= Double-Opt-in, in DE Pflicht).
   Betreff z. B. „Bitte bestätige deinen VIP-Zugang“. Als Ziel nach dem Bestätigen
   „Redirect to URL“: `https://intelligentresponder-max.github.io/mindful7777/vip/`
2. **After subscribing → „Redirect to an external page“** oder die Kit-Erfolgsmeldung;
   Text: „Fast geschafft – bitte bestätige die Mail in deinem Postfach.“
3. Optional einen Tag setzen, z. B. `buchleser`.

## 2. Automation: Passwort-Mail

**Automate → Visual Automations → New**
- Auslöser: **Joins a form → „Buch-Bonus“** (Kit löst erst nach der Bestätigung aus)
- Aktion: **Email** (oder Sequenz „VIP-Willkommen“) mit dem Text unten

### Mailtext DE
> **Betreff:** Dein Zugang zum mindful7777 VIP-Bereich
>
> Hallo,
>
> danke, dass du das Buch liest. Hier ist dein Zugang zum VIP-Bereich:
>
> **Link:** https://intelligentresponder-max.github.io/mindful7777/vip/
> **Passwort:** `HIER-DAS-AKTUELLE-PASSWORT`
>
> Dort findest du den Atem-Timer, den 7-Protokolle-Stack, das Sock-Anchor-eBook und alles,
> was neu dazukommt – die geführte Audio-Session ist gerade in Produktion.
>
> Tipp: Speicher dir diese Mail. Ändert sich das Passwort, bekommst du das neue per Mail.
>
> WHY NOT? BE THE CHANGE.
> mindful7777

### Mailtext EN
> **Subject:** Your access to the mindful7777 VIP area
>
> Hi,
>
> thanks for reading the book. Here is your access to the VIP area:
>
> **Link:** https://intelligentresponder-max.github.io/mindful7777/vip/?lang=en
> **Password:** `CURRENT-PASSWORD-HERE`
>
> You will find the breath timer, the 7-protocol stack, the Sock-Anchor eBook and everything
> that is added later – the guided audio session is in production right now.
>
> Tip: keep this email. If the password changes, you will receive the new one by email.
>
> WHY NOT? BE THE CHANGE.
> mindful7777

## 3. Im Buch

Im Buch (Vorwort und letztes Kapitel) einen kurzen Hinweis mit Link und QR-Code auf
`https://intelligentresponder-max.github.io/mindful7777/buch.html#bonus` drucken –
**nicht** das Passwort selbst. So läuft jeder Leser über die Anmeldung, und du kannst
das Passwort jederzeit wechseln, ohne dass gedruckte Exemplare veralten.

## 4. VIP-Inhalt bearbeiten

```bash
read -rs VIP_PASSWORT; export VIP_PASSWORT
```

```bash
node scripts/vip-tresor.mjs entschluesseln
```

Jetzt `vip/_quelle/inhalt.html` bearbeiten (zwei Blöcke: `data-lang="de"` und `data-lang="en"`,
Links relativ zu `vip/index.html`, z. B. `../stack-guide.html`). Dann:

```bash
node scripts/vip-tresor.mjs verschluesseln
```

Nur `vip/inhalt.enc.json` committen – `vip/_quelle/` bleibt lokal.

## 5. Passwort wechseln

```bash
read -rs VIP_PASSWORT_NEU; export VIP_PASSWORT_NEU
```

```bash
node scripts/vip-tresor.mjs neues-passwort
```

Danach `vip/inhalt.enc.json` committen und pushen, **dann** das neue Passwort in der
Kit-Automation eintragen und bestehenden Abonnenten per Broadcast schicken.
Wer noch in dieser Browsersitzung eingeloggt ist, sieht automatisch die Passwortabfrage.

## Grenzen (ehrlich)

- Ein **geteiltes** Passwort: Wer es weitergibt, gibt den Zugang weiter. Abhilfe ist der
  Passwortwechsel (Abschnitt 5). Einzelne Zugänge pro Leser bräuchten einen Server.
- Verschlüsselt ist nur, was in `vip/inhalt.enc.json` steht. Seiten, auf die der VIP-Inhalt
  verlinkt (z. B. `vip/gluecksrad.html`, `stack-guide.html`), sind über ihre Adresse weiter
  öffentlich erreichbar. Exklusives gehört deshalb direkt in `vip/_quelle/inhalt.html`.
- Das Passwort sollte lang und zufällig sein (Format `M7-XXXX-XXXX-XXXX`), weil die
  verschlüsselte Datei öffentlich ist und offline durchprobiert werden könnte.
