# A1.6.2 gern / nicht gern / lieber
from _lib import rule, note, table

ELS = {
 "gern": note("Люблю делать → глагол + <b>gern</b>: Ich esse <b>gern</b> Fisch. gern стоит после глагола.", "Etwas mögen → Verb + <b>gern</b>: Ich esse gern Fisch.", "Like doing something → verb + <b>gern</b>: Ich esse <b>gern</b> Fisch. gern comes after the verb."),
 "nicht gern": note("Не люблю → <b>nicht gern</b>: Ich koche <b>nicht gern</b>.", "Etwas nicht mögen → <b>nicht gern</b>.", "Don't like doing → <b>nicht gern</b>: Ich koche <b>nicht gern</b>."),
 "lieber": note("Больше люблю, предпочитаю → <b>lieber</b>: Ich trinke gern Tee, aber <b>lieber</b> Kaffee.", "Vergleich → <b>lieber</b>.", "Prefer → <b>lieber</b>: Ich trinke gern Tee, aber <b>lieber</b> Kaffee."),
 "am liebsten": note("Больше всего → <b>am liebsten</b>: <b>Am liebsten</b> trinke ich Saft.", "Nummer 1 → <b>am liebsten</b>.", "Like best of all → <b>am liebsten</b>: <b>Am liebsten</b> trinke ich Saft."),
}
T = """
P|gern|gern|Ich esse ___ Fisch.|gern|gerner;liebst;gernst|Я люблю есть рыбу.|I like eating fish.
P|gern|gern|Spielst du ___ Fußball?|gern|gernst;lieb;liebsten|Ты любишь играть в футбол?|Do you like playing football?
P|gern|gern|Mein Opa liest sehr ___.|gern|gernst;lieb;gerner|Мой дедушка очень любит читать.|My grandad loves reading.
E|gern|gern|Ich tanze sehr gerner.|gerner|gern|Я люблю танцевать.|I like dancing.
O|gern|gern|ich — schwimmen — gern|Ich schwimme gern.||Я — плавать — люблю. — Я люблю плавать.|I — swim — like. — I like swimming.
P|gern|gern|Wir kochen ___ zusammen.|gern|gernen;lieb;gernst|Мы любим готовить вместе.|We like cooking together.
P|gern|gern|Was machst du ___ in deiner Freizeit?|gern|gerner;gernst;lieb|Что ты любишь делать в свободное время?|What do you like doing in your free time?
O|gern|gern|Anna — tanzen — gern|Anna tanzt gern.||Анна — танцевать — любит. — Анна любит танцевать.|Anna — dance — like. — Anna likes dancing.
E|gern|gern|Ich trinke gernst Tee.|gernst|gern|Я люблю пить чай.|I like drinking tea.
P|gern|gern|Fährst du ___ Fahrrad?|gern|gernst;lieb;gerner|Ты любишь кататься на велосипеде?|Do you like cycling?
O|gern|gern|die Kinder — malen — gern|Die Kinder malen gern.||Дети — рисовать — любят. — Дети любят рисовать.|The children — paint — like. — The children like painting.
P|gern|gern|Ich höre ___ Musik.|gern|gernst;gernen;lieb|Я люблю слушать музыку.|I like listening to music.
P|gern|gern|Er ___ gern Kaffee.|trinkt|trinken;trinkst;getrunken|Он любит пить кофе.|He likes drinking coffee.
P|nicht gern|nicht gern|Ich koche ___. Das ist langweilig.|nicht gern|kein gern;gern nicht;nicht lieber|Я не люблю готовить. Это скучно.|I don't like cooking. It's boring.
P|nicht gern|nicht gern|Er fährt ___ Auto.|nicht gern|kein gern;gern nicht;nein gern|Он не любит водить машину.|He doesn't like driving.
P|nicht gern|nicht gern|Ich stehe ___ früh auf.|nicht gern|kein gern;gern nicht;nein gern|Я не люблю рано вставать.|I don't like getting up early.
E|nicht gern|nicht gern|Wir putzen kein gern.|kein|nicht|Мы не любим убираться.|We don't like cleaning.
O|nicht gern|nicht gern|ich — bügeln — nicht gern|Ich bügle nicht gern.||Я — гладить — не люблю. — Я не люблю гладить.|I — iron — don't like. — I don't like ironing.
P|nicht gern|nicht gern|Meine Tochter isst ___ Gemüse.|nicht gern|kein gern;gern kein;keine gern|Моя дочь не любит есть овощи.|My daughter doesn't like eating vegetables.
T|nicht gern|nicht gern|Lernst du ___ Grammatik? — Nein, nicht so gern.|gern||Ты любишь учить грамматику? — Нет, не очень.|Do you like learning grammar? — No, not really.
O|nicht gern|nicht gern|Tom — fliegen — nicht gern|Tom fliegt nicht gern.||Том — летать — не любит. — Том не любит летать.|Tom — fly — doesn't like. — Tom doesn't like flying.
E|nicht gern|nicht gern|Sie wartet nein gern.|nein|nicht|Она не любит ждать.|She doesn't like waiting.
P|nicht gern|nicht gern|Ich gehe nicht ___ zum Arzt.|gern|lieber;am liebsten;gernst|Я не люблю ходить к врачу.|I don't like going to the doctor.
O|nicht gern|nicht gern|wir — einkaufen — nicht gern|Wir kaufen nicht gern ein.||Мы — делать покупки — не любим. — Мы не любим ходить по магазинам.|We — shop — don't like. — We don't like shopping.
T|nicht gern|nicht gern|Ich telefoniere ___ gern. (−)|nicht||Я не люблю говорить по телефону.|I don't like talking on the phone.
P|lieber|lieber|Ich trinke gern Tee, aber ___ Kaffee.|lieber|gerner;liebster;mehr gern|Я люблю чай, но кофе больше.|I like tea, but I prefer coffee.
P|lieber|lieber|Fährst du ___ mit dem Bus oder mit dem Rad?|lieber|gerner;liebster;mehr gern|Ты предпочитаешь автобус или велосипед?|Do you prefer the bus or the bike?
T|lieber|lieber|Ich gehe gern ins Kino, aber noch ___ ins Theater.|lieber||Я люблю кино, но театр ещё больше.|I like the cinema, but I like the theatre even more.
E|lieber|lieber|Ich esse gerner Reis als Nudeln.|gerner|lieber|Я больше люблю рис, чем макароны.|I prefer rice to pasta.
O|lieber|lieber|Tee oder Kaffee? — ich — Tee — lieber|Ich trinke lieber Tee.|Tee trinke ich lieber.|Чай или кофе? — я — чай — лучше. — Я лучше выпью чай.|Tea or coffee? — I — tea — rather. — I'd rather have tea.
P|lieber|lieber|Wir bleiben heute ___ zu Hause. Es regnet.|lieber|gerner;liebsten;gernst|Сегодня мы лучше останемся дома. Идёт дождь.|We'd rather stay at home today. It's raining.
T|lieber|lieber|Was machst du ___: lesen oder fernsehen?|lieber||Что ты больше любишь: читать или смотреть телевизор?|What do you prefer: reading or watching TV?
O|lieber|lieber|Meer oder Berge? — wir — ans Meer — fahren — lieber|Wir fahren lieber ans Meer.||Море или горы? — мы — на море — ехать — лучше. — Мы лучше поедем на море.|Sea or mountains? — we — to the sea — go — rather. — We'd rather go to the seaside.
E|lieber|lieber|Er spielt gerner Tennis als Fußball.|gerner|lieber|Он больше любит теннис, чем футбол.|He prefers tennis to football.
P|lieber|lieber|Ich schreibe nicht gern Mails, ich telefoniere ___.|lieber|gerner;am lieber;liebsten|Я не люблю писать письма, лучше позвоню.|I don't like writing emails, I'd rather phone.
O|lieber|lieber … als|Bus oder Zug? — sie — Zug — lieber|Sie fährt lieber mit dem Zug.||Автобус или поезд? — она — поезд — лучше. — Она предпочитает поезд.|Bus or train? — she — train — rather. — She prefers the train.
T|lieber|lieber|Ich esse gern Fleisch, aber Fisch esse ich ___. (gern → ?)|lieber||Я люблю мясо, но рыбу люблю больше.|I like meat, but I prefer fish.
P|lieber|lieber|Möchtest du ___ Wasser oder Saft?|lieber|gerner;liebst;gernst|Ты бы лучше воды или сока?|Would you rather have water or juice?
P|am liebsten|am liebsten|___ trinke ich Saft.|Am liebsten|Am lieber;Liebsten;Am gernsten|Больше всего я люблю сок.|I like juice best of all.
P|am liebsten|am liebsten|Was isst du ___?|am liebsten|am lieber;am gernsten;liebste|Что ты любишь есть больше всего?|What do you like eating most?
T|am liebsten|am liebsten|Ich spiele gern Tennis, lieber Fußball und ___ Basketball.|am liebsten||Я люблю теннис, больше — футбол, а больше всего — баскетбол.|I like tennis, I prefer football and I like basketball best.
E|am liebsten|am liebsten|Am gernsten lese ich Krimis.|gernsten|liebsten|Больше всего я люблю читать детективы.|I like reading crime novels best.
O|am liebsten|am liebsten|Lieblingsessen: Pizza — ich — am liebsten|Am liebsten esse ich Pizza.|Ich esse am liebsten Pizza.|Любимая еда: пицца — я — больше всего. — Больше всего я люблю пиццу.|Favourite food: pizza — I — best. — I like pizza best.
P|am liebsten|am liebsten|Im Urlaub schlafe ich ___ lange.|am liebsten|am lieber;liebster;am gernsten|В отпуске больше всего я люблю долго спать.|On holiday what I like best is sleeping in.
P|am liebsten|am liebsten|Wohin fährst du ___ in den Urlaub?|am liebsten|am lieber;am gernsten;liebste|Куда ты больше всего любишь ездить в отпуск?|Where do you like going on holiday most?
O|am liebsten|am liebsten|Lieblingsfarbe: Blau — er — am liebsten — trägt|Er trägt am liebsten Blau.|Am liebsten trägt er Blau.|Любимый цвет: синий — он — больше всего — носит. — Больше всего он любит носить синее.|Favourite colour: blue — he — best — wears. — He likes wearing blue best.
E|am liebsten|am liebsten|Wir gehen am lieber in den Park.|lieber|liebsten|Больше всего мы любим ходить в парк.|We like going to the park best.
P|am liebsten|am liebsten|Was machst du ___ am Wochenende?|am liebsten|am lieber;liebsten;am gernsten|Что ты больше всего любишь делать на выходных?|What do you like doing best at the weekend?
T|am liebsten|am liebsten|Ich trinke gern Tee, lieber Kakao, aber ___ heiße Schokolade.|am liebsten||Я люблю чай, больше какао, а больше всего — горячий шоколад.|I like tea, I prefer cocoa, but I like hot chocolate best.
O|am liebsten|am liebsten|Lieblingsfach: Mathe — die Kinder — am liebsten — lernen|Die Kinder lernen am liebsten Mathe.|Am liebsten lernen die Kinder Mathe.|Любимый предмет: математика — дети — больше всего — учить. — Дети больше всего любят математику.|Favourite subject: maths — the children — best — learn. — The children like maths best.
"""
TAB = lambda h: table(h[:2], [["+", "Ich esse <b>gern</b> Fisch."], ["−", "Ich koche <b>nicht gern</b>."], ["++", "Ich trinke <b>lieber</b> Kaffee (als Tee)."], ["+++", "<b>Am liebsten</b> trinke ich Saft."]])
def B(lang):
    t = {"ru": ["", "Пример"], "de": ["", "Beispiel"], "en": ["", "Example"]}[lang]
    if lang == "ru":
        return ("<p>«Люблю что-то <i>делать</i>» по-немецки = глагол + <b>gern</b>: Ich schwimme gern. Не люблю → <b>nicht gern</b>. Предпочитаю → <b>lieber</b>. Больше всего → <b>am liebsten</b>. "
                "Эти слова стоят после глагола (или <b>am liebsten</b> — в начале, тогда глагол сразу за ним).</p>" + TAB(t),
                ["Люблю делать → глагол + <b>gern</b>.", "Не люблю → <b>nicht gern</b> (не «kein gern»).", "Больше → <b>lieber</b> (не «gerner», не «mehr gern»).", "Больше всего → <b>am liebsten</b>."],
                [("Ich esse gern Fisch.", "Я люблю рыбу."), ("Ich koche nicht gern.", "Я не люблю готовить."), ("Ich trinke lieber Kaffee.", "Я лучше выпью кофе."), ("Am liebsten trinke ich Saft.", "Больше всего я люблю сок.")],
                ["✗ Ich <b>gern tanze</b> → ✓ Ich <b>tanze gern</b>", "✗ <b>kein</b> gern → ✓ <b>nicht</b> gern", "✗ <b>gerner</b> / mehr gern → ✓ <b>lieber</b>", "✗ am <b>gernsten</b> / am lieber → ✓ am <b>liebsten</b>"])
    if lang == "de":
        return ("<p>Verb + <b>gern</b>: Ich schwimme gern. Negativ: <b>nicht gern</b>. Vergleich: <b>lieber</b>. Nummer 1: <b>am liebsten</b>. Sie stehen nach dem Verb (am liebsten oft auf Position 1).</p>" + TAB(t),
                ["Verb + <b>gern</b>.", "<b>nicht gern</b>.", "<b>lieber</b> (nicht „gerner“).", "<b>am liebsten</b>."],
                [("Ich esse gern Fisch.", ""), ("Ich koche nicht gern.", ""), ("Ich trinke lieber Kaffee.", ""), ("Am liebsten trinke ich Saft.", "")],
                ["✗ Ich <b>gern tanze</b> → ✓ Ich <b>tanze gern</b>", "✗ <b>kein</b> gern → ✓ <b>nicht</b> gern", "✗ <b>gerner</b> → ✓ <b>lieber</b>", "✗ am <b>gernsten</b> → ✓ am <b>liebsten</b>"])
    return ("<p>\"I like <i>doing</i> something\" in German = verb + <b>gern</b>: Ich schwimme gern. Don't like → <b>nicht gern</b>. Prefer → <b>lieber</b>. Like best → <b>am liebsten</b>. "
            "These words come after the verb (or <b>am liebsten</b> comes first, with the verb right after it).</p>" + TAB(t),
            ["Like doing → verb + <b>gern</b>.", "Don't like → <b>nicht gern</b> (not \"kein gern\").", "Prefer → <b>lieber</b> (not \"gerner\", not \"mehr gern\").", "Like best → <b>am liebsten</b>."],
            [("Ich esse gern Fisch.", "I like eating fish."), ("Ich koche nicht gern.", "I don't like cooking."), ("Ich trinke lieber Kaffee.", "I prefer coffee."), ("Am liebsten trinke ich Saft.", "I like juice best.")],
            ["✗ Ich <b>gern tanze</b> → ✓ Ich <b>tanze gern</b>", "✗ <b>kein</b> gern → ✓ <b>nicht</b> gern", "✗ <b>gerner</b> / mehr gern → ✓ <b>lieber</b>", "✗ am <b>gernsten</b> / am lieber → ✓ am <b>liebsten</b>"])

RULE = rule(ELS, T, "Ich esse gern Fisch.", {l: B(l) for l in ("ru", "de", "en")})
