#!/usr/bin/env python3
"""mindful7777 · Bild-Slots

Eine Quelle für alle geplanten Bilder (KI-generiert oder selbst erstellt).

    python3 scripts/bild_slots.py          # Slots in die Seiten setzen + docs/bild-prompts.md schreiben
    python3 scripts/bild_slots.py --check  # nur prüfen, nichts schreiben

Jeder Slot wird als leeres, unsichtbares <figure class="m7-bild" data-bild="ID">
vor (oder nach) der Zeile eingesetzt, die den Suchtext enthält. assets/bild-slots.js
blendet ihn erst ein, wenn das Bild unter assets/images/ki/ID.<ext> liegt und die ID
dort in FERTIG eingetragen ist. Erneutes Ausführen ist idempotent.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STYLE = {
    'm7': ('Style: premium editorial, calm and precise, soft directional light, deep midnight blue (#1B2845) '
           'and warm gold (#D4A574) tones with off-white beige (#F7F4EE) highlights, shallow depth of field, '
           'generous negative space, no text, no logos.'),
    'ares': ('Style: high-contrast sports editorial, near-black background (#030303), accent colours signal '
             'orange (#FF4D00) and ice blue (#7EE8FA), subtle film grain, cinematic, no text, no logos.'),
    'diagramm': ('Style: flat minimal vector infographic, thin gold (#D4A574) lines on midnight blue (#1B2845), '
                 'beige (#F7F4EE) accents, lots of negative space, scientific and precise.'),
}
NEGATIVE = ('mystical, spiritual, chakra, aura, glowing energy, cosmic, galaxy, lotus, candles, incense, crystals, '
            'light beams, halo, text, watermark, logo, distorted hands, extra fingers')

FORMATE = {'16:9': '1600 × 900', '4:3': '1600 × 1200', '3:2': '1500 × 1000', '1:1': '1200 × 1200'}

# id, typ, style, format, alt_de, alt_en, prompt (EN, für KI), hinweis (DE, für Selbst-Erstellung),
# platz: Liste von (Datei, Suchtext, 'before'|'after'|'inline_after')
#   before/after = eigene Zeile vor/nach der Trefferzeile, inline_after = direkt hinter der Überschrift
SLOTS = [
    # ---------------- Blog: Grundlagen (01–09) ----------------
    dict(id='blog01-wellen', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Eine Linie geht von schnellen, zackigen Beta-Wellen in langsame, ruhige Theta-Wellen über',
         alt_en='A line shifting from fast, jagged beta waves into slow, calm theta waves',
         prompt='A single continuous line drawn left to right like a lab EEG monitor: dense jagged high-frequency waves gradually transform into slow, wide, smooth waves; faint beige measurement grid in the background.',
         hinweis='Beta → Theta als eine durchgehende Kurve. Optional dezente Achsen-Labels „Beta 13–30 Hz“ und „Theta 4–8 Hz“ selbst ergänzen.',
         platz=[('blog/01-theta-zustand.html', 'class="lead"', 'after')]),
    dict(id='blog01-praxis', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Person liegt abends mit geschlossenen Augen auf dem Sofa, weiße Socken, Smartwatch am Handgelenk',
         alt_en='Person lying on a sofa in the evening, eyes closed, white socks, smartwatch on the wrist',
         prompt='Editorial photo of an adult lying relaxed on a dark blue sofa in a dim living room at dusk, eyes closed, face partly turned away, wearing plain white crew socks, a smartwatch on the wrist, warm gold lamp light from the side.',
         hinweis='Ruhe on demand im Alltag – kein Studio, echtes Wohnzimmer. Gesicht nicht frontal.',
         platz=[('blog/01-theta-zustand.html', 'Wie du Theta bewusst', 'before')]),
    dict(id='blog02-abend', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Schreibtisch spät abends: offener Laptop, Handy mit Benachrichtigungen, kalter Kaffee',
         alt_en='Desk late at night: open laptop, phone full of notifications, cold coffee',
         prompt='Top-down editorial photo of a cluttered desk late at night: open laptop with cold blue screen light, smartphone lighting up with notifications, half-empty coffee cup, a wristwatch showing 23:40, one warm gold desk lamp.',
         hinweis='Symbol für „Kopf schaltet nicht ab“: Beta im Dauerlauf.',
         platz=[('blog/02-beta-wellen-stress.html', 'class="lead"', 'after')]),
    dict(id='blog02-ausweg', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Hand klappt am Abend einen Laptop zu, warmes Licht',
         alt_en='A hand closing a laptop lid in the evening, warm light',
         prompt='Close-up editorial photo of a hand gently closing a laptop lid on a wooden desk, evening, warm gold lamp light, calm mood, shallow depth of field.',
         hinweis='Der bewusste Wechsel aus dem Beta-Modus.',
         platz=[('blog/02-beta-wellen-stress.html', 'Der Weg hinaus', 'before')]),
    dict(id='blog03-vagus', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Schematischer Verlauf des Vagusnervs vom Gehirn zu Herz, Lunge und Darm',
         alt_en='Schematic path of the vagus nerve from the brain to heart, lungs and gut',
         prompt='Minimal anatomical line illustration of a human torso silhouette in side view, one fine gold line tracing the vagus nerve from the brainstem down to the heart, lungs and gut, small dots at each organ.',
         hinweis='Anatomisch korrekt halten (Hirnstamm → Herz → Lunge → Darm). Keine leuchtenden Effekte.',
         platz=[('blog/03-vagusnerv-atmung.html', 'class="lead"', 'after')]),
    dict(id='blog03-atmung', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Atemkurve: 4 Sekunden einatmen, 6 Sekunden ausatmen',
         alt_en='Breathing curve: inhale for 4 seconds, exhale for 6 seconds',
         prompt='Minimal infographic of one breathing cycle as a smooth curve: a short rising section and a longer, gentler falling section, repeated three times, with small tick marks along the time axis.',
         hinweis='Selbst bauen (Canva/Figma): Kurve mit Labels „Ein 4 s“ und „Aus 6 s“. KI kann Zahlen schlecht – Beschriftung nachträglich setzen.',
         platz=[('blog/03-vagusnerv-atmung.html', 'Die 4-6-Atmung in der Praxis', 'before')]),
    dict(id='blog04-rhythmus', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Cortisol-Tageskurve: morgens hoch, abends niedrig, dazu eine Stress-Kurve, die abends oben bleibt',
         alt_en='Daily cortisol curve: high in the morning, low in the evening, plus a stress curve that stays high at night',
         prompt='Minimal line chart over 24 hours: a gold curve peaking in the early morning and falling steadily to a low at night, and a second dashed beige curve that stays elevated in the evening.',
         hinweis='Achse 6–24 Uhr, Labels „gesund“ und „Dauerstress“ selbst setzen. Keine exakten Messwerte erfinden.',
         platz=[('blog/04-cortisol-stress.html', 'Warum der Rhythmus', 'before')]),
    dict(id='blog04-abend', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Abendroutine: gedimmtes Licht, Handy liegt umgedreht, Person dehnt sich',
         alt_en='Evening routine: dimmed light, phone face down, person stretching',
         prompt='Editorial photo of an evening wind-down: a smartphone lying face down on a side table, dimmed warm lamp, an adult in the background doing a slow stretch on a rug, white socks, calm atmosphere.',
         hinweis='Gegensteuern = bewusste Pausen, Licht runter, Bildschirm weg.',
         platz=[('blog/04-cortisol-stress.html', 'Wie du gegensteuerst', 'before')]),
    dict(id='blog05-glocke', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Alte Messingglocke auf dunkelblauem Untergrund als Symbol für Pawlows Experiment',
         alt_en="Vintage brass bell on a dark blue surface, a nod to Pavlov's experiment",
         prompt='Still-life photo of a single vintage brass desk bell on a matte midnight blue surface, soft side light creating a gold highlight, minimal composition, lots of empty space.',
         hinweis='Pawlow ohne Hund – die Glocke reicht als Symbol.',
         platz=[('blog/05-klassische-konditionierung-anker.html', 'class="lead"', 'after')]),
    dict(id='blog05-anker', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Nahaufnahme: Hände ziehen langsam eine weiße Socke über den Fuß',
         alt_en='Close-up: hands slowly pulling a white sock over a foot',
         prompt='Close-up editorial photo of two hands slowly pulling a plain white crew sock over a bare foot, seated on a sofa edge, warm evening light, focus on the fabric texture.',
         hinweis='Der Anker-Reiz in Großaufnahme. Hände anatomisch prüfen!',
         platz=[('blog/05-klassische-konditionierung-anker.html', 'Der Sock-Anchor als Ruhe-Anker', 'before')]),
    dict(id='blog06-modi', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Zwei Modi des Nervensystems: links scharfe, schnelle Linien, rechts ruhige, weiche Linien',
         alt_en='Two modes of the nervous system: sharp fast lines on the left, calm soft lines on the right',
         prompt='Split-screen minimal illustration: left half dense sharp gold zigzag lines suggesting alertness, right half slow soft beige wave lines suggesting recovery, a thin vertical divider in the middle.',
         hinweis='Sympathikus | Parasympathikus. Labels selbst setzen.',
         platz=[('blog/06-parasympathikus-regeneration.html', 'class="lead"', 'after')]),
    dict(id='blog06-umschalten', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Athlet sitzt nach dem Training mit geschlossenen Augen auf einer Bank und atmet ruhig',
         alt_en='Athlete sitting on a bench after training, eyes closed, breathing calmly',
         prompt='Editorial photo of an athlete sitting on a gym bench after training, towel around the neck, eyes closed, slow breathing, blurred dark gym background, warm rim light.',
         hinweis='Erholung als aktiver Schritt – nicht erschöpft, sondern bewusst ruhig.',
         platz=[('blog/06-parasympathikus-regeneration.html', 'Bewusst umschalten', 'before')]),
    dict(id='blog07-flatlay', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Flatlay: gefaltete weiße Socken neben einem Smartphone mit 90-Sekunden-Timer',
         alt_en='Flat lay: folded white socks next to a smartphone showing a 90-second timer',
         prompt='Top-down flat lay on midnight blue linen: a pair of neatly folded white crew socks next to a smartphone showing a minimal countdown timer screen, a small gold detail, lots of negative space.',
         hinweis='Key Visual des Protokolls. Timer-Ziffern „1:30“ ggf. nachträglich einsetzen.',
         platz=[('blog/07-sock-anchor-protokoll.html', 'class="lead"', 'after')]),
    dict(id='blog07-schritte', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Die 5 Schritte des Sock-Anchor-Protokolls als Zeitleiste',
         alt_en='The 5 steps of the Sock-Anchor protocol as a timeline',
         prompt='Minimal horizontal timeline with five evenly spaced circular nodes connected by a thin gold line, each node with a simple line icon: a chair, lungs, a sock, a pause symbol, a repeat arrow.',
         hinweis='Labels: 1 Moment fixieren · 2 4-6-Atmung · 3 Die Geste · 4 Theta-Moment · 5 Wiederholen.',
         platz=[('blog/07-sock-anchor-protokoll.html', 'Die 5 Schritte', 'before')]),
    dict(id='blog07-tracker', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Notizbuch mit 21-Tage-Raster und Häkchen, daneben weiße Socken',
         alt_en='Notebook with a 21-day grid and check marks, white socks beside it',
         prompt='Editorial photo of an open notebook with a hand-drawn 21-day habit grid, the first days ticked with a gold pen, a pair of white socks beside it on a dark desk.',
         hinweis='Konditionierungsphase 14–21 Tage sichtbar machen.',
         platz=[('blog/07-sock-anchor-protokoll.html', 'Die Konditionierungsphase', 'before')]),
    dict(id='blog08-zweites', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Drei Generationen nebeneinander, alle in weißen Sneakern und weißen Socken',
         alt_en='Three generations side by side, all wearing white sneakers and white socks',
         prompt='Editorial fashion photo cropped at knee height: three pairs of legs side by side — a teenager, an adult and an older person — all wearing white sneakers and white crew socks, urban pavement, warm evening light.',
         hinweis='Thema Generationen-Konflikt, ohne Gesichter.',
         platz=[('blog/08-weisse-socke-modetrend.html', 'Der Generationen-Konflikt', 'before')]),
    dict(id='blog09-profil', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Tablet mit einem kurzen Fragebogen auf einem ruhigen Schreibtisch',
         alt_en='Tablet showing a short questionnaire on a calm desk',
         prompt='Editorial photo of a tablet lying on a tidy dark desk showing a clean, minimal questionnaire layout, a pen and a glass of water beside it, soft morning light.',
         hinweis='Onboarding/Trance-Profil: ruhig, professionell, kein Formular-Stress.',
         platz=[('blog/09-trance-profil-onboarding.html', 'class="lead"', 'after')]),
    dict(id='blog09-sinne', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Drei Symbole für die Sinneskanäle: Sehen, Hören, Fühlen',
         alt_en='Three icons for the sensory channels: seeing, hearing, feeling',
         prompt='Three minimal line icons in a row, evenly spaced: an eye, an ear, an open hand; thin gold strokes, consistent line weight.',
         hinweis='Visuell · Auditiv · Kinästhetisch. Beschriftung selbst.',
         platz=[('blog/09-trance-profil-onboarding.html', 'Warum der Sinneskanal', 'before')]),
    dict(id='blog10-atem', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Person sitzt am offenen Fenster und atmet ruhig aus',
         alt_en='Person sitting by an open window, breathing out calmly',
         prompt='Editorial photo of an adult sitting on a windowsill by an open window at dusk, shoulders relaxed, exhaling slowly, face turned towards the window, soft gold light.',
         hinweis='Zur Atemübung – leise, freundlich, nicht dramatisch.',
         platz=[('blog/10-wenn-es-lange-schwer-ist.html', 'Eine Atemübung zum Abschalten', 'before')]),
    dict(id='blog11-karte', typ='Diagramm', style='diagramm', format='3:2',
         alt_de='Notfallkarte im Scheckkartenformat mit fünf Akutschritten',
         alt_en='Credit-card-sized emergency card with five acute steps',
         prompt='Product mock-up of a small printed card the size of a credit card on a dark surface, beige card with five short gold-numbered lines, next to a set of keys and a phone.',
         hinweis='Zum Ausdrucken: Inhalt der „Notfallkarte“ aus dem Artikel 1:1 übernehmen. Text selbst setzen.',
         platz=[('blog/11-emotionale-flashbacks.html', '4. Die Notfallkarte', 'before')]),

    # ---------------- Blog: DE/EN-Paare mit nur einem Bild ----------------
    dict(id='sportler-visualisierung', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Sportlerin sitzt vor dem Start mit geschlossenen Augen und visualisiert den Lauf',
         alt_en='Athlete sitting before the start with eyes closed, visualising the race',
         prompt='Editorial sports photo of a runner sitting on the track before a race, eyes closed, hands resting on knees, empty stadium blurred behind, early morning light.',
         hinweis='Visualisierung vor dem Wettkampf.',
         platz=[('blog/hypnose-sportler-de.html', 'Die Wissenschaft hinter der Visualisierung', 'before'),
                ('blog/hypnose-sportler.html', 'The science behind visualization', 'before')]),
    dict(id='recovery-zeitleiste', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Zeitleiste der Regeneration nach dem Training',
         alt_en='Recovery timeline after training',
         prompt='Minimal horizontal timeline with four segments of increasing length, thin gold line, small circular markers, subtle beige fill showing a recovery curve rising back to baseline.',
         hinweis='Phasen und Zeiten exakt aus dem Abschnitt „Die Zeitleiste der Regeneration“ übernehmen.',
         platz=[('blog/recovery-training-de.html', 'Die Zeitleiste der Regeneration', 'before'),
                ('blog/recovery-training.html', 'The recovery timeline', 'before')]),
    dict(id='socken-aufbau', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Weiße Socke liegt bereit auf einem gefalteten Handtuch neben einem Glas Wasser',
         alt_en='A white sock laid out on a folded towel next to a glass of water',
         prompt='Minimal still life: a single white crew sock laid flat on a folded beige towel, a glass of water beside it, on a midnight blue bedside table, soft lamp light.',
         hinweis='„So baust du den Anker auf“ – Vorbereitung, Ritual.',
         platz=[('blog/socken-anker-de.html', 'So baust du den Anker auf', 'before'),
                ('blog/socken-anker.html', 'How to build the anchor', 'before')]),
    dict(id='stressreset-techniken', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Drei Techniken des 3-Minuten-Resets als Symbole',
         alt_en='The three techniques of the 3-minute reset as icons',
         prompt='Three minimal line icons in a row inside thin circular frames: lungs, a hand pressing a thumb, a stopwatch; gold strokes on midnight blue.',
         hinweis='Icons an die drei Techniken im Artikel anpassen.',
         platz=[('blog/stress-reset-de.html', 'Die drei Techniken', 'before'),
                ('blog/stress-reset.html', 'The three techniques', 'before')]),
    dict(id='theta-regeneration', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Person liegt nach dem Sport mit Kopfhörern entspannt auf einer Matte',
         alt_en='Person lying relaxed on a mat after training, wearing headphones',
         prompt='Editorial photo from above of an athlete lying on a dark exercise mat after training, over-ear headphones on, eyes closed, arms loose, white socks, warm low light.',
         hinweis='Theta für Regeneration – Audio-Session nach dem Training.',
         platz=[('blog/theta-wellen-de.html', 'Warum Theta für die Regeneration', 'before'),
                ('blog/theta-wellen.html', 'Why theta matters for recovery', 'before')]),
    dict(id='schlaf-ritual', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Abendliches Schlafritual: gemachtes Bett, gedimmtes Licht, Kopfhörer und weiße Socken',
         alt_en='Evening sleep ritual: made bed, dimmed light, headphones and white socks',
         prompt='Editorial interior photo of a calm bedroom at night: neatly made bed with beige linen, a single warm bedside lamp, wireless earbuds case and folded white socks on the nightstand, deep blue shadows.',
         hinweis='„Dein Abend-Ritual in 5 Schritten“.',
         platz=[('funnel/blog-besser-schlafen.html', 'Dein Abend-Ritual in 5 Schritten', 'before'),
                ('funnel/blog-besser-schlafen-en.html', 'Your evening ritual in 5 steps', 'before')]),

    # ---------------- Fernsitzungen ----------------
    dict(id='remote-session', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Person sitzt zu Hause mit Kopfhörern im Sessel vor einem Laptop mit Videocall',
         alt_en='Person at home in an armchair with headphones, in front of a laptop video call',
         prompt='Editorial photo of an adult sitting comfortably in an armchair at home, over-ear headphones on, a laptop on a small table showing a blurred video call, soft evening light, calm and private atmosphere.',
         hinweis='Fernsitzung realistisch: zu Hause, ungestört, gute Kopfhörer.',
         platz=[('blog/blog-remote-sessions-en.html', 'What happens in a remote session', 'before')]),
    dict(id='remote-technik', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Technik für die Fernsitzung: Laptop, Kopfhörer, Handy-Ständer, Glas Wasser',
         alt_en='Remote session gear: laptop, headphones, phone stand, glass of water',
         prompt='Top-down flat lay on a dark desk: closed laptop, over-ear headphones, a phone on a small stand, a glass of water and a notepad, neat arrangement, gold accent light.',
         hinweis='Checkliste der technischen Voraussetzungen.',
         platz=[('blog/blog-remote-sessions-en.html', 'Technical requirements', 'before')]),
    dict(id='fern-plattform', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Ruhiger Arbeitsplatz mit Laptop, auf dem ein Videocall-Fenster offen ist',
         alt_en='Quiet workspace with a laptop showing an open video call window',
         prompt='Editorial photo of a quiet home workspace in the evening: a laptop on a wooden desk showing a generic video call interface (blurred, no brand), a plant, a warm lamp, a closed door in the background.',
         hinweis='Keine echten Plattform-Logos zeigen.',
         platz=[('fernsitzungen.html', 'Plattformen — was', 'before'),
                ('fernsitzungen.html', 'Platforms — what', 'before'),
                ('blog/fernsitzungen.html', 'Plattformen — was', 'before'),
                ('blog/fernsitzungen.html', 'Platforms — what', 'before')]),
    dict(id='fern-vorgespraech', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Vorgespräch: ausgedruckte Checkliste und Stift neben dem Laptop',
         alt_en='Pre-talk: printed checklist and pen next to the laptop',
         prompt='Close-up editorial photo of a printed one-page checklist with a few ticked boxes and a pen, next to a laptop and a cup of tea, soft daylight, trustworthy and calm.',
         hinweis='Sicherheit beginnt im Pre-Talk: Rahmen klären, Fragen beantworten, Vertrauen aufbauen – erst dann die Induktion.',
         platz=[('fernsitzungen.html', 'Sicherheit — was', 'before'),
                ('fernsitzungen.html', 'Safety — what', 'before'),
                ('blog/fernsitzungen.html', 'Sicherheit — was', 'before'),
                ('blog/fernsitzungen.html', 'Safety — what', 'before')]),
    dict(id='fern-reichweite', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Gepunktete Weltkarte mit feinen Verbindungslinien',
         alt_en='Dotted world map with fine connecting lines',
         prompt='Minimal dotted world map in beige dots on midnight blue, a few thin gold arcs connecting one point in Central Europe to several cities worldwide.',
         hinweis='Startpunkt Frankfurt/Mitteleuropa.',
         platz=[('fernsitzungen.html', 'Globale Reichweite', 'before'),
                ('fernsitzungen.html', 'Global reach', 'before'),
                ('blog/fernsitzungen.html', 'Globale Reichweite', 'before'),
                ('blog/fernsitzungen.html', 'Global reach', 'before')]),

    # ---------------- Funnel-Artikel ----------------
    dict(id='erfolg-athlet', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Athlet im Spielertunnel kurz vor dem Einlauf, Augen geschlossen, Kopfhörer',
         alt_en='Athlete in the players’ tunnel just before walking out, eyes closed, headphones',
         prompt='Cinematic editorial photo of an athlete standing in a dim stadium tunnel just before walking out, headphones around the neck, eyes closed, bright pitch light at the end of the tunnel, back-lit silhouette.',
         hinweis='Kein echter Verein/Spieler erkennbar.',
         platz=[('funnel/blog-erfolg-hypnose.html', 'Welche Athleten Hypnose', 'before'),
                ('funnel/blog-erfolg-hypnose-en.html', 'Which athletes use hypnosis', 'before')]),
    dict(id='erfolg-kreislauf', typ='Diagramm', style='diagramm', format='1:1',
         alt_de='Erfolgskreislauf in vier Schritten: Tiefenentspannung, mentale Stärke, bessere Erholung, Leistung',
         alt_en='Success cycle in four steps: deep relaxation, mental strength, better recovery, performance',
         prompt='Minimal circular diagram with four equal segments connected by clockwise arrows, thin gold strokes, each segment with a simple line icon: a wave, a target, a moon, an upward arrow.',
         hinweis='Labels: 01 Tiefenentspannung · 02 Mentale Stärke · 03 Bessere Erholung · 04 Leistung.',
         platz=[('funnel/blog-erfolg-hypnose.html', 'Der Erfolgskreislauf', 'before'),
                ('funnel/blog-erfolg-hypnose-en.html', 'The success cycle', 'before')]),
    dict(id='selbsthypnose-haltung', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Person sitzt aufrecht auf einem Stuhl, Augen geschlossen, Hände auf den Oberschenkeln',
         alt_en='Person sitting upright on a chair, eyes closed, hands resting on the thighs',
         prompt='Editorial photo of an adult sitting upright on a simple chair in a calm room, feet flat on the floor, hands resting on the thighs, eyes closed, morning light through a window, minimal interior.',
         hinweis='Selbsthypnose = aufrecht, wach, fokussiert (nicht schlafend).',
         platz=[('funnel/blog-selbsthypnose-lernen.html', 'Was Selbsthypnose eigentlich', 'before'),
                ('funnel/blog-selbsthypnose-lernen-en.html', 'What self-hypnosis actually', 'before')]),
    dict(id='selbsthypnose-ablauf', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Ablauf der ersten Selbsthypnose in fünf Phasen mit Minutenangaben',
         alt_en='Flow of the first self-hypnosis in five phases with minutes',
         prompt='Minimal horizontal bar divided into five segments of different widths, thin gold outlines, small icons above each segment: a chair, lungs, a body outline, a speech bubble, an arrow back.',
         hinweis='Vorbereitung 2 Min · Atem als Anker 3 Min · Vertiefung/Körperscan 3 Min · Suggestion 2 Min · Rückführung 1 Min.',
         platz=[('funnel/blog-selbsthypnose-lernen.html', 'Deine erste Selbsthypnose', 'before'),
                ('funnel/blog-selbsthypnose-lernen-en.html', 'Your first self-hypnosis', 'before')]),
    dict(id='hypnose-mythen', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Taschenuhr an einer Kette liegt still auf dem Tisch',
         alt_en='A pocket watch on a chain lying still on a table',
         prompt='Still-life photo of an old pocket watch with its chain lying motionless and flat on a dark blue table, soft gold highlight, symbolising that the swinging-watch cliché is set aside.',
         hinweis='Mythos „Pendeluhr“ – bewusst ruhend, nicht schwingend.',
         platz=[('funnel/blog-was-ist-hypnose.html', 'Zuerst: Die Mythen', 'before'),
                ('funnel/blog-was-ist-hypnose-en.html', 'First: clearing the myths', 'before')]),
    dict(id='hypnose-phasen', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Die vier Phasen einer geführten Hypnose als Treppe nach unten und wieder hinauf',
         alt_en='The four phases of a guided hypnosis as a staircase down and back up',
         prompt='Minimal diagram of a gentle staircase going down in steps and a single line returning up on the right, thin gold strokes on midnight blue, four marked points.',
         hinweis='Phasen laut Artikel: Induktion · Vertiefung · Suggestionen · Ausleitung. Davor im Live-Setting: Pre-Talk und Set-Up (Rapport, kleine Vorübungen).',
         platz=[('funnel/blog-was-ist-hypnose.html', 'Die 4 Phasen', 'before'),
                ('funnel/blog-was-ist-hypnose-en.html', 'The 4 phases', 'before')]),

    # ---------------- Sporthypnose ----------------
    dict(id='sport-start', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Sprinterin im Startblock, fokussierter Blick nach vorn',
         alt_en='Sprinter in the starting blocks, focused gaze ahead',
         prompt='Low-angle editorial sports photo of a sprinter in the starting blocks on a dark track, intense calm focus, early evening stadium light, shallow depth of field.',
         hinweis='Mentale Stärke = Fokus unter Druck.',
         platz=[('sporthypnose.html', 'Mentale Stärke ist trainierbar', 'before'),
                ('sporthypnose-en.html', 'Mental strength is trainable', 'before')]),
    dict(id='sport-phasen', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Vier Phasen eines Sport-Audios: Induktion, Vertiefung, sportliche Suggestionen, Ausleitung',
         alt_en='Four phases of a sports audio: induction, deepening, sports suggestions, emergence',
         prompt='Minimal four-step horizontal flow with numbered circles and thin gold connecting arrows, simple line icons: lungs, a descending wave, a trophy, an upward arrow.',
         hinweis='Phasen exakt wie im Abschnitt „4 Phasen. Ein Ziel.“ beschriften.',
         platz=[('sporthypnose.html', '4 Phasen. Ein Ziel.', 'before'),
                ('sporthypnose-en.html', '4 phases. One goal.', 'before')]),
    dict(id='sport-disziplinen', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Vier Sportarten im Raster: Tennis, Boxen, Fußball, Laufen',
         alt_en='Four sports in a grid: tennis, boxing, football, running',
         prompt='Four-panel editorial photo grid with consistent dark blue grading: a tennis serve, boxing gloves resting on a bench, a football on a penalty spot, running shoes on a track; no faces.',
         hinweis='Auch als Collage aus eigenen Fotos möglich.',
         platz=[('sporthypnose.html', 'Mentale Stärke kennt keine Disziplin', 'before'),
                ('sporthypnose-en.html', 'Mental strength knows no discipline', 'before')]),
    dict(id='sport-plan', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Trainingstagebuch mit Wochenplan, Stoppuhr und Kopfhörern',
         alt_en='Training journal with weekly plan, stopwatch and headphones',
         prompt='Editorial flat lay of an open training journal with a simple weekly grid, a vintage stopwatch and wireless earbuds on a dark desk, gold pen.',
         hinweis='Mentaler Trainingsplan.',
         platz=[('sporthypnose.html', 'Dein mentaler Trainingsplan', 'before'),
                ('sporthypnose-en.html', 'Your mental training plan', 'before')]),

    # ---------------- Sock-Anchor-Seiten ----------------
    dict(id='sap-socke', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Eine einzelne weiße Socke in der Hand, Nahaufnahme der Struktur',
         alt_en='A single white sock held in a hand, close-up of the texture',
         prompt='Macro editorial photo of a hand loosely holding a single white cotton crew sock, visible knit texture, midnight blue background, soft gold rim light.',
         hinweis='„Warum eine Socke?“ – greifbarer, immer gleicher Reiz.',
         platz=[('sock-anchor-protocol.html', '<h3>Warum eine Socke?', 'before'),
                ('sock-anchor-protocol.html', '<h3>Why a sock?', 'before'),
                ('teaser-sock-anker.html', '<h3>Warum eine Socke?', 'before')]),
    dict(id='sap-physiologie', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Vereinfachte Darstellung: Ausatmen aktiviert den Vagusnerv, der Puls sinkt',
         alt_en='Simplified view: exhaling activates the vagus nerve, the heart rate drops',
         prompt='Minimal infographic: on the left a lung outline with a long exhale arrow, in the middle a thin gold nerve line, on the right a heart-rate line that steps down to a calmer rhythm.',
         hinweis='Physiologie: Ausatmen → Vagus → Herzfrequenz runter / HRV rauf.',
         platz=[('sock-anchor-protocol.html', '<h3>Die Physiologie', 'before'),
                ('sock-anchor-protocol.html', '<h3>The physiology', 'before'),
                ('teaser-sock-anker.html', '<h3>Die Physiologie', 'before')]),
    dict(id='lead-konditionierung', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Person sitzt abends auf der Bettkante und zieht langsam eine weiße Socke aus',
         alt_en='Person sitting on the edge of the bed in the evening, slowly taking off a white sock',
         prompt='Editorial photo of an adult sitting on the edge of a bed at night, slowly pulling off a white sock, face out of frame, warm bedside lamp, deep blue shadows.',
         hinweis='Das Protokoll in einem Bild.',
         platz=[('lead-magnet.html', 'Dein Nervensystem gezielt konditionieren', 'before'),
                ('lead-magnet.html', 'Deliberately conditioning your nervous system', 'before')]),
    dict(id='lead-abend', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Wohnzimmer am Abend, eine Uhr zeigt kurz vor 22 Uhr, weiße Socken auf dem Sessel',
         alt_en='Living room in the evening, a clock shows just before 10 pm, white socks on the armchair',
         prompt='Editorial interior photo of a calm living room at night, an analogue wall clock at 21:55, a pair of white socks lying on a dark armchair, warm lamp light.',
         hinweis='„90 Sekunden. Jeden Abend.“ – Routine.',
         platz=[('lead-magnet.html', '90 Sekunden. Jeden Abend.', 'before'),
                ('lead-magnet.html', '90 seconds. Every evening.', 'before')]),

    # ---------------- Buch, VIP, Glossar, Startseite ----------------
    dict(id='buch-mockup', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Das Buch auf dem Schreibtisch neben weißen Socken und einem Smartphone mit HRV-Kurve',
         alt_en='The book on a desk next to white socks and a smartphone showing an HRV curve',
         prompt='Editorial product photo of a dark midnight blue hardcover book lying on a wooden desk, next to folded white socks and a smartphone showing a simple heart-rate-variability line chart, warm gold side light.',
         hinweis='Cover später durch das echte Cover ersetzen (Mock-up in Photoshop/Canva).',
         platz=[('buch.html', 'Worum es geht', 'before')]),
    dict(id='buch-website', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Buch und Smartphone, verbunden durch eine goldene Linie und einen QR-Code',
         alt_en='Book and smartphone connected by a gold line and a QR code',
         prompt='Minimal flat illustration: an open book on the left and a smartphone on the right, connected by a thin gold dotted line passing through a small square QR-code-like symbol in the middle.',
         hinweis='Buch ↔ VIP-Bereich. Echten QR-Code (mindful7777.de/start) selbst einsetzen.',
         platz=[('buch.html', 'Buch und Website', 'before')]),
    dict(id='vip-werkzeuge', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Werkzeuge aus dem VIP-Bereich: Vorlagen, Kopfhörer, Notizbuch, Atem-Timer',
         alt_en='Tools from the VIP area: templates, headphones, notebook, breathing timer',
         prompt='Top-down flat lay on midnight blue: printed one-page templates, over-ear headphones, a notebook with a gold pen, a smartphone showing a minimal breathing timer, white socks folded at the edge.',
         hinweis='„Was dich drin erwartet“ – Werkzeuge, Vorlagen, Protokolle.',
         platz=[('vip.html', 'Was dich drin erwartet', 'before')]),
    dict(id='vip-messbar', typ='KI-Foto', style='m7', format='4:3',
         alt_de='Brustgurt und Smartwatch mit HRV-Anzeige – messbar statt esoterisch',
         alt_en='Chest strap and smartwatch showing HRV – measurable, not esoteric',
         prompt='Editorial product photo of a heart-rate chest strap and a smartwatch displaying a simple HRV graph, lying on a dark surface, clean and technical, gold accent light.',
         hinweis='Antwort auf „Klingt esoterisch?“ – Messung zeigen.',
         platz=[('vip.html', 'Klingt esoterisch?', 'before')]),
    dict(id='glossar-baender', typ='Diagramm', style='diagramm', format='16:9',
         alt_de='Gehirnwellen-Bänder im Vergleich: Beta, Alpha, Theta, Delta',
         alt_en='Brainwave bands compared: beta, alpha, theta, delta',
         prompt='Minimal chart with four horizontal wave lines stacked vertically, each with lower frequency than the one above, thin gold lines, beige guides.',
         hinweis='Beta 13–30 Hz · Alpha 8–13 Hz · Theta 4–8 Hz · Delta 0,5–4 Hz. Labels selbst setzen.',
         platz=[('glossar.html', 'Grundbegriffe', 'before')]),
    dict(id='glossar-messung', typ='KI-Foto', style='m7', format='4:3',
         alt_de='HRV-Messung mit Brustgurt am Morgen',
         alt_en='HRV measurement with a chest strap in the morning',
         prompt='Editorial photo of an adult sitting on the edge of a bed in the morning putting on a heart-rate chest strap, smartphone with a measurement screen beside them, soft daylight, face out of frame.',
         hinweis='„Körper & Messung“.',
         platz=[('glossar.html', 'Körper & Messung', 'before')]),
    dict(id='index-protokolle', typ='Illustration', style='diagramm', format='16:9',
         alt_de='Sieben Protokolle als Raster aus sieben Symbolen',
         alt_en='Seven protocols as a grid of seven icons',
         prompt='Minimal grid of seven consistent line icons in thin gold circles on midnight blue: a sock, a target, a moon, a heart-rate line, a lung, a stopwatch, a stacked-layers icon.',
         hinweis='Je ein Icon pro Protokoll 7777-1 bis 7777-7.',
         platz=[('index.html', '7 Protokolle. Ein System.', 'before')]),

    # ---------------- Ares-Seiten (eigenes Design: Schwarz/Orange/Eisblau) ----------------
    dict(id='ares-beta', typ='KI-Foto', style='ares', format='16:9',
         alt_de='Athlet in voller Aktion, Bewegungsunschärfe, orangefarbenes Licht',
         alt_en='Athlete in full action, motion blur, orange light',
         prompt='High-contrast sports photo of an athlete mid-sprint with motion blur, sweat visible, hard orange side light against a near-black background.',
         hinweis='Beta-Modus: maximale Spannung.',
         platz=[('ares-transformation.html', 'BETA-MODUS', 'inline_after'),
                ('ares-transformation-en.html', 'BETA MODE', 'inline_after')]),
    dict(id='ares-theta', typ='KI-Foto', style='ares', format='16:9',
         alt_de='Derselbe Athlet liegt regungslos auf dem Boden, eisblaues Licht, weiße Socken',
         alt_en='The same athlete lying motionless on the floor, ice-blue light, white socks',
         prompt='High-contrast photo from above of an athlete lying completely still on a dark floor, arms at the sides, white socks, cold ice-blue light, calm after intensity.',
         hinweis='Theta-Stase: Gegenbild zu „ares-beta“ – gleiche Person/Perspektive.',
         platz=[('ares-transformation.html', 'THETA-STASE', 'inline_after'),
                ('ares-transformation-en.html', 'THETA STASIS', 'inline_after')]),
    dict(id='ares-sock', typ='KI-Foto', style='ares', format='4:3',
         alt_de='Weiße Socke in Nahaufnahme vor schwarzem Hintergrund, orangefarbene Kante',
         alt_en='White sock in close-up against a black background, orange edge light',
         prompt='Macro photo of a white crew sock held between two fingers against pure black, a thin orange rim light on one side, ice-blue reflection on the other.',
         hinweis='Sock Anchor im Ares-Look.',
         platz=[('ares-transformation.html', '>SOCK<br>ANCHOR', 'after'),
                ('ares-transformation-en.html', '>SOCK<br>ANCHOR', 'after')]),

    # ---------------- eBook (sock-anchor-ebook.html) ----------------
    dict(id='ebook-k1', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Fokussierter Alltagsmoment: Person ist ganz in ein Buch vertieft und vergisst die Umgebung',
         alt_en='Focused everyday moment: a person absorbed in a book, unaware of the surroundings',
         prompt='Editorial photo of an adult completely absorbed in reading a book in an armchair, the room around softly blurred, warm lamp light, a sense of narrow, deep focus.',
         hinweis='Kapitel 1 „Was ist Hypnose?“ – ein Zustand, den du aus dem Alltag kennst.',
         platz=[('sock-anchor-ebook.html', 'Was ist Hypnose?', 'before')]),
    dict(id='ebook-k2', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Vorbereitung: ruhiger Raum, Handy im Flugmodus, Kopfhörer, weiße Socken',
         alt_en='Preparation: quiet room, phone in flight mode, headphones, white socks',
         prompt='Editorial photo of a prepared quiet corner: an armchair, a smartphone face down, over-ear headphones on the seat, folded white socks, a glass of water, warm dim light.',
         hinweis='Kapitel 2 „Vorbereitung“.',
         platz=[('sock-anchor-ebook.html', 'Vorbereitung — bevor du beginnst', 'before')]),
    dict(id='ebook-k3', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Ausgedrucktes Induktions-Skript mit Notizen auf einem Holztisch',
         alt_en='Printed induction script with notes on a wooden table',
         prompt='Editorial close-up of a printed script page in a clean serif font (illegible), a few gold pen underlines and margin marks, on a wooden table, soft daylight.',
         hinweis='Kapitel 3 „Das Induktions-Skript“. Text unlesbar halten oder echten Skriptausschnitt einsetzen.',
         platz=[('sock-anchor-ebook.html', 'Das Induktions-Skript — zum Selbst-Lesen', 'before')]),
    dict(id='ebook-k4', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Person hört im Liegen eine geführte Audio-Session über Kopfhörer',
         alt_en='Person lying down listening to a guided audio session on headphones',
         prompt='Editorial photo of an adult lying on a sofa with over-ear headphones, eyes closed, a smartphone on the chest showing an audio waveform, deep blue room, gold lamp.',
         hinweis='Kapitel 4 „Die Audio-Session“.',
         platz=[('sock-anchor-ebook.html', 'Die Audio-Session — geführte Induktion', 'before')]),
    dict(id='ebook-k5', typ='KI-Foto', style='m7', format='16:9',
         alt_de='Bundle als Produktbild: Tablet mit PDF, Kopfhörer, weiße Socken',
         alt_en='Bundle product shot: tablet with PDF, headphones, white socks',
         prompt='Editorial product flat lay: a tablet showing a dark blue PDF cover, wireless headphones, folded white socks and a small card on midnight blue linen, gold light.',
         hinweis='Kapitel 5 „Das Bundle“. Echtes PDF-Cover einsetzen.',
         platz=[('sock-anchor-ebook.html', 'Das Bundle — PDF + Audio', 'before')]),
]


def mask_regions(s):
    """Bereiche, in denen nichts eingesetzt werden darf (script/style/head)."""
    spans = [(m.start(), m.end()) for m in re.finditer(r'<(script|style)\b[^>]*>.*?</\1>', s, re.S | re.I)]
    b = re.search(r'<body\b', s, re.I)
    if b:
        spans.append((0, b.start()))
    return spans


def norm(x):
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x))
    return re.sub(r'\s+', ' ', x).strip()


def find_outside(s, needle, spans, start=0):
    """Zuerst: Überschrift (h1–h4), deren sichtbarer Text den Suchtext enthält. Sonst: Rohtext.
    Liefert (Anfang, Ende) des Treffers oder (-1, -1)."""
    want = norm(needle)
    if want and not needle.startswith(('<', '>', 'class=')):
        for m in re.finditer(r'<(h[1-4])\b[^>]*>(.*?)</\1>', s, re.S | re.I):
            if want in norm(m.group(2)) and not any(a <= m.start() < e for a, e in spans):
                return m.start(), m.end()
    i = s.find(needle, start)
    while i != -1:
        if not any(a <= i < e for a, e in spans):
            return i, i + len(needle)
        i = s.find(needle, i + 1)
    return -1, -1


def figure(slot, slot_key):
    a = lambda x: html.escape(x, quote=True)
    return (f'<!-- Bild-Slot {slot["id"]}: Prompt in docs/bild-prompts.md -->'
            f'<figure class="m7-bild" data-bild="{slot["id"]}" data-slot="{slot_key}" data-format="{slot["format"]}" '
            f'data-alt-de="{a(slot["alt_de"])}" data-alt-en="{a(slot["alt_en"])}" hidden style="display:none"></figure>')


def apply(check_only=False):
    problems, inserted = [], 0
    by_file = {}
    for slot in SLOTS:
        for n, (f, needle, mode) in enumerate(slot['platz']):
            by_file.setdefault(f, []).append((slot, f'{slot["id"]}-{n}', needle, mode))
    for f, items in by_file.items():
        p = os.path.join(ROOT, f)
        s = open(p, encoding='utf-8').read()
        orig = s
        for slot, key, needle, mode in items:
            if f'data-slot="{key}"' in s:
                continue
            spans = mask_regions(s)
            i, j = find_outside(s, needle, spans)
            if i == -1:
                problems.append(f'{f}: Suchtext nicht gefunden: {needle!r} ({slot["id"]})')
                continue
            ls = s.rfind('\n', 0, i) + 1
            indent = re.match(r'[ \t]*', s[ls:]).group(0)
            line = indent + figure(slot, key) + '\n'
            if mode == 'inline_after':
                s = s[:j] + figure(slot, key) + s[j:]
            elif mode == 'before':
                s = s[:ls] + line + s[ls:]
            else:
                le = s.find('\n', i)
                le = len(s) if le == -1 else le + 1
                s = s[:le] + line + s[le:]
            inserted += 1
        if 'bild-slots.js' not in s:
            depth = f.count('/')
            tag = f'<script src="{"../" * depth}assets/bild-slots.js" defer></script>\n'
            j = s.lower().rfind('</body>')
            if j == -1:
                problems.append(f'{f}: kein </body>')
            else:
                s = s[:j] + tag + s[j:]
        if s != orig and not check_only:
            open(p, 'w', encoding='utf-8').write(s)
    return inserted, problems


def count_images():
    """Bilder pro Seite: <img> (ohne QR) + Bild-Slots."""
    files = []
    for d, _, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        if rel.split(os.sep)[0] in ('archiv', 'intern', 'node_modules', 'h', 'tools', 'sessions', '.git'):
            continue
        files += [os.path.normpath(os.path.join(rel, x)) for x in fs if x.endswith('.html') and not x.startswith(('ck_', 'google'))]
    img = slots = 0
    for f in files:
        s = open(os.path.join(ROOT, f), encoding='utf-8', errors='ignore').read()
        body = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', s, flags=re.S | re.I)
        img += len([m for m in re.findall(r'<img\b[^>]*>', body, re.I) if 'qr' not in m.lower()])
        slots += len(re.findall(r'<figure class="m7-bild"', body))
    return img, slots, len(files)


def write_doc():
    img, slots, pages = count_images()
    ids = len(SLOTS)
    ebook = sum(len(s['platz']) for s in SLOTS if s['id'].startswith('ebook'))
    out = [
        '# Bild-Prompts mindful7777',
        '',
        '_Automatisch erzeugt von `scripts/bild_slots.py` – Änderungen dort vornehmen, nicht hier._',
        '',
        '## Bildquote',
        '',
        '| | Anzahl |',
        '|---|---|',
        f'| Bilder heute (`<img>`, ohne QR-Codes) | {img} |',
        f'| Neue Bild-Slots auf den Seiten | {slots} |',
        f'| Davon im eBook (`sock-anchor-ebook.html`) | {ebook} (vorher 0) |',
        f'| Verschiedene neue Motive | {ids} |',
        f'| Bilder gesamt, wenn alle Slots gefüllt sind | {img + slots} (**+{round(slots / img * 100)} %**) |',
        f'| Geprüfte Seiten | {pages} |',
        '',
        '## So kommt ein Bild online',
        '',
        '1. Bild nach Prompt erstellen (KI) oder selbst gestalten. Format siehe Tabelle.',
        '2. Als WebP exportieren (Qualität ~80, Ziel < 250 KB) und speichern unter `assets/images/ki/<ID>.webp`.',
        '3. In `assets/bild-slots.js` bei `FERTIG` eine Zeile ergänzen: `\'<ID>\': \'webp\',`',
        '4. Committen und pushen. Alle Seiten mit dieser ID zeigen das Bild jetzt automatisch – mit Alt-Text in DE/EN und 1-px-Goldrahmen.',
        '',
        'Solange ein Slot nicht in `FERTIG` steht, ist er unsichtbar: kein kaputtes Bild, keine 404-Fehler.',
        '',
        '## Einheitlicher Look',
        '',
        f'- **mindful7777 (Standard):** {STYLE["m7"]}',
        f'- **Diagramme/Illustrationen:** {STYLE["diagramm"]}',
        f'- **Ares-Seiten:** {STYLE["ares"]}',
        f'- **Negativ-Prompt (immer anhängen):** {NEGATIVE}',
        '- Keine erkennbaren Gesichter echter Personen, keine Marken/Logos, kein Text im KI-Bild (Beschriftung nachträglich setzen).',
        '- Markenregeln aus `CLAUDE.md` (Verbotsliste) gelten auch für Bilder: nichts Esoterisches (Auren, Chakren, Lichtstrahlen, Kosmos). Der Negativ-Prompt nennt diese Motive nur, damit die KI sie weglässt.',
        '',
        '## Formate',
        '',
        '| Format | Pixel |',
        '|---|---|',
    ] + [f'| {k} | {v} |' for k, v in FORMATE.items()] + ['', '## Alle Motive', '']
    for s in SLOTS:
        orte = ', '.join(sorted({f'`{p[0]}`' for p in s['platz']}))
        out += [
            f'### `{s["id"]}` · {s["typ"]} · {s["format"]} ({FORMATE[s["format"]]})',
            '',
            f'- **Datei:** `assets/images/ki/{s["id"]}.webp`',
            f'- **Seiten:** {orte} ({len(s["platz"])} Platzierung{"en" if len(s["platz"]) > 1 else ""})',
            f'- **Alt DE:** {s["alt_de"]}',
            f'- **Alt EN:** {s["alt_en"]}',
            f'- **Hinweis:** {s["hinweis"]}',
            '',
            '```text',
            f'{s["prompt"]} {STYLE[s["style"]]} Aspect ratio {s["format"]}.',
            f'Negative: {NEGATIVE}',
            '```',
            '',
        ]
    open(os.path.join(ROOT, 'docs', 'bild-prompts.md'), 'w', encoding='utf-8').write('\n'.join(out))
    return img, slots


if __name__ == '__main__':
    check = '--check' in sys.argv
    n, probs = apply(check_only=check)
    for p in probs:
        print('!!', p)
    if check:
        print(f'{n} Slots würden eingesetzt, {len(probs)} Probleme')
    else:
        img, slots = write_doc()
        print(f'{n} Slots eingesetzt · {img} Bilder + {slots} Slots · docs/bild-prompts.md geschrieben')
    sys.exit(1 if probs else 0)
