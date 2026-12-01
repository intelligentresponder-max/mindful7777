/* ============================================================
   mindful7777 · Buch-CTA
   ------------------------------------------------------------
   Hängt eine Buch-Box ans Ende des Artikels (<article>, sonst <main>,
   sonst vor <footer>) und eine kurze Hinweiszeile nach dem ersten
   Drittel. Liest window.MINDFUL_BUCH aus assets/buch-config.js:
     amazonDe/amazonCom leer  → „Erscheint bald – vormerken + VIP-Bonus“ → buch.html#bonus
     amazonDe/amazonCom gefüllt → „Bei Amazon ansehen“ + Zweitlink VIP-Bonus
   Optionen am <script>-Tag:
     data-box="off"          keine Box/Zwischenzeile (nur Launch-Schalter, z. B. Startseite)
     data-variante="leseprobe" Hinweis „Leseprobe“ oben + Box „Weiter im Buch“ am Ende
   Launch-Schalter: Jeder Link mit data-buch-cta zeigt auf buch.html, solange kein
   Amazon-Link gesetzt ist, und danach direkt auf Amazon („Bei Amazon ansehen“).
   Einbinden (Reihenfolge wichtig):
     <script src="../assets/buch-config.js" defer></script>
     <script src="../assets/buch-cta.js" defer></script>
   ============================================================ */
