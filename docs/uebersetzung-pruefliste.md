# Übersetzungs-Prüfliste FR · RU
Erzeugt 2026-12-01 aus dem Code. Bitte Spalte „Korrektur“ ausfüllen (oder „ok“) und
zurückgeben – die Änderungen werden dann an der genannten Stelle eingetragen.

**Hinweise für die Prüfung**
- Anrede: **du** (FR *tu*, RU *ты*) – sachlich, kurz, keine Esoterik.
- Verbotene Begriffe (auch sinngemäß): FR *énergie, guérison, vibration, univers, âme, spirituel, divin, lâcher prise*;
  RU *энергия, исцеление, вибрации, вселенная, душа, духовный, божественный, «отпусти»*.
- Fachbegriffe: RU *блуждающий нерв* (Vagus-Nerv), *классическое обусловливание (Павлов)*,
  *якорь*, *калибровка*, *ВСР (HRV)*, *протокол*, *Reset* bleibt als Markenwort.
- Markdown im Bot: `*fett*` und `_kursiv_` beibehalten.


## Telegram-Bot – RU
Datei: `tools/telegram-bot/worker.js → TEXT.ru`

| Schlüssel | Deutsch (Original) | RU (Entwurf) | Korrektur |
|---|---|---|---|
| `welcome` | Willkommen bei *mindful7777*.<br><br>Entspannung als Protokoll: Anker, Atmung und Vagus-Nerv – messbar, reproduzierbar, on demand.<br><br>Wohin möchtest du? | Добро пожаловать в *mindful7777*.<br><br>Расслабление как протокол: якорь, дыхание и блуждающий нерв — измеримо, воспроизводимо, по запросу.<br><br>Куда хочешь перейти? | |
| `book` | 📖 Das Buch | 📖 Книга | |
| `vip` | 🔑 VIP-Bereich für Leser | 🔑 VIP-раздел для читателей | |
| `blog` | 🧠 Blog | 🧠 Блог | |
| `session` | 🎧 Einzelsitzung | 🎧 Индивидуальная сессия | |
| `lang` | 🌐 Sprache | 🌐 Язык | |
| `note` |  | Сайт пока на немецком и английском языках — русская версия готовится. | |
| `disclaimer` | _Inhalte dienen der Entspannung und ersetzen keine medizinische Beratung._ | _Материалы предназначены для расслабления и не заменяют консультацию врача._ | |
| `choose` | Sprache wählen: | Выбери язык: | |

## „Thema vorschlagen“ – RU
Datei: `assets/thema-vorschlagen.js → T.ru`

| Schlüssel | Deutsch (Original) | RU (Entwurf) | Korrektur |
|---|---|---|---|
| `kicker` | Dein Input | Твой вклад | |
| `h` | Thema vorschlagen | Предложить тему | |
| `p` | Welche Frage soll der nächste Artikel beantworten? Schick uns dein Thema – die besten Vorschläge landen im Blog. | На какой вопрос должна ответить следующая статья? Пришли нам свою тему — лучшие предложения появятся в блоге. | |
| `thema` | Dein Thema | Твоя тема | |
| `themaPh` | z. B. Wie kalibriere ich meinen Anker nach einer Pause? | например: Как заново откалибровать якорь после перерыва? | |
| `email` | E-Mail-Adresse | Адрес эл. почты | |
| `emailPh` | name@beispiel.de | name@example.com | |
| `alter` | Alter | Возраст | |
| `alterPh` | z. B. 34 | 34 | |
| `consent` | Ich willige ein, dass mein Vorschlag mit E-Mail-Adresse und Alter per E-Mail an mindful7777 gesendet wird, damit ich eine Antwort bekommen kann. Details in der <a data-ds="1">Datenschutzerklärung</a>. | Я согласен(на), что моё предложение, адрес эл. почты и возраст будут отправлены mindful7777 по эл. почте, чтобы я мог(ла) получить ответ. Подробнее — в <a data-ds="1">политике конфиденциальности</a>. | |
| `hint` | Bitte keine Gesundheitsdaten oder persönlichen Krisen – dafür sind Beratungsstellen da. | Пожалуйста, не указывай данные о здоровье или личные кризисы — для этого есть службы помощи. | |
| `send` | Vorschlag senden | Отправить предложение | |
| `copy` | Text kopieren | Скопировать текст | |
| `tooYoung` | Themenvorschläge sind ab 18 Jahren möglich. Danke für dein Interesse! | Предлагать темы можно с 18 лет. Спасибо за интерес! | |
| `opened` | Dein E-Mail-Programm sollte sich jetzt öffnen. Falls nicht: „Text kopieren“ und an mindful7777@gmail.com senden. | Сейчас должна открыться почтовая программа. Если нет: «Скопировать текст» и отправить на mindful7777@gmail.com. | |
| `copied` | Kopiert. Bitte an mindful7777@gmail.com senden. | Скопировано. Пожалуйста, отправь на mindful7777@gmail.com. | |
| `to` | An | Кому | |
| `subject` | Themenvorschlag | Предложение темы | |
| `lThema` | Thema | Тема | |
| `lEmail` | E-Mail | Эл. почта | |
| `lAlter` | Alter | Возраст | |
| `lSeite` | Gelesen auf | Прочитано на | |

**Buch-Untertitel** (`assets/buch-config.js` → untertitel.ru): Устройся поудобнее — спокойствие за 90 секунд с помощью дыхания, якоря и блуждающего нерва  
Deutsch: Mach es dir ganz bequem – Ruhe in 90 Sekunden mit Atmung, Anker und Vagus-Nerv  
Korrektur: 

