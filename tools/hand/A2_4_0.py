# A2.4.0 Nebensätze mit wenn
from _lib import rule, note, table

ELS = {
 "wenn": note("«Если» или «когда (каждый раз)» → <b>wenn</b> (не weil, не dass).", "Bedingung oder „jedes Mal, wenn“ → <b>wenn</b> (nicht weil, nicht dass).", "Condition or \"whenever\" → <b>wenn</b> (not weil, not dass)."),
 "Ende": note("В части с wenn изменяемый глагол — <b>в конце</b>.", "Im wenn-Satz steht das konjugierte Verb <b>am Ende</b>.", "In the wenn clause the conjugated verb goes <b>at the end</b>."),
 "Hauptsatz": note("Если wenn-часть стоит первой, главная часть начинается <b>с глагола</b>: Wenn …, <b>bleiben</b> wir …", "Steht der wenn-Satz vorn, beginnt der <b>Hauptsatz</b> mit dem Verb: Wenn …, <b>bleiben</b> wir …", "If the wenn clause comes first, the main clause (Hauptsatz) starts <b>with the verb</b>: Wenn …, <b>bleiben</b> wir …"),
}
C = "weil;dass;ob"
T = f"""
P|wenn|Bedingung|___ es regnet, bleiben wir zu Hause.|Wenn|Wann;Dass;Ob|Если идёт дождь, мы остаёмся дома.|If it rains, we stay at home.
P|wenn|jedes Mal|Ich lese, ___ die Kinder schlafen.|wenn|wann;dass;ob|Я читаю, когда дети спят.|I read when the children are asleep.
T|wenn|Bedingung|___ du Zeit hast, ruf mich an!||Если будет время, позвони мне!|If you have time, call me!
E|wenn|jedes Mal|Immer wann ich krank bin, gehe ich zum Arzt.|wann|wenn|Каждый раз, когда я болею, я иду к врачу.|Whenever I'm ill, I go to the doctor.
P|wenn|jedes Mal|___ ich nach Hause komme, trinke ich einen Tee.|Wenn|Weil;Dass;Ob|Когда я прихожу домой, я пью чай.|When I get home, I have a cup of tea.
T|wenn|Bedingung|Wir gehen spazieren, ___ das Wetter schön ist.||Мы пойдём гулять, если будет хорошая погода.|We'll go for a walk if the weather is nice.
P|wenn|Bedingung|___ du Hilfe brauchst, sag Bescheid.|Wenn|Weil;Dass;Ob|Если нужна помощь, скажи.|If you need help, let me know.
E|wenn|jedes Mal|Ich bin immer müde, dass ich Nachtschicht habe.|dass|wenn|Я всегда уставший, когда работаю в ночную смену.|I'm always tired when I work the night shift.
P|wenn|Bedingung|Ich komme mit, ___ ich nicht arbeiten muss.|wenn|wann;dass;ob|Я пойду с вами, если мне не надо будет работать.|I'll come along if I don't have to work.
T|wenn|jedes Mal|___ ich Kopfschmerzen habe, nehme ich eine Tablette.||Когда у меня болит голова, я принимаю таблетку.|When I have a headache, I take a tablet.
P|wenn|Bedingung|Was machst du, ___ der Bus nicht kommt?|wenn|wann;dass;ob|Что ты будешь делать, если автобус не придёт?|What will you do if the bus doesn't come?
P|wenn|jedes Mal|___ die Schule zu Ende ist, holt Oma die Kinder ab.|Wenn|Wann;Dass;Ob|Когда заканчиваются уроки, бабушка забирает детей.|When school finishes, grandma picks up the children.
T|wenn|Bedingung|Du bekommst Rabatt, ___ du Student bist.||Ты получаешь скидку, если ты студент.|You get a discount if you're a student.
E|wenn|Bedingung|Ob du willst, können wir morgen ins Kino gehen.|Ob|Wenn|Если хочешь, мы можем завтра пойти в кино.|If you like, we can go to the cinema tomorrow.
P|wenn|jedes Mal|Er singt immer, ___ er duscht.|wenn|{C}|Он всегда поёт, когда принимает душ.|He always sings when he's in the shower.
T|Ende|wenn … Verb|Wenn es morgen nicht ___, fahren wir an den See. (regnen)|regnet||Если завтра не будет дождя, поедем на озеро.|If it doesn't rain tomorrow, we'll go to the lake.
P|Ende|wenn … Verb|Wenn ich Zeit ___, lese ich gern.|habe|habt;haben;hat|Когда у меня есть время, я люблю читать.|When I have time, I like reading.
O|Ende|wenn … Verb|Bedingung: Du hast Fragen.|Ruf mich an, wenn du Fragen hast.|Wenn du Fragen hast, ruf mich an.|Условие: у тебя вопросы. — Позвони, если будут вопросы.|Condition: you have questions. — Call me if you have questions.
O|Ende|wenn … Verb|Bedingung: Ich habe Urlaub.|Wenn ich Urlaub habe, fahre ich nach Polen.|Ich fahre nach Polen, wenn ich Urlaub habe.|Когда у меня отпуск, я еду в Польшу.|When I'm on holiday, I go to Poland.
P|Ende|wenn … Verb|Ich helfe dir, wenn du mich ___.|brauchst|brauchen;braucht;gebraucht|Я помогу тебе, если я тебе нужен.|I'll help you if you need me.
T|Ende|wenn … Verb|Wenn du müde ___, geh ins Bett. (sein)|bist||Если ты устал, ложись спать.|If you're tired, go to bed.
O|Ende|wenn … Verb|Bedingung: Das Wetter ist schön.|Wir grillen, wenn das Wetter schön ist.|Wenn das Wetter schön ist, grillen wir.|Условие: хорошая погода. — Мы жарим шашлыки, если погода хорошая.|Condition: the weather is nice. — We have a barbecue if the weather is nice.
P|Ende|wenn … Modalverb|Wenn du willst, ___ wir zusammen lernen.|können|könnt;kann;gekonnt|Если хочешь, можем поучиться вместе.|If you like, we can study together.
T|Ende|wenn … Modalverb|Ich bleibe zu Hause, wenn ich arbeiten ___. (müssen)|muss||Я остаюсь дома, если мне нужно работать.|I stay at home if I have to work.
O|Ende|wenn … Verb|Wann trinkst du Kaffee?|Ich trinke Kaffee, wenn ich müde bin.|Wenn ich müde bin, trinke ich Kaffee.|Когда ты пьёшь кофе? — Когда устаю.|When do you drink coffee? — When I'm tired.
P|Ende|wenn … trennbar|Wenn der Zug ___, rufe ich dich an.|ankommt|kommt an;ankommen;angekommen|Когда поезд прибудет, я тебе позвоню.|When the train arrives, I'll call you.
T|Ende|wenn … trennbar|Wenn du ___, bring bitte Brot mit. (einkaufen)|einkaufst||Если пойдёшь за покупками, принеси хлеба.|If you go shopping, bring some bread.
O|Ende|wenn … Verb|Bedingung: Du hast Hunger.|Iss etwas, wenn du Hunger hast.|Wenn du Hunger hast, iss etwas.|Условие: ты голоден. — Поешь, если голоден.|Condition: you're hungry. — Eat something if you're hungry.
O|Ende|wenn … Verb|Bedingung: Es ist warm.|Ich gehe schwimmen, wenn es warm ist.|Wenn es warm ist, gehe ich schwimmen.|Я хожу плавать, когда тепло.|I go swimming when it's warm.
P|Ende|wenn … Verb|Wenn die Kinder ___, ist es endlich ruhig.|schlafen|schläft;geschlafen;schlafe|Когда дети спят, наконец тихо.|When the children are asleep, it's finally quiet.
P|Hauptsatz|Wenn …, Verb …|Wenn es regnet, ___ wir zu Hause.|bleiben|wir bleiben;bleibt;geblieben|Если идёт дождь, мы остаёмся дома.|If it rains, we stay at home.
P|Hauptsatz|Wenn …, Verb …|Wenn ich Zeit habe, ___ ich.|lese|ich lese;lesen;gelesen|Когда у меня есть время, я читаю.|When I have time, I read.
O|Hauptsatz|Wenn …, Verb …|Erst die Bedingung, dann das Ergebnis.|Wenn ich Zeit habe, komme ich.||Сначала условие, потом результат. — Если будет время, я приду.|First the condition, then the result. — If I have time, I'll come.
O|Hauptsatz|Wenn …, Verb …|Bedingung zuerst: Ich bin müde.|Wenn ich müde bin, trinke ich Kaffee.||Когда я устаю, я пью кофе.|When I'm tired, I drink coffee.
T|Hauptsatz|Wenn …, Verb …|Wenn das Wetter schön ist, ___ wir an den See. (fahren)|fahren||Если погода хорошая, мы едем на озеро.|If the weather is nice, we go to the lake.
O|Hauptsatz|Wenn …, Verb …|Bedingung zuerst: Du hast Fragen.|Wenn du Fragen hast, ruf mich an.||Сначала условие: у тебя вопросы. — Если будут вопросы, позвони.|Condition first: you have questions. — If you have questions, call me.
P|Hauptsatz|Wenn …, Verb …|Wenn ich Kopfschmerzen habe, ___ ich eine Tablette.|nehme|ich nehme;nehmen;genommen|Когда у меня болит голова, я принимаю таблетку.|When I have a headache, I take a tablet.
T|Hauptsatz|Wenn …, Verb …|Wenn du Hilfe brauchst, ___ mir Bescheid. (sagen, du)|sag|sage|Если нужна помощь, скажи мне.|If you need help, let me know.
O|Hauptsatz|Wenn …, Verb …|Bedingung zuerst: Der Zug kommt an.|Wenn der Zug ankommt, rufe ich dich an.||Сначала условие: поезд прибывает. — Когда поезд прибудет, я тебе позвоню.|Condition first: the train arrives. — When the train arrives, I'll call you.
P|Hauptsatz|Wenn …, Verb …|Wenn es kalt ist, ___ drinnen.|bleiben wir|wir bleiben;bleibt wir;wir bleibt|Когда холодно, мы остаёмся внутри.|When it's cold, we stay inside.
P|Hauptsatz|Wenn …, Verb …|Wenn du willst, ___ wir morgen ins Kino.|gehen|wir gehen;geht;gegangen|Если хочешь, завтра пойдём в кино.|If you like, we'll go to the cinema tomorrow.
O|Hauptsatz|Wenn …, Verb …|Bedingung zuerst: Ich bin krank.|Wenn ich krank bin, bleibe ich im Bett.||Сначала условие: я болею. — Когда я болею, я лежу в постели.|Condition first: I'm ill. — When I'm ill, I stay in bed.
T|Hauptsatz|Wenn …, Verb …|Wenn die Ampel rot ist, ___ man warten. (müssen)|muss||Когда горит красный, нужно ждать.|When the light is red, you have to wait.
P|Hauptsatz|Wenn …, Verb …|Wenn es dunkel wird, ___ wir das Licht an.|machen|wir machen;macht;gemacht|Когда темнеет, мы включаем свет.|When it gets dark, we turn the light on.
P|Hauptsatz|Wenn …, Verb …|Wenn ich Urlaub habe, ___ lange.|schlafe ich|ich schlafe;schläft ich;ich schlafen|Когда у меня отпуск, я долго сплю.|When I'm on holiday, I sleep late.
O|Hauptsatz|Wenn …, Verb …|Bedingung zuerst: Die Kinder schlafen.|Wenn die Kinder schlafen, lese ich.||Сначала условие: дети спят. — Когда дети спят, я читаю.|Condition first: the children are asleep. — When the children are asleep, I read.
T|Hauptsatz|Wenn …, Verb …|Wenn du nach Hause kommst, ___ wir. (essen)|essen||Когда ты придёшь домой, мы поедим.|When you get home, we'll eat.
P|wenn|wenn / weil|Ich bleibe heute zu Hause, ___ ich krank bin. (Grund)|weil|wenn;dass;ob|Сегодня я остаюсь дома, потому что болею. (причина)|I'm staying at home today because I'm ill. (reason)
P|wenn|wenn / weil|Ich bleibe immer zu Hause, ___ ich krank bin. (jedes Mal)|wenn|weil;dass;ob|Я всегда остаюсь дома, когда болею. (каждый раз)|I always stay at home when I'm ill. (every time)
O|wenn|wenn|Frage: Was machst du am Wochenende?|Wenn es schön ist, fahre ich Rad.|Ich fahre Rad, wenn es schön ist.|Что ты делаешь на выходных? — Если погода хорошая, катаюсь на велосипеде.|What do you do at the weekend? — If it's nice, I go cycling.
"""
TAB = lambda h: table(h, [["Ich lese,", "<b>wenn</b> die Kinder <b>schlafen</b>."], ["<b>Wenn</b> die Kinder <b>schlafen</b>,", "<b>lese</b> ich."], ["<b>Wenn</b> es <b>regnet</b>,", "<b>bleiben</b> wir zu Hause."]])
def B(lang):
    if lang == "ru":
        return ("<p><b>wenn</b> = «если» или «когда (каждый раз, когда)». В части с wenn изменяемый глагол уходит <b>в конец</b> (Ende). "
                "Если wenn-часть стоит <b>первой</b>, главная часть (Hauptsatz) начинается <b>с глагола</b>: Wenn es regnet, <b>bleiben</b> wir zu Hause. Между частями — запятая.</p>" + TAB(["Часть 1", "Часть 2"]),
                ["Условие или «каждый раз, когда» → <b>wenn</b>. Причина («потому что») → weil.", "После wenn — подлежащее, …, глагол в конце: wenn die Kinder <b>schlafen</b>.",
                 "Wenn-часть впереди? Тогда сразу после запятой — глагол: …, <b>lese</b> ich.", "Глагол встречается с глаголом через запятую: schlafen, lese."],
                [("Wenn es regnet, bleiben wir zu Hause.", "Если идёт дождь, мы остаёмся дома."), ("Ich lese, wenn die Kinder schlafen.", "Я читаю, когда дети спят."),
                 ("Wenn du Zeit hast, ruf mich an!", "Если будет время, позвони!"), ("Wenn der Zug ankommt, rufe ich dich an.", "Когда поезд прибудет, я тебе позвоню.")],
                ["✗ Wenn ich <b>habe</b> Urlaub → ✓ Wenn ich Urlaub <b>habe</b>", "✗ Wenn ich müde bin, <b>ich trinke</b> … → ✓ …, <b>trinke ich</b> …",
                 "✗ <b>Ob</b> du willst, … → ✓ <b>Wenn</b> du willst, …", "✗ <b>weil</b> для «каждый раз, когда» → ✓ <b>wenn</b>"])
    if lang == "de":
        return ("<p><b>wenn</b> nennt eine Bedingung oder „jedes Mal, wenn“. Im wenn-Satz steht das konjugierte Verb <b>am Ende</b>. "
                "Steht der wenn-Satz <b>vorn</b>, beginnt der <b>Hauptsatz</b> mit dem Verb: Wenn es regnet, <b>bleiben</b> wir zu Hause. Dazwischen steht ein Komma.</p>" + TAB(["Teil 1", "Teil 2"]),
                ["Bedingung oder „jedes Mal“ → <b>wenn</b>. Grund → weil.", "Nach wenn: Subjekt, …, Verb am Ende: wenn die Kinder <b>schlafen</b>.",
                 "wenn-Satz vorn? Dann kommt nach dem Komma sofort das Verb: …, <b>lese</b> ich.", "Verb, Komma, Verb: schlafen, lese."],
                [("Wenn es regnet, bleiben wir zu Hause.", ""), ("Ich lese, wenn die Kinder schlafen.", ""), ("Wenn du Zeit hast, ruf mich an!", ""), ("Wenn der Zug ankommt, rufe ich dich an.", "")],
                ["✗ Wenn ich <b>habe</b> Urlaub → ✓ Wenn ich Urlaub <b>habe</b>", "✗ Wenn ich müde bin, <b>ich trinke</b> … → ✓ …, <b>trinke ich</b> …",
                 "✗ <b>Ob</b> du willst, … → ✓ <b>Wenn</b> du willst, …", "✗ <b>weil</b> für „jedes Mal, wenn“ → ✓ <b>wenn</b>"])
    return ("<p><b>wenn</b> = \"if\" or \"whenever\". In the wenn clause the conjugated verb goes <b>to the end</b> (Ende). "
            "If the wenn clause comes <b>first</b>, the main clause (Hauptsatz) starts <b>with the verb</b>: Wenn es regnet, <b>bleiben</b> wir zu Hause. A comma goes between them.</p>" + TAB(["Part 1", "Part 2"]),
            ["A condition or \"every time\" → <b>wenn</b>. A reason (\"because\") → weil.", "After wenn: subject, …, verb at the end: wenn die Kinder <b>schlafen</b>.",
             "wenn clause first? Then the verb comes straight after the comma: …, <b>lese</b> ich.", "Verb, comma, verb: schlafen, lese."],
            [("Wenn es regnet, bleiben wir zu Hause.", "If it rains, we stay at home."), ("Ich lese, wenn die Kinder schlafen.", "I read when the children are asleep."),
             ("Wenn du Zeit hast, ruf mich an!", "If you have time, call me!"), ("Wenn der Zug ankommt, rufe ich dich an.", "When the train arrives, I'll call you.")],
            ["✗ Wenn ich <b>habe</b> Urlaub → ✓ Wenn ich Urlaub <b>habe</b>", "✗ Wenn ich müde bin, <b>ich trinke</b> … → ✓ …, <b>trinke ich</b> …",
             "✗ <b>Ob</b> du willst, … → ✓ <b>Wenn</b> du willst, …", "✗ <b>weil</b> for \"whenever\" → ✓ <b>wenn</b>"])

RULE = rule(ELS, T, "Wenn ich Zeit habe, lese ich.", {l: B(l) for l in ("ru", "de", "en")})
