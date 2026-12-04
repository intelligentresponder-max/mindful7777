/* ============================================================
   mindful7777 — BUCH-KONFIGURATION (einzige Stelle zum Pflegen)
   ------------------------------------------------------------
   Sobald das Buch auf Amazon ist: amazonDe / amazonCom eintragen.
   Leer = Buttons zeigen „Erscheint bald“ und führen zur Vormerkung.
   Eingebunden in: buch.html, vip/index.html, alle Blogartikel (assets/buch-cta.js),
   index.html, onboarding/, funnel/onboarding.html, Leseproben.
   Am Erscheinungstag NUR diese Datei ändern: amazonDe/amazonCom (+ asin, isbn).
   Leere Felder/Listen = der zugehörige Abschnitt bleibt unsichtbar.
   ============================================================ */
window.MINDFUL_BUCH = {
  // Arbeitstitel – durch den endgültigen Titel ersetzen
  titel:      'Das mindful7777-Protokoll',
  untertitel: { de: 'Mach es dir ganz bequem – Ruhe in 90 Sekunden mit Atmung, Anker und Vagus-Nerv',
                en: 'Make yourself comfortable – calm in 90 seconds with breathing, an anchor and the vagus nerve',
                fr: 'Installe-toi confortablement – le calme en 90 secondes grâce à la respiration, une ancre et le nerf vague',
                ru: 'Устройся поудобнее — спокойствие за 90 секунд с помощью дыхания, якоря и блуждающего нерва' },

  // Amazon-Produktlinks (z. B. https://www.amazon.de/dp/XXXXXXXXXX) – noch leer
  amazonDe:  '',
  amazonCom: '',
  amazonFr:  '',   // für die französische Fassung der Website (siehe docs/mehrsprachigkeit.md)
  // Russisch: Amazon hat keinen russischen Shop – RU-Fassung nutzt amazonCom (oder hier einen anderen Shop eintragen)
  amazonRu:  '',

  // Kennungen für Suchmaschinen (JSON-LD auf buch.html) – leer lassen, bis bekannt
  isbn: '',
  asin: '',

  // Cover-Bild (Pfad relativ zur Website, z. B. 'assets/images/ki/buch-cover.webp', ID buch-cover in assets/bilder.json).
  // Leer = Titelkarte og-buch.jpg. Wird als "image" ins Book-JSON-LD auf buch.html übernommen.
  cover: '',

  // Inhaltsverzeichnis für „Blick ins Buch“ – z. B. ['Kapitel 1: Der Anker', …]
  // oder zweisprachig: [{ de: 'Kapitel 1: Der Anker', en: 'Chapter 1: The anchor' }, …]
  // icon = Name aus assets/icons/vokabular.json (Datei assets/icons/<icon>.svg). Quelle: docs/buch/gliederung.md
  kapitel: [
    { icon: 'brain',              de: 'Kein Zufall: Ruhe als Reflex', en: 'Not luck: calm as a reflex' },
    { icon: 'audio-waveform',     de: 'Beta, Alpha, Theta: Was dein Gehirn beim Umschalten tut', en: 'Beta, alpha, theta: what your brain does when it shifts' },
    { icon: 'activity',           de: 'Der Vagus-Nerv: dein eingebauter Ruhe-Schalter', en: 'The vagus nerve: your built-in calm switch' },
    { icon: 'heart-pulse',        de: 'Messbar machen: Ruhepuls, HRV und dein Ausgangswert', en: 'Make it measurable: resting pulse, HRV and your baseline' },
    { icon: 'bell-ring',          de: 'Vom Reiz zum Reset: Konditionierung für dich', en: 'From stimulus to reset: conditioning for you' },
    { icon: 'timer',              de: 'Das Sock-Anchor-Protokoll: 90 Sekunden, Schritt für Schritt', en: 'The Sock-Anchor protocol: 90 seconds, step by step' },
    { icon: 'notebook-pen',       de: '21 Tage Konditionierung – und was tun, wenn es hakt', en: '21 days of conditioning – and what to do when it sticks' },
    { icon: 'layers-3',           de: 'Der 7-Protokolle-Stack und deine Kalibrierung', en: 'The 7-protocol stack and your calibration' },
    { icon: 'target',             de: 'Fokus und Stress: Morgen-Stack, Präsenz-Reset, Atem-Protokoll, Input-Fenster', en: 'Focus and stress: morning stack, presence reset, breath protocol, input windows' },
    { icon: 'moon',               de: 'Erholung: Bewegungs-Reset und Schlaf-Anker', en: 'Recovery: movement reset and sleep anchor' },
    { icon: 'clipboard-list',     de: 'Rahmen vor Technik: Pre-Talk, Set-Up, Induktion', en: 'Frame before technique: pre-talk, set-up, induction' },
    { icon: 'dumbbell',           de: 'Im Sport, im Alltag, fürs Leben', en: 'In sport, in everyday life, for life' }
  ],

  // NUR echte Amazon-Rezensionen mit Quelle, z. B.
  // { text: '…', name: 'Vorname', quelle: 'Amazon.de', url: 'https://www.amazon.de/gp/customer-reviews/…' }
  rezensionen: [],

  // Über den Autor – nur Fakten, die André bestätigt hat. Leer = Abschnitt unsichtbar.
  autor: { name: 'André Schwarz', bio: { de: 'André Schwarz lebt in Frankfurt am Main und arbeitet als Texter und Ghostwriter. Mit mindful7777 entwickelt er Protokolle, die Ruhe messbar und trainierbar machen.', en: 'André Schwarz lives in Frankfurt am Main and works as a copywriter and ghostwriter. With mindful7777 he develops protocols that make calm measurable and trainable.' } },

  // Kit-Formular für den Leser-Bonus (Anmeldung → Double-Opt-in → Mail mit VIP-Passwort).
  // 9493952 = bestehendes Kit-Formular „Get my free book now“. Anleitung: docs/kit-vip-einrichtung.md
  kitFormId: '9493952',

  // Telegram-Bot: Benutzername ohne @ (z. B. 'mindful7777_bot'). Leer = Link auf der Website ausgeblendet.
  // Einrichtung: tools/telegram-bot/README.md
  telegramBot: ''
};
