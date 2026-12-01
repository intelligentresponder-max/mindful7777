/**
 * mindful7777 Telegram-Bot — Cloudflare Worker
 * ------------------------------------------------------------
 * /start (auch /menu, /hilfe, jede andere Nachricht) → Willkommensmenü mit
 * Link-Knöpfen: Buch · VIP-Leser-Bonus · Blog · Einzelsitzung · Sprache.
 * Sprache: aus Telegram (language_code) – DE/EN/FR/RU, sonst EN; wechselbar per Knopf.
 *
 * Datensparsam: speichert NICHTS, loggt keine Nachrichten. Jede Anfrage wird
 * beantwortet und vergessen.
 *
 * Secrets (wrangler secret put …):
 *   TG_BOT_TOKEN       Token von @BotFather
 *   TG_WEBHOOK_SECRET  frei gewählter Zufallswert; Telegram schickt ihn bei
 *                      jedem Aufruf im Header X-Telegram-Bot-Api-Secret-Token mit
 * Anleitung: tools/telegram-bot/README.md
 *
 * Texte FR/RU: Entwurf – Korrektur durch Muttersprachler siehe
 * docs/uebersetzung-pruefliste.md
 */

export const SITE = 'https://intelligentresponder-max.github.io/mindful7777/';

// Website-Sprache je Bot-Sprache: Die Seite gibt es bisher auf DE/EN.
const SITE_LANG = { de: 'de', en: 'en', fr: 'en', ru: 'en' };

export const TEXT = {
  de: {
    welcome: 'Willkommen bei *mindful7777*.\n\nEntspannung als Protokoll: Anker, Atmung und Vagus-Nerv – messbar, reproduzierbar, on demand.\n\nWohin möchtest du?',
    book: '📖 Das Buch', vip: '🔑 VIP-Bereich für Leser', blog: '🧠 Blog', session: '🎧 Einzelsitzung', lang: '🌐 Sprache',
    note: '',
    disclaimer: '_Inhalte dienen der Entspannung und ersetzen keine medizinische Beratung._',
    choose: 'Sprache wählen:'
  },
  en: {
    welcome: 'Welcome to *mindful7777*.\n\nRelaxation as a protocol: anchor, breathing and the vagus nerve – measurable, reproducible, on demand.\n\nWhere would you like to go?',
    book: '📖 The book', vip: '🔑 VIP area for readers', blog: '🧠 Blog', session: '🎧 1:1 session', lang: '🌐 Language',
    note: '',
    disclaimer: '_Content is for relaxation and is not a substitute for medical advice._',
    choose: 'Choose a language:'
  },
  fr: {
    welcome: 'Bienvenue chez *mindful7777*.\n\nLa relaxation comme protocole : ancre, respiration et nerf vague – mesurable, reproductible, à la demande.\n\nOù veux-tu aller ?',
    book: '📖 Le livre', vip: '🔑 Espace VIP pour les lecteurs', blog: '🧠 Blog', session: '🎧 Séance individuelle', lang: '🌐 Langue',
    note: 'Le site est pour l’instant en allemand et en anglais – la version française est en préparation.',
    disclaimer: '_Les contenus servent à la relaxation et ne remplacent pas un avis médical._',
    choose: 'Choisis une langue :'
  },
  ru: {
    welcome: 'Добро пожаловать в *mindful7777*.\n\nРасслабление как протокол: якорь, дыхание и блуждающий нерв — измеримо, воспроизводимо, по запросу.\n\nКуда хочешь перейти?',
    book: '📖 Книга', vip: '🔑 VIP-раздел для читателей', blog: '🧠 Блог', session: '🎧 Индивидуальная сессия', lang: '🌐 Язык',
    note: 'Сайт пока на немецком и английском языках — русская версия готовится.',
    disclaimer: '_Материалы предназначены для расслабления и не заменяют консультацию врача._',
    choose: 'Выбери язык:'
  }
};
const LANG_NAMES = [['de', '🇩🇪 Deutsch'], ['en', '🇬🇧 English'], ['fr', '🇫🇷 Français'], ['ru', 'Русский']];