(function () {
  var me = document.currentScript || document.querySelector('script[src*="buch-cta.js"]');
  var base = me ? me.src.replace(/assets\/buch-cta\.js.*$/, '') : '';
  var opt = { box: !(me && me.getAttribute('data-box') === 'off'), variante: (me && me.getAttribute('data-variante')) || '' };
  var file = (location.pathname.split('/').pop() || 'index.html').replace(/\?.*$/, '');

  // Ein Satz Nutzen je Artikel (DE/EN). Fehlt der Eintrag, gilt DEFAULT.
  var NUTZEN = {
    '01-theta-zustand.html': ['Im Buch: wie du den Wechsel von Beta zu Theta Schritt für Schritt trainierst – messbar über die HRV.', 'In the book: how to train the shift from beta to theta step by step – measurable via HRV.'],
    '02-beta-wellen-stress.html': ['Im Buch: die Protokolle, mit denen du abends aus dem Beta-Dauerlauf herauskommst.', 'In the book: the protocols that get you out of constant beta mode in the evening.'],
    '03-vagusnerv-atmung.html': ['Im Buch: 4-6-Atmung, Anker und Vagus-Nerv als komplettes, reproduzierbares Protokoll.', 'In the book: 4-6 breathing, anchors and the vagus nerve as one complete, reproducible protocol.'],
    '04-cortisol-stress.html': ['Im Buch: der Abend-Reset, der deinen Rhythmus wieder in Takt bringt.', 'In the book: the evening reset that gets your rhythm back on track.'],
    '05-klassische-konditionierung-anker.html': ['Im Buch: wie du deinen eigenen Anker in 14–21 Tagen konditionierst.', 'In the book: how to condition your own anchor in 14–21 days.'],
    '06-parasympathikus-regeneration.html': ['Im Buch: die Schritte, mit denen du bewusst in den Erholungsmodus umschaltest.', 'In the book: the steps to switch into recovery mode on purpose.'],
    '07-sock-anchor-protokoll.html': ['Das komplette Sock-Anchor-Protokoll mit Konditionierungsplan steht im Buch.', 'The complete Sock-Anchor protocol with its conditioning plan is in the book.'],
    '08-weisse-socke-modetrend.html': ['Im Buch: warum gerade die weiße Socke ein starker Anker ist – und wie du ihn aufbaust.', 'In the book: why the white sock makes a strong anchor – and how to build it.'],
    '09-trance-profil-onboarding.html': ['Im Buch: wie du dein Trance-Profil nutzt, um Sessions auf dich zuzuschneiden.', 'In the book: how to use your trance profile to tailor sessions to you.'],
    'blog-sock-anchor-induktion-de.html': ['Im Buch: das Protokoll hinter dieser Induktion – mit Plan für die ersten 21 Tage.', 'In the book: the protocol behind this induction – with a plan for the first 21 days.'],
    'blog-sock-anchor-induction-en.html': ['Im Buch: das Protokoll hinter dieser Induktion – mit Plan für die ersten 21 Tage.', 'In the book: the protocol behind this induction – with a plan for the first 21 days.'],
    'blog-remote-sessions-en.html': ['Im Buch: die Grundlagen, die jede Session wirksamer machen – vor Ort oder per Video.', 'In the book: the basics that make every session more effective – in person or by video.'],
    'fernsitzungen.html': ['Im Buch: die Grundlagen, die jede Session wirksamer machen – vor Ort oder per Video.', 'In the book: the basics that make every session more effective – in person or by video.'],
    'hypnose-sportler-de.html': ['Im Buch: Reset-Protokolle für Training, Wettkampf und Regeneration.', 'In the book: reset protocols for training, competition and recovery.'],
    'hypnose-sportler.html': ['Im Buch: Reset-Protokolle für Training, Wettkampf und Regeneration.', 'In the book: reset protocols for training, competition and recovery.'],
    'recovery-training-de.html': ['Im Buch: wie du Regeneration mit Atmung und Anker gezielt steuerst.', 'In the book: how to steer recovery on purpose with breathing and an anchor.'],
    'recovery-training.html': ['Im Buch: wie du Regeneration mit Atmung und Anker gezielt steuerst.', 'In the book: how to steer recovery on purpose with breathing and an anchor.'],
    'socken-anker-de.html': ['Das komplette Sock-Anchor-Protokoll mit Konditionierungsplan steht im Buch.', 'The complete Sock-Anchor protocol with its conditioning plan is in the book.'],
    'socken-anker.html': ['Das komplette Sock-Anchor-Protokoll mit Konditionierungsplan steht im Buch.', 'The complete Sock-Anchor protocol with its conditioning plan is in the book.'],
    'stress-reset-de.html': ['Im Buch: alle Reset-Techniken als Stack – vom 90-Sekunden- bis zum Abend-Protokoll.', 'In the book: every reset technique as a stack – from the 90-second to the evening protocol.'],
    'stress-reset.html': ['Im Buch: alle Reset-Techniken als Stack – vom 90-Sekunden- bis zum Abend-Protokoll.', 'In the book: every reset technique as a stack – from the 90-second to the evening protocol.'],
    'theta-wellen-de.html': ['Im Buch: wie du Theta gezielt ansteuerst und den Effekt über die HRV misst.', 'In the book: how to reach theta on purpose and measure the effect via HRV.'],
    'theta-wellen.html': ['Im Buch: wie du Theta gezielt ansteuerst und den Effekt über die HRV misst.', 'In the book: how to reach theta on purpose and measure the effect via HRV.'],
    'blog-was-ist-hypnose.html': ['Im Buch: wie du Hypnose-Techniken als messbares Protokoll im Alltag nutzt.', 'In the book: how to use hypnosis techniques as a measurable everyday protocol.'],
    'blog-was-ist-hypnose-en.html': ['Im Buch: wie du Hypnose-Techniken als messbares Protokoll im Alltag nutzt.', 'In the book: how to use hypnosis techniques as a measurable everyday protocol.'],
    'blog-selbsthypnose-lernen.html': ['Im Buch: Selbsthypnose als 90-Sekunden-Protokoll mit Anker – Schritt für Schritt.', 'In the book: self-hypnosis as a 90-second protocol with an anchor – step by step.'],
    'blog-selbsthypnose-lernen-en.html': ['Im Buch: Selbsthypnose als 90-Sekunden-Protokoll mit Anker – Schritt für Schritt.', 'In the book: self-hypnosis as a 90-second protocol with an anchor – step by step.'],
    'blog-erfolg-hypnose.html': ['Im Buch: die Protokolle für Fokus, Erholung und Leistung als ein System.', 'In the book: the protocols for focus, recovery and performance as one system.'],
    'blog-erfolg-hypnose-en.html': ['Im Buch: die Protokolle für Fokus, Erholung und Leistung als ein System.', 'In the book: the protocols for focus, recovery and performance as one system.'],
    'blog-besser-schlafen.html': ['Im Buch: das Abend-Protokoll, mit dem du schneller zur Ruhe kommst.', 'In the book: the evening protocol that helps you wind down faster.'],
    'blog-besser-schlafen-en.html': ['Im Buch: das Abend-Protokoll, mit dem du schneller zur Ruhe kommst.', 'In the book: the evening protocol that helps you wind down faster.']
  };
  var DEFAULT = ['Anker, Atmung und Vagus-Nerv als reproduzierbares Protokoll – alles in einem Buch.', 'Anchors, breathing and the vagus nerve as a reproducible protocol – all in one book.'];
  // Krisenthemen: zurückhaltende Box ohne Verkaufston, keine Zwischenzeile
  var LEISE = { '10-wenn-es-lange-schwer-ist.html': 1, '11-emotionale-flashbacks.html': 1 };

  var T = {
    de: { kicker: 'Das Buch', soon: 'Erscheint bald – vormerken + VIP-Bonus', amazon: 'Bei Amazon ansehen', bonus: 'VIP-Bonus für Leser',
          inline: 'Das komplette Protokoll steht im Buch', inlineLink: 'Zum Buch',
          leise: 'Wenn du später in Ruhe weiterlesen möchtest: Im Buch geht es um Werkzeuge zur Selbstregulation – Atmung, Anker, Vagus-Nerv. Es ersetzt keine Therapie.',
          leiseLink: 'Mehr zum Buch',
          probeTop: 'Leseprobe aus dem Buch', probeTopLink: 'Zum Buch', probeKicker: 'Weiter im Buch',
          probeText: 'Das war die Leseprobe. Das komplette Protokoll – mit Konditionierungsplan für die ersten 21 Tage und dem 7-Protokolle-Stack – steht im Buch.' },
    en: { kicker: 'The book', soon: 'Coming soon – pre-register + VIP bonus', amazon: 'View on Amazon', bonus: 'VIP bonus for readers',
          inline: 'The complete protocol is in the book', inlineLink: 'See the book',
          leise: 'If you want to read on later, at your own pace: the book covers tools for self-regulation – breathing, anchors, the vagus nerve. It does not replace therapy.',
          leiseLink: 'More about the book',
          probeTop: 'Sample from the book', probeTopLink: 'See the book', probeKicker: 'Continue in the book',
          probeText: 'That was the sample. The complete protocol – with a conditioning plan for the first 21 days and the 7-protocol stack – is in the book.' }
  };

  var CSS = '' +
    '.m7-buch{margin:3rem auto 2rem;max-width:760px;background:#1B2845;color:#F7F4EE;border:1px solid #D4A574;border-radius:14px;padding:24px;font-family:"DM Sans",system-ui,sans-serif;text-align:left;box-sizing:border-box}' +
    '.m7-buch *{box-sizing:border-box}' +
    'aside.m7-buch p.m7-buch-k{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#D4A574;margin:0 0 6px}' +
    'aside.m7-buch p.m7-buch-t{font-family:"Playfair Display",Georgia,serif;font-size:clamp(22px,3vw,28px);line-height:1.15;margin:0 0 8px;color:#F7F4EE}' +
    'aside.m7-buch p.m7-buch-p{font-size:16px;line-height:1.55;margin:0 0 16px;color:rgba(247,244,238,.85)}' +
    'aside.m7-buch .m7-buch-row{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center}' +
    'aside.m7-buch a.m7-buch-btn{display:inline-block;text-align:center;background:#D4A574;color:#1B2845;font-weight:700;font-size:15px;padding:13px 22px;border-radius:999px;text-decoration:none;min-height:44px}' +
    'aside.m7-buch a.m7-buch-btn:hover{background:#F7F4EE}' +
    'aside.m7-buch a.m7-buch-2{color:#D4A574;font-size:15px;text-decoration:underline;padding:10px 0}' +
    'aside.m7-buch--leise{background:transparent;color:inherit;border-color:rgba(127,127,127,.35)}' +
    'aside.m7-buch--leise p.m7-buch-p{color:inherit;opacity:.85;margin:0}' +
    'aside.m7-buch--leise a{color:inherit;text-decoration:underline}' +
    'aside.m7-buch--ares{background:#0b0b0b;border-color:#FF4D00;border-radius:0}' +
    'aside.m7-buch--ares p.m7-buch-k,aside.m7-buch--ares a.m7-buch-2{color:#FF4D00}' +
    'aside.m7-buch--ares a.m7-buch-btn{background:#FF4D00;color:#000;border-radius:0}' +
    '.m7-buch-inline{margin:1.5rem 0;padding:10px 14px;border-left:3px solid #D4A574;font-size:16px}' +
    '.m7-buch-probe{margin:0 auto 1.5rem;max-width:760px;padding:10px 16px;border:1px solid #D4A574;border-radius:999px;font-size:15px;text-align:center;background:rgba(212,165,116,.12)}' +
    '.m7-buch-probe a{color:inherit;font-weight:700;text-decoration:underline}' +
    '.m7-buch-inline a{color:inherit;font-weight:700;text-decoration:underline}';

  function lang() {
    if (document.body && document.body.classList.contains('en')) return 'en';
    var l = (document.documentElement.lang || 'de').toLowerCase();
    return l.indexOf('en') === 0 ? 'en' : 'de';
  }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function link(cls, txt, href, ext) { var a = el('a', cls, txt); a.href = href; if (ext) { a.target = '_blank'; a.rel = 'noopener'; } return a; }

  function container() {
    var arts = document.querySelectorAll('article');
    var hub = arts.length > 1; // Übersichtsseiten mit mehreren Artikel-Karten
    if (arts.length === 1) return { node: arts[0], mode: 'append', article: true };
    var main = document.querySelector('main');
    if (main && !hub) return { node: main, mode: 'append', article: true };
    var foot = document.querySelector('body > footer') || document.querySelector('footer');
    if (foot) return { node: foot, mode: 'before', article: !hub };
    return { node: document.body, mode: 'append', article: !hub };
  }

  function render() {
    var B = window.MINDFUL_BUCH || {};
    var L = lang(), t = T[L], buch = base + 'buch.html', bonus = buch + '#bonus';
    var amazon = L === 'en' ? (B.amazonCom || B.amazonDe) : (B.amazonDe || B.amazonCom);
    var titel = B.titel || 'Das mindful7777-Protokoll';
    var leise = !!LEISE[file], probe = opt.variante === 'leseprobe';
    var ares = !!getComputedStyle(document.documentElement).getPropertyValue('--orange').trim();

    // Launch-Schalter für markierte Buttons
    var sw = document.querySelectorAll('[data-buch-cta]');
    for (var k = 0; k < sw.length; k++) {
      var a0 = sw[k];
      if (!a0.hasAttribute('data-buch-href')) { a0.setAttribute('data-buch-href', a0.getAttribute('href')); a0.setAttribute('data-buch-text', a0.textContent); }
      if (amazon) {
        a0.href = amazon; a0.target = '_blank'; a0.rel = 'noopener';
        if (a0.textContent !== t.amazon) a0.textContent = t.amazon;
        // Seiten-Übersetzungen schreiben den Text bei jedem Sprachwechsel neu → Amazon-Text wiederherstellen
        if (!a0._m7obs && window.MutationObserver) {
          a0._m7obs = new MutationObserver((function (a) { return function () {
            var want = T[lang()].amazon; if (a.textContent !== want) a.textContent = want;
          }; })(a0));
          a0._m7obs.observe(a0, { childList: true, characterData: true, subtree: true });
        }
      }
    }
    if (!opt.box) return;

    var old = document.querySelectorAll('.m7-buch,.m7-buch-inline,.m7-buch-probe');
    for (var i = 0; i < old.length; i++) old[i].parentNode.removeChild(old[i]);

    var box = el('aside', 'm7-buch' + (leise ? ' m7-buch--leise' : '') + (ares && !leise ? ' m7-buch--ares' : ''));
    box.setAttribute('aria-label', t.kicker);
    if (leise) {
      var p0 = el('p', 'm7-buch-p', t.leise + ' ');
      p0.appendChild(link('', t.leiseLink, buch));
      box.appendChild(p0);
    } else {
      box.appendChild(el('p', 'm7-buch-k', probe ? t.probeKicker : t.kicker));
      box.appendChild(el('p', 'm7-buch-t', titel));
      box.appendChild(el('p', 'm7-buch-p', probe ? t.probeText : (NUTZEN[file] || DEFAULT)[L === 'en' ? 1 : 0]));
      var row = el('div', 'm7-buch-row');
      if (amazon) {
        row.appendChild(link('m7-buch-btn', t.amazon, amazon, true));
        row.appendChild(link('m7-buch-2', t.bonus, bonus));
      } else {
        row.appendChild(link('m7-buch-btn', t.soon, bonus));
      }
      box.appendChild(row);
    }

    var c = container();
    if (c.mode === 'before') c.node.parentNode.insertBefore(box, c.node);
    else c.node.appendChild(box);

    // Leseprobe: Hinweis direkt unter der ersten sichtbaren H1
    if (probe) {
      var hs = document.querySelectorAll('h1'), h = null;
      for (var q = 0; q < hs.length; q++) if (hs[q].offsetParent !== null) { h = hs[q]; break; }
      if (h) {
        var top = el('p', 'm7-buch-probe', t.probeTop + ' „' + titel + '“ · ');
        top.appendChild(link('', t.probeTopLink, buch));
        h.parentNode.insertBefore(top, h.nextSibling);
      }
      return;
    }

    // Zwischenzeile nach dem ersten Drittel (nur in echten Artikeln, nicht bei Krisenthemen)
    if (c.article && !leise) {
      var ps = [], all = document.body.querySelectorAll('p');
      for (var j = 0; j < all.length; j++) {
        var pj = all[j];
        if (pj.closest('.m7-buch,aside,nav,header,footer,figure,blockquote,li,table,form,.hero') || pj.textContent.trim().length < 60) continue;
        if (pj.offsetParent === null) continue; // ausgeblendete Sprachblöcke überspringen
        ps.push(pj);
      }
      if (ps.length >= 4) {
        var at = ps[Math.floor(ps.length / 3)];
        var line = el('p', 'm7-buch-inline', t.inline + ' → ');
        line.appendChild(link('', t.inlineLink, buch));
        at.parentNode.insertBefore(line, at.nextSibling);
      }
    }
  }

  function start() {
    if (!document.getElementById('m7-buch-css')) {
      var s = document.createElement('style'); s.id = 'm7-buch-css'; s.textContent = CSS; document.head.appendChild(s);
    }
    render();
    // Sprachumschalter: bei Wechsel von <html lang> neu aufbauen
    if (window.MutationObserver) {
      var last = lang();
      new MutationObserver(function () { if (lang() !== last) { last = lang(); render(); } })
        .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
      new MutationObserver(function () { if (lang() !== last) { last = lang(); render(); } })
        .observe(document.body, { attributes: true, attributeFilter: ['class'] });
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
