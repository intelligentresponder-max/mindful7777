/* ============================================================
   mindful7777 — "Thema vorschlagen" (Blog-Artikel)
   ------------------------------------------------------------
   Einbinden (Pfad je nach Ordnertiefe):
     <script src="../assets/thema-vorschlagen.js" defer></script>
   Fügt über dem Seiten-Footer einen kleinen Bereich ein:
   Thema + E-Mail + Alter (Pflicht, ab 18) + Einwilligung.
   Versand: Das E-Mail-Programm des Besuchers öffnet eine vorbereitete
   Mail an EMPFAENGER (kein Server, kein Drittanbieter). Zusätzlich gibt
   es "Text kopieren", falls kein Mailprogramm eingerichtet ist.
   Datenschutz: datenschutz.html, Abschnitt 4 ("Themenvorschläge").
   ============================================================ */
(function () {
  'use strict';
  var EMPFAENGER = 'mindful7777@gmail.com';
  var MINDESTALTER = 18;

  var T = {
    de: {
      kicker: 'Dein Input', h: 'Thema vorschlagen',
      p: 'Welche Frage soll der nächste Artikel beantworten? Schick uns dein Thema – die besten Vorschläge landen im Blog.',
      thema: 'Dein Thema', themaPh: 'z. B. Wie kalibriere ich meinen Anker nach einer Pause?',
      email: 'E-Mail-Adresse', emailPh: 'name@beispiel.de',
      alter: 'Alter', alterPh: 'z. B. 34',
      consent: 'Ich willige ein, dass mein Vorschlag mit E-Mail-Adresse und Alter per E-Mail an mindful7777 gesendet wird, damit ich eine Antwort bekommen kann. Details in der <a data-ds="1">Datenschutzerklärung</a>.',
      hint: 'Bitte keine Gesundheitsdaten oder persönlichen Krisen – dafür sind Beratungsstellen da.',
      send: 'Vorschlag senden', copy: 'Text kopieren',
      tooYoung: 'Themenvorschläge sind ab ' + MINDESTALTER + ' Jahren möglich. Danke für dein Interesse!',
      opened: 'Dein E-Mail-Programm sollte sich jetzt öffnen. Falls nicht: „Text kopieren“ und an ' + EMPFAENGER + ' senden.',
      copied: 'Kopiert. Bitte an ' + EMPFAENGER + ' senden.',
      to: 'An', subject: 'Themenvorschlag', lThema: 'Thema', lEmail: 'E-Mail', lAlter: 'Alter', lSeite: 'Gelesen auf'
    },
    en: {
      kicker: 'Your input', h: 'Suggest a topic',
      p: 'Which question should the next article answer? Send us your topic – the best suggestions make it into the blog.',
      thema: 'Your topic', themaPh: 'e.g. How do I recalibrate my anchor after a break?',
      email: 'Email address', emailPh: 'name@example.com',
      alter: 'Age', alterPh: 'e.g. 34',
      consent: 'I agree that my suggestion, email address and age are sent to mindful7777 by email so I can get a reply. Details in the <a data-ds="1">privacy policy</a>.',
      hint: 'Please no health data or personal crises – counselling services are there for that.',
      send: 'Send suggestion', copy: 'Copy text',
      tooYoung: 'Topic suggestions are open from age ' + MINDESTALTER + '. Thanks for your interest!',
      opened: 'Your email app should open now. If not: “Copy text” and send it to ' + EMPFAENGER + '.',
      copied: 'Copied. Please send it to ' + EMPFAENGER + '.',
      to: 'To', subject: 'Topic suggestion', lThema: 'Topic', lEmail: 'Email', lAlter: 'Age', lSeite: 'Read on'
    },
    fr: {
      kicker: 'Ta contribution', h: 'Proposer un sujet',
      p: 'Quelle question le prochain article doit-il traiter ? Envoie-nous ton sujet – les meilleures propositions arrivent sur le blog.',
      thema: 'Ton sujet', themaPh: 'p. ex. Comment recalibrer mon ancre après une pause ?',
      email: 'Adresse e-mail', emailPh: 'nom@exemple.fr',
      alter: 'Âge', alterPh: 'p. ex. 34',
      consent: 'J’accepte que ma proposition, mon adresse e-mail et mon âge soient envoyés par e-mail à mindful7777 afin de recevoir une réponse. Détails dans la <a data-ds="1">politique de confidentialité</a>.',
      hint: 'Merci de ne pas indiquer de données de santé ni de crises personnelles – des services d’écoute existent pour cela.',
      send: 'Envoyer la proposition', copy: 'Copier le texte',
      tooYoung: 'Les propositions de sujets sont possibles à partir de ' + MINDESTALTER + ' ans. Merci de ton intérêt !',
      opened: 'Ton application e-mail devrait s’ouvrir. Sinon : « Copier le texte » et l’envoyer à ' + EMPFAENGER + '.',
      copied: 'Copié. Merci de l’envoyer à ' + EMPFAENGER + '.',
      to: 'À', subject: 'Proposition de sujet', lThema: 'Sujet', lEmail: 'E-mail', lAlter: 'Âge', lSeite: 'Lu sur'
    },
    ru: {
      kicker: 'Твой вклад', h: 'Предложить тему',
      p: 'На какой вопрос должна ответить следующая статья? Пришли нам свою тему — лучшие предложения появятся в блоге.',
      thema: 'Твоя тема', themaPh: 'например: Как заново откалибровать якорь после перерыва?',
      email: 'Адрес эл. почты', emailPh: 'name@example.com',
      alter: 'Возраст', alterPh: '34',
      consent: 'Я согласен(на), что моё предложение, адрес эл. почты и возраст будут отправлены mindful7777 по эл. почте, чтобы я мог(ла) получить ответ. Подробнее — в <a data-ds="1">политике конфиденциальности</a>.',
      hint: 'Пожалуйста, не указывай данные о здоровье или личные кризисы — для этого есть службы помощи.',
      send: 'Отправить предложение', copy: 'Скопировать текст',
      tooYoung: 'Предлагать темы можно с ' + MINDESTALTER + ' лет. Спасибо за интерес!',
      opened: 'Сейчас должна открыться почтовая программа. Если нет: «Скопировать текст» и отправить на ' + EMPFAENGER + '.',
      copied: 'Скопировано. Пожалуйста, отправь на ' + EMPFAENGER + '.',
      to: 'Кому', subject: 'Предложение темы', lThema: 'Тема', lEmail: 'Эл. почта', lAlter: 'Возраст', lSeite: 'Прочитано на'
    }
  };

  // Pfad zur Datenschutzerklärung relativ zum Skript (funktioniert aus blog/ und funnel/)
  var me = document.currentScript;
  var root = me ? me.src.replace(/assets\/thema-vorschlagen\.js.*$/, '') : '';

  function lang() {
    // Jede Sprache mit eigenem Wörterbuch in T wird genutzt, sonst Deutsch.
    var l = (document.documentElement.getAttribute('lang') || 'de').slice(0, 2).toLowerCase();
    return T[l] ? l : 'de';
  }

  var CSS = '' +
    '.m7tv{box-sizing:border-box;max-width:760px;margin:48px auto;padding:28px clamp(18px,5vw,32px);background:#1B2845;color:#F7F4EE;' +
    'border:1px solid #D4A574;border-radius:16px;font-family:"DM Sans","Manrope",system-ui,-apple-system,"Segoe UI",sans-serif;line-height:1.55;text-align:left}' +
    '.m7tv *{box-sizing:border-box}' +
    '.m7tv-wrap{padding:0 16px}' +
    '.m7tv-k{font-family:"DM Mono","JetBrains Mono",ui-monospace,Menlo,monospace;font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:#D4A574;margin:0 0 6px}' +
    '.m7tv h2{font-family:"Playfair Display",Georgia,serif;font-size:1.6rem;line-height:1.2;margin:0 0 8px;color:#F7F4EE;font-weight:700;letter-spacing:0;text-transform:none}' +
    '.m7tv p{margin:0 0 16px;color:rgba(247,244,238,.8);font-size:.95rem}' +
    '.m7tv label{display:block;font-size:.82rem;margin:0 0 5px;color:#F7F4EE}' +
    '.m7tv input,.m7tv textarea{width:100%;font:inherit;font-size:.95rem;padding:11px 14px;border-radius:10px;border:1px solid rgba(247,244,238,.3);background:#F7F4EE;color:#1B2845;margin:0}' +
    '.m7tv textarea{min-height:80px;resize:vertical}' +
    '.m7tv input:focus,.m7tv textarea:focus{outline:2px solid #D4A574;outline-offset:1px}' +
    '.m7tv-row{display:grid;grid-template-columns:minmax(0,1fr) 110px;gap:12px;margin-top:12px}' +
    '@media(max-width:480px){.m7tv-row{grid-template-columns:minmax(0,1fr) 90px}}' +
    '.m7tv-consent{display:flex!important;gap:10px;align-items:flex-start;margin-top:14px!important;font-size:.8rem!important;color:rgba(247,244,238,.78)!important}' +
    '.m7tv-consent input{width:auto;margin-top:3px;accent-color:#D4A574}' +
    '.m7tv a{color:#D4A574}' +
    '.m7tv-hint{font-size:.78rem!important;color:rgba(247,244,238,.6)!important;margin:10px 0 0!important}' +
    '.m7tv-btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}' +
    '.m7tv button{font:inherit;font-weight:700;font-size:.9rem;cursor:pointer;border-radius:999px;padding:12px 24px;border:0;background:#D4A574;color:#1B2845}' +
    '.m7tv button.m7tv-ghost{background:transparent;color:#F7F4EE;box-shadow:inset 0 0 0 1px rgba(247,244,238,.45)}' +
    '.m7tv button:focus-visible{outline:2px solid #F7F4EE;outline-offset:2px}' +
    '.m7tv-msg{min-height:1.4em;margin:12px 0 0!important;font-size:.88rem!important;color:#D4A574!important}';

  function build() {
    if (document.querySelector('.m7tv')) return;
    var st = document.createElement('style');
    st.textContent = CSS;
    document.head.appendChild(st);

    var wrap = document.createElement('div');
    wrap.className = 'm7tv-wrap';
    wrap.innerHTML =
      '<section class="m7tv" aria-labelledby="m7tv-h">' +
      '<p class="m7tv-k" data-k="kicker"></p><h2 id="m7tv-h" data-k="h"></h2><p data-k="p"></p>' +
      '<form novalidate>' +
      '<label for="m7tv-thema" data-k="thema"></label><textarea id="m7tv-thema" required maxlength="600" data-ph="themaPh"></textarea>' +
      '<div class="m7tv-row">' +
      '<div><label for="m7tv-email" data-k="email"></label><input id="m7tv-email" type="email" required autocomplete="email" data-ph="emailPh"></div>' +
      '<div><label for="m7tv-alter" data-k="alter"></label><input id="m7tv-alter" type="number" required min="1" max="120" inputmode="numeric" data-ph="alterPh"></div>' +
      '</div>' +
      '<label class="m7tv-consent"><input type="checkbox" id="m7tv-ok" required> <span data-k="consent" data-html="1"></span></label>' +
      '<p class="m7tv-hint" data-k="hint"></p>' +
      '<div class="m7tv-btns"><button type="submit" data-k="send"></button><button type="button" class="m7tv-ghost" data-k="copy"></button></div>' +
      '<p class="m7tv-msg" role="status" aria-live="polite"></p>' +
      '</form></section>';

    var footer = document.querySelectorAll('footer');
    footer = footer[footer.length - 1];
    if (footer && footer.parentNode) footer.parentNode.insertBefore(wrap, footer);
    else document.body.appendChild(wrap);

    var form = wrap.querySelector('form');
    var msg = wrap.querySelector('.m7tv-msg');

    function label() {
      var t = T[lang()];
      var ds = root + (lang() === 'de' ? 'datenschutz.html' : 'datenschutz-en.html'); // FR/RU: bis eigene Fassungen existieren, EN
      wrap.querySelectorAll('[data-k]').forEach(function (el) {
        var v = t[el.getAttribute('data-k')];
        if (el.getAttribute('data-html')) el.innerHTML = v; else el.textContent = v;
      });
      wrap.querySelectorAll('a[data-ds]').forEach(function (a) { a.href = ds + '#themen'; });
      wrap.querySelectorAll('[data-ph]').forEach(function (el) { el.placeholder = t[el.getAttribute('data-ph')]; });
    }
    label();
    // Seiten mit Sprachumschalter ändern <html lang> – Beschriftung folgt
    new MutationObserver(label).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });

    function check() {
      var t = T[lang()];
      msg.textContent = '';
      if (!form.reportValidity()) return null;
      var alter = parseInt(wrap.querySelector('#m7tv-alter').value, 10);
      if (!(alter >= MINDESTALTER)) { msg.textContent = t.tooYoung; return null; }
      var thema = wrap.querySelector('#m7tv-thema').value.trim();
      var email = wrap.querySelector('#m7tv-email').value.trim();
      var seite = document.title + ' – ' + location.href.split('#')[0];
      return {
        subject: t.subject + ': ' + thema.slice(0, 60),
        body: t.lThema + ':\n' + thema + '\n\n' + t.lEmail + ': ' + email + '\n' + t.lAlter + ': ' + alter + '\n' + t.lSeite + ': ' + seite + '\n'
      };
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var m = check(); if (!m) return;
      location.href = 'mailto:' + EMPFAENGER + '?subject=' + encodeURIComponent(m.subject) + '&body=' + encodeURIComponent(m.body);
      msg.textContent = T[lang()].opened;
    });
    wrap.querySelector('.m7tv-ghost').addEventListener('click', function () {
      var m = check(); if (!m) return;
      var text = T[lang()].to + ': ' + EMPFAENGER + '\n' + m.subject + '\n\n' + m.body;
      var done = function () { msg.textContent = T[lang()].copied; };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { prompt('', text); });
      else { prompt('', text); }
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();
