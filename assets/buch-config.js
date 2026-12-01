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
                en: 'Make yourself comfortable – calm in 90 seconds with breathing, an anchor and the vagus nerve' },

  // Amazon-Produktlinks (z. B. https://www.amazon.de/dp/XXXXXXXXXX) – noch leer
  amazonDe:  '',
  amazonCom: '',

  // Kennungen für Suchmaschinen (JSON-LD auf buch.html) – leer lassen, bis bekannt
  isbn: '',
  asin: '',

  // Inhaltsverzeichnis für „Blick ins Buch“ – z. B. ['Kapitel 1: Der Anker', …]
  // oder zweisprachig: [{ de: 'Kapitel 1: Der Anker', en: 'Chapter 1: The anchor' }, …]
  kapitel: [],

  // NUR echte Amazon-Rezensionen mit Quelle, z. B.
  // { text: '…', name: 'Vorname', quelle: 'Amazon.de', url: 'https://www.amazon.de/gp/customer-reviews/…' }
  rezensionen: [],

  // Über den Autor – nur Fakten, die André bestätigt hat. Leer = Abschnitt unsichtbar.
  autor: { name: 'André Schwarz', bio: { de: '', en: '' } },

  // Kit-Formular für den Leser-Bonus (Anmeldung → Double-Opt-in → Mail mit VIP-Passwort).
  // 9493952 = bestehendes Kit-Formular „Get my free book now“. Anleitung: docs/kit-vip-einrichtung.md
  kitFormId: '9493952'
};