export function pickLang(code) {
  const l = String(code || '').slice(0, 2).toLowerCase();
  return TEXT[l] ? l : 'en';
}

export function links(lang) {
  const s = SITE_LANG[lang] || 'en';
  return {
    book: `${SITE}buch.html?lang=${s}`,
    vip: `${SITE}vip.html?lang=${s}#zugang`,
    blog: `${SITE}index.html?lang=${s}#blog`,
    session: s === 'de' ? `${SITE}blog/fernsitzungen.html` : `${SITE}blog/blog-remote-sessions-en.html`
  };
}

export function menu(lang) {
  const t = TEXT[lang], u = links(lang);
  const text = [t.welcome, t.note, t.disclaimer, 'WHY NOT? BE THE CHANGE.'].filter(Boolean).join('\n\n');
  return {
    text,
    parse_mode: 'Markdown',
    disable_web_page_preview: true,
    reply_markup: { inline_keyboard: [
      [{ text: t.book, url: u.book }],
      [{ text: t.vip, url: u.vip }],
      [{ text: t.blog, url: u.blog }, { text: t.session, url: u.session }],
      [{ text: t.lang, callback_data: 'm:lang' }]
    ] }
  };
}

export function langPicker(lang) {
  return {
    text: LANG_NAMES.map(([l]) => TEXT[l].choose).filter((v, i, a) => a.indexOf(v) === i).join(' / '),
    reply_markup: { inline_keyboard: [
      LANG_NAMES.slice(0, 2).map(([l, n]) => ({ text: n, callback_data: 'l:' + l })),
      LANG_NAMES.slice(2).map(([l, n]) => ({ text: n, callback_data: 'l:' + l }))
    ] }
  };
}

function safeEqual(a, b) {
  a = String(a || ''); b = String(b || '');
  if (!a || a.length !== b.length) return false;
  let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

async function tg(env, method, payload) {
  const r = await fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
    method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(payload)
  });
  return r.ok;
}

export async function handleUpdate(update, env) {
  if (update.message && update.message.chat) {
    const m = update.message;
    // Nur Privatchats; in Gruppen nur, wenn der Bot per Befehl angesprochen wird
    const isCmd = typeof m.text === 'string' && m.text.startsWith('/');
    if (m.chat.type !== 'private' && !isCmd) return null;
    const cmd = isCmd ? m.text.split(/[\s@]/)[0].toLowerCase() : '';
    const lang = pickLang(m.from && m.from.language_code);
    if (cmd === '/sprache' || cmd === '/language' || cmd === '/lang') {
      return tg(env, 'sendMessage', { chat_id: m.chat.id, ...langPicker(lang) });
    }
    return tg(env, 'sendMessage', { chat_id: m.chat.id, ...menu(lang) });
  }
  if (update.callback_query) {
    const q = update.callback_query, data = String(q.data || '');
    const msg = q.message;
    await tg(env, 'answerCallbackQuery', { callback_query_id: q.id });
    if (!msg) return null;
    const target = { chat_id: msg.chat.id, message_id: msg.message_id };
    if (data === 'm:lang') return tg(env, 'editMessageText', { ...target, ...langPicker(pickLang(q.from && q.from.language_code)) });
    if (data.startsWith('l:')) return tg(env, 'editMessageText', { ...target, ...menu(pickLang(data.slice(2))) });
  }
  return null;
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === 'GET' && (url.pathname === '/' || url.pathname === '/health')) {
      return new Response('ok', { headers: { 'content-type': 'text/plain' } });
    }
    if (req.method !== 'POST' || url.pathname !== '/telegram') return new Response('not found', { status: 404 });
    if (!env.TG_WEBHOOK_SECRET || !safeEqual(req.headers.get('x-telegram-bot-api-secret-token'), env.TG_WEBHOOK_SECRET)) {
      return new Response('forbidden', { status: 403 });
    }
    let update;
    try { update = await req.json(); } catch { return new Response('bad request', { status: 400 }); }
    try { await handleUpdate(update, env); } catch { /* bewusst still: Telegram würde sonst endlos wiederholen */ }
    return new Response('ok');
  }
};