## Telegram-Bot – FR
Datei: `tools/telegram-bot/worker.js → TEXT.fr`

| Schlüssel | Deutsch (Original) | FR (Entwurf) | Korrektur |
|---|---|---|---|
| `welcome` | Willkommen bei *mindful7777*.<br><br>Entspannung als Protokoll: Anker, Atmung und Vagus-Nerv – messbar, reproduzierbar, on demand.<br><br>Wohin möchtest du? | Bienvenue chez *mindful7777*.<br><br>La relaxation comme protocole : ancre, respiration et nerf vague – mesurable, reproductible, à la demande.<br><br>Où veux-tu aller ? | |
| `book` | 📖 Das Buch | 📖 Le livre | |
| `vip` | 🔑 VIP-Bereich für Leser | 🔑 Espace VIP pour les lecteurs | |
| `blog` | 🧠 Blog | 🧠 Blog | |
| `session` | 🎧 Einzelsitzung | 🎧 Séance individuelle | |
| `lang` | 🌐 Sprache | 🌐 Langue | |
| `note` |  | Le site est pour l’instant en allemand et en anglais – la version française est en préparation. | |
| `disclaimer` | _Inhalte dienen der Entspannung und ersetzen keine medizinische Beratung._ | _Les contenus servent à la relaxation et ne remplacent pas un avis médical._ | |
| `choose` | Sprache wählen: | Choisis une langue : | |

## „Thema vorschlagen“ – FR
Datei: `assets/thema-vorschlagen.js → T.fr`

| Schlüssel | Deutsch (Original) | FR (Entwurf) | Korrektur |
|---|---|---|---|
| `kicker` | Dein Input | Ta contribution | |
| `h` | Thema vorschlagen | Proposer un sujet | |
| `p` | Welche Frage soll der nächste Artikel beantworten? Schick uns dein Thema – die besten Vorschläge landen im Blog. | Quelle question le prochain article doit-il traiter ? Envoie-nous ton sujet – les meilleures propositions arrivent sur le blog. | |
| `thema` | Dein Thema | Ton sujet | |
| `themaPh` | z. B. Wie kalibriere ich meinen Anker nach einer Pause? | p. ex. Comment recalibrer mon ancre après une pause ? | |
| `email` | E-Mail-Adresse | Adresse e-mail | |
| `emailPh` | name@beispiel.de | nom@exemple.fr | |
| `alter` | Alter | Âge | |
| `alterPh` | z. B. 34 | p. ex. 34 | |
| `consent` | Ich willige ein, dass mein Vorschlag mit E-Mail-Adresse und Alter per E-Mail an mindful7777 gesendet wird, damit ich eine Antwort bekommen kann. Details in der <a data-ds="1">Datenschutzerklärung</a>. | J’accepte que ma proposition, mon adresse e-mail et mon âge soient envoyés par e-mail à mindful7777 afin de recevoir une réponse. Détails dans la <a data-ds="1">politique de confidentialité</a>. | |
| `hint` | Bitte keine Gesundheitsdaten oder persönlichen Krisen – dafür sind Beratungsstellen da. | Merci de ne pas indiquer de données de santé ni de crises personnelles – des services d’écoute existent pour cela. | |
| `send` | Vorschlag senden | Envoyer la proposition | |
| `copy` | Text kopieren | Copier le texte | |
| `tooYoung` | Themenvorschläge sind ab 18 Jahren möglich. Danke für dein Interesse! | Les propositions de sujets sont possibles à partir de 18 ans. Merci de ton intérêt ! | |
| `opened` | Dein E-Mail-Programm sollte sich jetzt öffnen. Falls nicht: „Text kopieren“ und an mindful7777@gmail.com senden. | Ton application e-mail devrait s’ouvrir. Sinon : « Copier le texte » et l’envoyer à mindful7777@gmail.com. | |
| `copied` | Kopiert. Bitte an mindful7777@gmail.com senden. | Copié. Merci de l’envoyer à mindful7777@gmail.com. | |
| `to` | An | À | |
| `subject` | Themenvorschlag | Proposition de sujet | |
| `lThema` | Thema | Sujet | |
| `lEmail` | E-Mail | E-mail | |
| `lAlter` | Alter | Âge | |
| `lSeite` | Gelesen auf | Lu sur | |

**Buch-Untertitel** (`assets/buch-config.js` → untertitel.fr): Installe-toi confortablement – le calme en 90 secondes grâce à la respiration, une ancre et le nerf vague  
Deutsch: Mach es dir ganz bequem – Ruhe in 90 Sekunden mit Atmung, Anker und Vagus-Nerv  
Korrektur: 

**Amazon-Knopf** (`buch.html`, Objekt `AMZ`): RU „Открыть на Amazon“ / „Уже на Amazon“, FR „Voir sur Amazon“ / „Disponible sur Amazon“  
Korrektur: 

**Telegram-Befehlsmenü** (tools/telegram-bot/README.md, Schritt 6): RU „Открыть меню“, „Выбрать язык“ · FR „Ouvrir le menu“, „Choisir la langue“  
Korrektur: 

**Buch-Untertitel NEU (05.12.2026)** (`assets/buch-config.js`, Titel „Reset on Demand“): RU „Протокол гипноза для высокоэффективных людей – от бета к тета за 10 минут“ · FR „Le protocole d’hypnose pour les high performers – de bêta à thêta en 10 minutes“  
Deutsch: Das Hypnose-Protokoll für High-Performer – von Beta zu Theta in 10 Minuten  
Korrektur: 
