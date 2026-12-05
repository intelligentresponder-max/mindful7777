/* mindful7777 · Link zu Studio Stillpunkt (Sitzungen vor Ort in Frankfurt)
   Elemente mit data-studio bleiben unsichtbar, bis in assets/buch-config.js studio.url gesetzt ist. */
(function () {
  function run() {
    var B = window.MINDFUL_BUCH || {}, st = B.studio || {};
    if (!/^https:\/\/[^\s"'<>]+$/.test(st.url || '')) return;
    var els = document.querySelectorAll('[data-studio]');
    for (var i = 0; i < els.length; i++) {
      var a = els[i].querySelector('[data-studio-link]');
      if (a) { a.href = st.url; if (st.name) a.textContent = st.name; }
      els[i].hidden = false;
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();
