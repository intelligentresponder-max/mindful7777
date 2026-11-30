/* ============================================================
   mindful7777 — BUCH-KONFIGURATION (einzige Stelle zum Pflegen)
   ------------------------------------------------------------
   Sobald das Buch auf Amazon ist: amazonDe / amazonCom eintragen.
   Leer = Buttons zeigen „Erscheint bald“ und führen zur Vormerkung.
   Eingebunden in: buch.html, vip/index.html
   ============================================================ */
window.MINDFUL_BUCH = {
  // Arbeitstitel – durch den endgültigen Titel ersetzen
  titel:      'Das mindful7777-Protokoll',
  untertitel: { de: 'Reset on demand: Anker, Atmung und Vagus-Nerv – messbar und reproduzierbar.',
                en: 'Reset on demand: anchors, breathing and the vagus nerve – measurable and reproducible.' },

  // Amazon-Produktlinks (z. B. https://www.amazon.de/dp/XXXXXXXXXX) – noch leer
  amazonDe:  '',
  amazonCom: '',

  // Kit-Formular für den Leser-Bonus (Anmeldung → Double-Opt-in → Mail mit VIP-Passwort).
  // 9493952 = bestehendes Kit-Formular „Get my free book now“. Anleitung: docs/kit-vip-einrichtung.md
  kitFormId: '9493952'
};
