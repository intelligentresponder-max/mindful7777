/* ============================================================
   mindful7777 · Bild-Slots
   ------------------------------------------------------------
   Auf den Seiten stehen leere Platzhalter:
     <figure class="m7-bild" data-bild="ID" hidden ...></figure>
   Sie bleiben unsichtbar (kein kaputtes Bild, kein 404), bis das
   Bild fertig ist. Dann:
     1. Datei ablegen:  assets/images/ki/ID.webp   (oder .jpg / .png)
     2. ID unten in FERTIG eintragen, z. B.  'blog01-wellen': 'webp',
   Prompts, Alt-Texte und Formate: docs/bild-prompts.md
   Slots neu setzen/prüfen:        python3 scripts/bild_slots.py
   ============================================================ */
(function () {
  var FERTIG = {
    // 'blog01-wellen': 'webp',
  };

  var me = document.currentScript || document.querySelector('script[src*="bild-slots.js"]');
  var base = me ? me.src.replace(/assets\/bild-slots\.js.*$/, '') : '';
  var shown = 0;

  function run() {
    var figs = document.querySelectorAll('figure.m7-bild[data-bild]');
    for (var i = 0; i < figs.length; i++) {
      var f = figs[i], id = f.getAttribute('data-bild'), ext = FERTIG[id];
      if (!ext || f.querySelector('img')) continue;
      var holder = f.parentElement && f.parentElement.closest('[lang]');
      var en = ((holder && holder.getAttribute('lang')) || document.documentElement.lang || 'de').toLowerCase().indexOf('en') === 0;
      var r = (f.getAttribute('data-format') || '16:9').split(':');
      var img = new Image();
      img.alt = f.getAttribute(en ? 'data-alt-en' : 'data-alt-de') || f.getAttribute('data-alt-de') || '';
      img.width = 1600;
      img.height = Math.round(1600 * (+r[1] || 9) / (+r[0] || 16));
      img.loading = 'lazy';
      img.decoding = 'async';
      img.onerror = (function (fig) { return function () { fig.hidden = true; fig.style.display = 'none'; }; })(f);
      img.src = base + 'assets/images/ki/' + id + '.' + ext;
      f.appendChild(img);
      f.hidden = false;
      f.style.display = '';
      shown++;
    }
    if (shown && !document.getElementById('m7-bild-css')) {
      var s = document.createElement('style');
      s.id = 'm7-bild-css';
      s.textContent = '.m7-bild{margin:2rem 0;max-width:100%}' +
        '.m7-bild img{display:block;width:100%;height:auto;border:1px solid #D4A574}';
      document.head.appendChild(s);
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();
