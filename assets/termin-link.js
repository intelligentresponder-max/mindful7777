/* mindful7777 · Termin buchen + online bezahlen (Fernsitzung)
   Elemente mit data-termin bleiben unsichtbar, bis in assets/buch-config.js buchung.fernsitzung gesetzt ist
   (Buchungslink, z. B. Cal.com mit Stripe: Termin wählen und direkt bezahlen). Preise stehen nur auf der Buchungsseite. */
(function () {
  function run() {
    var B = window.MINDFUL_BUCH || {}, bu = B.buchung || {};
    if (!/^https:\/\/[^\s"'<>]+$/.test(bu.fernsitzung || '')) return;
    var els = document.querySelectorAll('[data-termin]');
    for (var i = 0; i < els.length; i++) {
      var a = els[i].querySelector('[data-termin-link]');
      if (a) { a.href = bu.fernsitzung; a.target = '_blank'; a.rel = 'noopener'; }
      els[i].hidden = false;
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();
