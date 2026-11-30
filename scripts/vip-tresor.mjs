#!/usr/bin/env node
/**
 * mindful7777 VIP-Tresor
 * ----------------------
 * Der VIP-Inhalt liegt im (öffentlichen) Repo nur verschlüsselt:
 *   vip/inhalt.enc.json   ← wird committet, ist ohne Passwort unlesbar
 *   vip/_quelle/          ← Klartext zum Bearbeiten, steht in .gitignore
 *
 * vip/index.html entschlüsselt im Browser mit demselben Verfahren
 * (PBKDF2-SHA256 → AES-GCM 256, Web Crypto). Das Passwort steht nirgends
 * im Code – nur in der Kit-Willkommensmail.
 *
 * Aufruf (Passwort über Umgebungsvariable, damit es nicht in der
 * Shell-History landet: vorher  read -rs VIP_PASSWORT; export VIP_PASSWORT):
 *
 *   node scripts/vip-tresor.mjs entschluesseln
 *        → schreibt vip/_quelle/inhalt.html (zum Bearbeiten)
 *   node scripts/vip-tresor.mjs verschluesseln
 *        → liest vip/_quelle/inhalt.html, schreibt vip/inhalt.enc.json
 *   node scripts/vip-tresor.mjs neues-passwort
 *        → wie verschluesseln, aber mit VIP_PASSWORT_NEU (Passwortwechsel);
 *          danach die Kit-Mail auf das neue Passwort umstellen
 *   node scripts/vip-tresor.mjs pruefen
 *        → testet nur, ob VIP_PASSWORT die Datei öffnet
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { webcrypto as crypto } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const ENC = join(ROOT, 'vip', 'inhalt.enc.json');
const SRC_DIR = join(ROOT, 'vip', '_quelle');
const SRC = join(SRC_DIR, 'inhalt.html');
// Muss mit vip/index.html übereinstimmen
const ITER = 310000;

const b64 = (u8) => Buffer.from(u8).toString('base64');
const unb64 = (s) => new Uint8Array(Buffer.from(s, 'base64'));

async function keyFrom(password, salt, iter) {
  const base = await crypto.subtle.importKey('raw', new TextEncoder().encode(password.normalize('NFC')), 'PBKDF2', false, ['deriveKey']);
  return crypto.subtle.deriveKey(
    { name: 'PBKDF2', hash: 'SHA-256', salt, iterations: iter },
    base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
}

async function encrypt(html, password) {
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const key = await keyFrom(password, salt, ITER);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(html)));
  return { v: 1, kdf: 'PBKDF2-SHA256', iter: ITER, salt: b64(salt), iv: b64(iv), ct: b64(ct), stand: new Date().toISOString().slice(0, 10) };
}

async function decrypt(box, password) {
  const key = await keyFrom(password, unb64(box.salt), box.iter);
  try {
    const pt = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unb64(box.iv) }, key, unb64(box.ct));
    return new TextDecoder().decode(pt);
  } catch {
    throw new Error('Falsches Passwort (oder Datei beschädigt).');
  }
}

function need(name) {
  const v = process.env[name];
  if (!v) { console.error(`Umgebungsvariable ${name} fehlt.  read -rs ${name}; export ${name}`); process.exit(2); }
  if (v.length < 12) { console.error(`${name} ist zu kurz (mind. 12 Zeichen).`); process.exit(2); }
  return v;
}

const cmd = process.argv[2];
try {
  if (cmd === 'entschluesseln' || cmd === 'pruefen') {
    const html = await decrypt(JSON.parse(readFileSync(ENC, 'utf8')), need('VIP_PASSWORT'));
    if (cmd === 'pruefen') { console.log(`OK – Passwort öffnet vip/inhalt.enc.json (${html.length} Zeichen).`); process.exit(0); }
    mkdirSync(SRC_DIR, { recursive: true });
    writeFileSync(SRC, html);
    console.log('Geschrieben: vip/_quelle/inhalt.html  (nicht committen – steht in .gitignore)');
  } else if (cmd === 'verschluesseln' || cmd === 'neues-passwort') {
    if (!existsSync(SRC)) { console.error('vip/_quelle/inhalt.html fehlt – zuerst "entschluesseln".'); process.exit(2); }
    const pw = need(cmd === 'neues-passwort' ? 'VIP_PASSWORT_NEU' : 'VIP_PASSWORT');
    // Beim normalen Verschlüsseln sicherstellen, dass das alte Passwort stimmt –
    // sonst sperrt ein Tippfehler alle Leser aus.
    if (cmd === 'verschluesseln' && existsSync(ENC)) await decrypt(JSON.parse(readFileSync(ENC, 'utf8')), pw);
    const box = await encrypt(readFileSync(SRC, 'utf8'), pw);
    writeFileSync(ENC, JSON.stringify(box, null, 1) + '\n');
    console.log(`Geschrieben: vip/inhalt.enc.json (${box.ct.length} Zeichen Chiffrat).`);
    if (cmd === 'neues-passwort') console.log('Jetzt das neue Passwort in die Kit-Willkommensmail eintragen.');
  } else {
    console.log('Befehle: entschluesseln | verschluesseln | neues-passwort | pruefen  (Details oben in der Datei)');
    process.exit(cmd ? 2 : 0);
  }
} catch (e) {
  console.error(e.message); process.exit(1);
}
