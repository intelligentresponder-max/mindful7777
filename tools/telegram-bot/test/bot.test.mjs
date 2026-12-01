// Aufruf (im Ordner tools/telegram-bot):  npm test
import { test, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import worker, { TEXT, links, pickLang, SITE } from '../worker.js';

const env = { TG_BOT_TOKEN: '123:TEST', TG_WEBHOOK_SECRET: 's3cret-value-1234567890' };
let calls;
beforeEach(() => {
  calls = [];
  globalThis.fetch = async (url, init) => { calls.push({ method: url.split('/').pop(), body: JSON.parse(init.body), url }); return new Response('{"ok":true}'); };
});
const post = (body, secret = env.TG_WEBHOOK_SECRET) => worker.fetch(new Request('https://bot.example/telegram', {
  method: 'POST', headers: { 'content-type': 'application/json', ...(secret ? { 'x-telegram-bot-api-secret-token': secret } : {}) }, body: JSON.stringify(body)
}), env);
const start = (code, text = '/start', type = 'private') => ({ update_id: 1, message: { message_id: 5, text, chat: { id: 42, type }, from: { id: 7, language_code: code } } });

test('ohne oder mit falschem Secret: 403, keine Telegram-Aufrufe', async () => {
  assert.equal((await post(start('de'), null)).status, 403);
  assert.equal((await post(start('de'), 'falsch')).status, 403);
  assert.equal(calls.length, 0);
});

test('/start auf Deutsch: Menü mit 5 Knöpfen und korrekten Links', async () => {
  const r = await post(start('de'));
  assert.equal(r.status, 200);
  assert.equal(calls.length, 1);
  const { method, body, url } = calls[0];
  assert.equal(method, 'sendMessage');
  assert.ok(url.includes('/bot123:TEST/'));
  assert.equal(body.chat_id, 42);
  assert.ok(body.text.startsWith('Willkommen'));
  const btns = body.reply_markup.inline_keyboard.flat();
  assert.equal(btns.length, 5);
  assert.equal(btns[0].url, SITE + 'buch.html?lang=de');
  assert.equal(btns[1].url, SITE + 'vip.html?lang=de#zugang');
  assert.equal(btns[3].url, SITE + 'blog/fernsitzungen.html');
  assert.equal(btns[4].callback_data, 'm:lang');
});

for (const [code, expect, site] of [['ru', 'Добро пожаловать', 'en'], ['fr-FR', 'Bienvenue', 'en'], ['en-GB', 'Welcome', 'en'], ['tr', 'Welcome', 'en'], [undefined, 'Welcome', 'en']]) {
  test(`Sprache ${code} → passender Text, Website-Links auf ${site}`, async () => {
    await post(start(code));
    const b = calls[0].body;
    assert.ok(b.text.startsWith(expect), b.text.slice(0, 30));
    assert.equal(b.reply_markup.inline_keyboard[0][0].url, `${SITE}buch.html?lang=${site}`);
  });
}

test('/sprache zeigt die Sprachauswahl mit 4 Sprachen', async () => {
  await post(start('de', '/sprache'));
  const data = calls[0].body.reply_markup.inline_keyboard.flat().map(b => b.callback_data);
  assert.deepEqual(data, ['l:de', 'l:en', 'l:fr', 'l:ru']);
});

test('Knopf "Sprache" → Auswahl, Knopf "l:ru" → Menü auf Russisch (Nachricht wird ersetzt)', async () => {
  const cq = data => ({ update_id: 2, callback_query: { id: 'q1', data, from: { id: 7, language_code: 'de' }, message: { message_id: 9, chat: { id: 42, type: 'private' } } } });
  await post(cq('m:lang'));
  assert.deepEqual(calls.map(c => c.method), ['answerCallbackQuery', 'editMessageText']);
  calls = [];
  await post(cq('l:ru'));
  assert.equal(calls[1].method, 'editMessageText');
  assert.equal(calls[1].body.message_id, 9);
  assert.ok(calls[1].body.text.startsWith('Добро пожаловать'));
});

test('Gruppen: normale Nachrichten werden ignoriert, /start@bot beantwortet', async () => {
  await post(start('de', 'hallo zusammen', 'group'));
  assert.equal(calls.length, 0);
  await post(start('de', '/start@mindful7777_bot', 'group'));
  assert.equal(calls[0].method, 'sendMessage');
});

test('kaputtes JSON → 400, Fehler bei Telegram → trotzdem 200 (kein Endlos-Retry)', async () => {
  const bad = await worker.fetch(new Request('https://bot.example/telegram', { method: 'POST', headers: { 'x-telegram-bot-api-secret-token': env.TG_WEBHOOK_SECRET }, body: '{' }), env);
  assert.equal(bad.status, 400);
  globalThis.fetch = async () => { throw new Error('netz weg'); };
  assert.equal((await post(start('de'))).status, 200);
});

test('Health-Check und unbekannte Pfade', async () => {
  assert.equal((await worker.fetch(new Request('https://bot.example/'), env)).status, 200);
  assert.equal((await worker.fetch(new Request('https://bot.example/x'), env)).status, 404);
});

test('alle Sprachen haben alle Texte; Markenregeln eingehalten', () => {
  const keys = Object.keys(TEXT.de);
  const verboten = /chakr|energie|energy|énergie|энерги|heilung|healing|guérison|исцел|schwingung|vibration|вибрац|universum|universe|univers|вселенн|manifest|манифест|seele|soul|âme|душ|spirituell|spiritual|spirituel|духовн|göttlich|divine|divin|божеств|lass los|let go|lâcher prise|отпусти/i;
  for (const [l, t] of Object.entries(TEXT)) {
    assert.deepEqual(Object.keys(t), keys, l);
    assert.ok(!verboten.test(Object.values(t).join(' ')), 'Markenwort in ' + l);
  }
  assert.equal(pickLang('ru-RU'), 'ru');
  assert.ok(links('ru').vip.endsWith('#zugang'));
});
