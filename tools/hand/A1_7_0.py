# A1.7.0 Modalverben: können, müssen, wollen
from _lib import rule, note, table

ELS = {
 "können": note("Умею / могу / есть возможность → <b>können</b>: ich <b>kann</b>, du <b>kannst</b>, wir können.", "Fähigkeit / Möglichkeit → <b>können</b>: ich kann, du kannst.", "Can / be able to → <b>können</b>: ich <b>kann</b>, du <b>kannst</b>, wir können."),
 "müssen": note("Надо, обязан → <b>müssen</b>: ich <b>muss</b>, du <b>musst</b>, wir müssen.", "Notwendigkeit → <b>müssen</b>: ich muss, du musst.", "Have to, must → <b>müssen</b>: ich <b>muss</b>, du <b>musst</b>, wir müssen."),
 "wollen": note("Хочу (план, желание) → <b>wollen</b>: ich <b>will</b>, du <b>willst</b>, wir wollen.", "Wunsch / Plan → <b>wollen</b>: ich will, du willst.", "Want to (a plan or wish) → <b>wollen</b>: ich <b>will</b>, du <b>willst</b>, wir wollen."),
 "Infinitiv": note("Модальный на 2-м месте, второй глагол — <b>Infinitiv</b> в конце: Ich muss heute <b>arbeiten</b>.", "Modalverb auf Position 2, <b>Infinitiv</b> am Ende.", "The modal in position 2, the second verb (<b>Infinitiv</b>) at the end: Ich muss heute <b>arbeiten</b>."),
}
T = """
P|können|ich kann|Ich ___ gut schwimmen.|kann|könne;kannt;können|Я хорошо плаваю.|I can swim well.
P|können|du kannst|___ du mir helfen?|Kannst|Kann;Könnst;Kannt|Ты можешь мне помочь?|Can you help me?
T|können|er kann|Mein Sohn ___ schon lesen. (können)|kann||Мой сын уже умеет читать.|My son can already read.
E|können|er kann|Sie kannt sehr gut kochen.|kannt|kann|Она очень хорошо готовит.|She can cook very well.
P|können|wir können|Wir ___ heute nicht kommen.|können|kann;könnt;kannen|Мы сегодня не можем прийти.|We can't come today.
T|können|ihr könnt|___ ihr Deutsch sprechen? (können)|Könnt||Вы говорите по-немецки?|Can you (all) speak German?
O|können|ich kann|ich — Gitarre — spielen|Ich kann Gitarre spielen.||Я — гитара — играть. — Я умею играть на гитаре.|I — guitar — play. — I can play the guitar.
E|können|wir können|Wir kann morgen ins Kino gehen.|kann|können|Мы можем завтра пойти в кино.|We can go to the cinema tomorrow.
P|können|Sie können|___ Sie bitte langsamer sprechen?|Können|Kann;Könnt;Kannst|Не могли бы вы говорить медленнее?|Could you speak more slowly, please?
T|können|du kannst|Du ___ hier parken. (können)|kannst||Ты можешь здесь припарковаться.|You can park here.
P|können|man kann|Im Park ___ man gut joggen.|kann|kannst;können;könnt|В парке хорошо бегать.|You can jog nicely in the park.
O|können|du kannst|du — heute — früher gehen|Du kannst heute früher gehen.|Heute kannst du früher gehen.|Ты — сегодня — раньше уйти. — Ты можешь сегодня уйти раньше.|You — today — leave earlier. — You can leave earlier today.
T|können|ich kann|Leider ___ ich nicht tanzen. (können)|kann||К сожалению, я не умею танцевать.|Unfortunately I can't dance.
P|müssen|ich muss|Ich ___ heute arbeiten.|muss|müsse;musst;müssen|Мне сегодня надо работать.|I have to work today.
P|müssen|du musst|Du ___ mehr lernen.|musst|muss;müsst;müssen|Тебе нужно больше учиться.|You have to study more.
T|müssen|er muss|Er ___ um sechs aufstehen. (müssen)|muss||Ему надо вставать в шесть.|He has to get up at six.
E|müssen|er muss|Sie musst heute einkaufen.|musst|muss|Ей сегодня надо сходить за покупками.|She has to do the shopping today.
P|müssen|wir müssen|Wir ___ jetzt gehen, der Bus kommt.|müssen|muss;müsst;mussen|Нам пора идти, автобус идёт.|We have to go now, the bus is coming.
T|müssen|ihr müsst|___ ihr morgen arbeiten? (müssen)|Müsst||Вам завтра надо работать?|Do you (all) have to work tomorrow?
O|müssen|ich muss|ich — zum Arzt — gehen|Ich muss zum Arzt gehen.||Я — к врачу — идти. — Мне нужно к врачу.|I — to the doctor — go. — I have to go to the doctor.
E|müssen|wir müssen|Wir muss die Miete bezahlen.|muss|müssen|Нам нужно заплатить за квартиру.|We have to pay the rent.
P|müssen|Sie müssen|Frau Klein, Sie ___ hier unterschreiben.|müssen|muss;müsst;musst|Госпожа Кляйн, вам нужно здесь расписаться.|Mrs Klein, you have to sign here.
T|müssen|du musst|Du ___ nicht kommen, wenn du krank bist. (müssen)|musst||Тебе не обязательно приходить, если ты болен.|You don't have to come if you're ill.
P|müssen|man muss|In Deutschland ___ man den Müll trennen.|muss|müssen;musst;müsst|В Германии надо сортировать мусор.|In Germany you have to separate your rubbish.
O|müssen|wir müssen|wir — heute — die Wohnung — putzen|Wir müssen heute die Wohnung putzen.|Heute müssen wir die Wohnung putzen.;Wir müssen die Wohnung heute putzen.|Мы — сегодня — квартиру — убрать. — Нам нужно сегодня убрать квартиру.|We — today — the flat — clean. — We have to clean the flat today.
T|müssen|ich muss|Ich ___ noch die Hausaufgaben machen. (müssen)|muss||Мне ещё надо сделать домашнее задание.|I still have to do my homework.
P|wollen|ich will|Ich ___ Deutsch lernen.|will|wolle;willst;wollt|Я хочу учить немецкий.|I want to learn German.
P|wollen|du willst|Was ___ du heute machen?|willst|will;wollst;wollt|Что ты хочешь сегодня делать?|What do you want to do today?
T|wollen|er will|Tom ___ Arzt werden. (wollen)|will||Том хочет стать врачом.|Tom wants to become a doctor.
E|wollen|er will|Sie willt ein neues Auto kaufen.|willt|will|Она хочет купить новую машину.|She wants to buy a new car.
P|wollen|wir wollen|Wir ___ im Sommer nach Italien fahren.|wollen|will;wollt;willen|Летом мы хотим поехать в Италию.|We want to go to Italy in the summer.
T|wollen|ihr wollt|___ ihr mitkommen? (wollen)|Wollt||Вы хотите пойти с нами?|Do you (all) want to come along?
O|wollen|ich will|ich — heute Abend — kochen|Ich will heute Abend kochen.|Heute Abend will ich kochen.|Я — сегодня вечером — готовить. — Я хочу сегодня вечером приготовить ужин.|I — this evening — cook. — I want to cook this evening.
E|wollen|wir wollen|Wir will heute grillen.|will|wollen|Мы хотим сегодня жарить шашлыки.|We want to have a barbecue today.
P|wollen|sie wollen|Die Kinder ___ draußen spielen.|wollen|will;wollt;willst|Дети хотят играть на улице.|The children want to play outside.
T|wollen|du willst|___ du einen Kaffee? (wollen)|Willst||Хочешь кофе?|Do you want a coffee?
P|wollen|Sie wollen|___ Sie heute bezahlen?|Wollen|Will;Wollt;Willst|Вы хотите заплатить сегодня?|Do you want to pay today?
O|wollen|er will|er — nach Berlin — umziehen|Er will nach Berlin umziehen.||Он — в Берлин — переехать. — Он хочет переехать в Берлин.|He — to Berlin — move. — He wants to move to Berlin.
T|wollen|ich will|Ich ___ jetzt nicht reden. (wollen)|will||Я сейчас не хочу разговаривать.|I don't want to talk now.
P|Infinitiv|Infinitiv am Ende|Ich muss heute lange ___.|arbeiten|arbeite;arbeitet;gearbeitet|Мне сегодня надо долго работать.|I have to work late today.
P|Infinitiv|Infinitiv am Ende|Kannst du mich morgen ___?|anrufen|rufst an;anrufst;angerufen|Ты можешь позвонить мне завтра?|Can you call me tomorrow?
T|Infinitiv|Infinitiv am Ende|Wir wollen am Samstag ___. (einkaufen)|einkaufen||Мы хотим в субботу сходить за покупками.|We want to go shopping on Saturday.
E|Infinitiv|Infinitiv am Ende|Er kann sehr gut singt.|singt|singen|Он очень хорошо поёт.|He can sing very well.
O|Infinitiv|Infinitiv am Ende|müssen — du — morgen — früh aufstehen|Du musst morgen früh aufstehen.|Morgen musst du früh aufstehen.|Надо — ты — завтра — рано встать. — Тебе надо завтра рано встать.|Must — you — tomorrow — get up early. — You have to get up early tomorrow.
P|Infinitiv|Infinitiv am Ende|Willst du mit uns ins Kino ___?|gehen|gehst;gegangen;geht|Хочешь пойти с нами в кино?|Do you want to go to the cinema with us?
E|Infinitiv|Infinitiv am Ende|Ich muss heute meine Mutter besuche.|besuche|besuchen|Мне сегодня надо навестить маму.|I have to visit my mother today.
T|Infinitiv|Infinitiv am Ende|Ihr könnt hier ___. (warten)|warten||Вы можете подождать здесь.|You (all) can wait here.
O|Infinitiv|Infinitiv am Ende|wollen — wir — heute — Pizza — essen|Wir wollen heute Pizza essen.|Heute wollen wir Pizza essen.|Хотеть — мы — сегодня — пиццу — есть. — Мы хотим сегодня поесть пиццу.|Want — we — today — pizza — eat. — We want to eat pizza today.
P|Infinitiv|Infinitiv am Ende|Er muss jeden Tag eine Tablette ___.|nehmen|nimmt;genommen;nehme|Ему нужно каждый день принимать таблетку.|He has to take a tablet every day.
T|Infinitiv|Infinitiv am Ende|Kann ich mit Karte ___? (bezahlen)|bezahlen||Можно заплатить картой?|Can I pay by card?
P|Infinitiv|Infinitiv am Ende|Wir wollen ein Haus ___.|kaufen|kaufen wir;kauft;gekauft|Мы хотим купить дом.|We want to buy a house.
"""
TAB = lambda h: table(["", "können", "müssen", "wollen"], [["ich", "<b>kann</b>", "<b>muss</b>", "<b>will</b>"], ["du", "<b>kannst</b>", "<b>musst</b>", "<b>willst</b>"], ["er / sie / es / man", "<b>kann</b>", "<b>muss</b>", "<b>will</b>"], ["wir / sie / Sie", "können", "müssen", "wollen"], ["ihr", "könnt", "müsst", "wollt"]])
def B(lang):
    if lang == "ru":
        return ("<p>Модальные глаголы: <b>können</b> — мочь, уметь; <b>müssen</b> — быть должным, надо; <b>wollen</b> — хотеть. "
                "В единственном числе меняется гласная, а у ich и er/sie/es <b>нет окончания</b>: ich kann, er kann. Модальный на 2-м месте, второй глагол — <b>Infinitiv</b> в конце.</p>" + TAB(None),
                ["Умею / могу → können. Надо → müssen. Хочу → wollen.", "ich и er — одинаково и без -t: ich <b>muss</b>, er <b>muss</b>.", "Второй глагол — в конце и без изменений: Ich kann gut <b>schwimmen</b>.", "wir / sie / Sie — как инфинитив: wir können, müssen, wollen."],
                [("Ich muss heute arbeiten.", "Мне сегодня надо работать."), ("Kannst du mir helfen?", "Ты можешь мне помочь?"), ("Wir wollen nach Italien fahren.", "Мы хотим поехать в Италию."), ("Er kann gut kochen.", "Он хорошо готовит.")],
                ["✗ sie <b>kannt</b> → ✓ sie <b>kann</b>", "✗ wir <b>kann</b> → ✓ wir <b>können</b>", "✗ Er kann gut <b>singt</b> → ✓ … <b>singen</b>", "✗ sie <b>willt</b> → ✓ sie <b>will</b>"])
    if lang == "de":
        return ("<p><b>können</b> — Fähigkeit/Möglichkeit, <b>müssen</b> — Notwendigkeit, <b>wollen</b> — Wunsch/Plan. Im Singular Vokalwechsel, ich und er/sie/es <b>ohne Endung</b>. Modalverb auf Position 2, <b>Infinitiv</b> am Ende.</p>" + TAB(None),
                ["können / müssen / wollen.", "ich = er: ich muss, er muss.", "Infinitiv am Ende.", "wir / sie / Sie = Infinitivform."],
                [("Ich muss heute arbeiten.", ""), ("Kannst du mir helfen?", ""), ("Wir wollen nach Italien fahren.", ""), ("Er kann gut kochen.", "")],
                ["✗ sie <b>kannt</b> → ✓ sie <b>kann</b>", "✗ wir <b>kann</b> → ✓ wir <b>können</b>", "✗ Er kann gut <b>singt</b> → ✓ … <b>singen</b>", "✗ sie <b>willt</b> → ✓ sie <b>will</b>"])
    return ("<p>Modal verbs: <b>können</b> — can, be able to; <b>müssen</b> — must, have to; <b>wollen</b> — want to. "
            "In the singular the vowel changes, and ich and er/sie/es have <b>no ending</b>: ich kann, er kann. The modal goes in position 2, the second verb (<b>Infinitiv</b>) at the end.</p>" + TAB(None),
            ["Can → können. Have to → müssen. Want to → wollen.", "ich and er are the same, no -t: ich <b>muss</b>, er <b>muss</b>.", "The second verb goes at the end, unchanged: Ich kann gut <b>schwimmen</b>.", "wir / sie / Sie look like the infinitive: wir können, müssen, wollen."],
            [("Ich muss heute arbeiten.", "I have to work today."), ("Kannst du mir helfen?", "Can you help me?"), ("Wir wollen nach Italien fahren.", "We want to go to Italy."), ("Er kann gut kochen.", "He can cook well.")],
            ["✗ sie <b>kannt</b> → ✓ sie <b>kann</b>", "✗ wir <b>kann</b> → ✓ wir <b>können</b>", "✗ Er kann gut <b>singt</b> → ✓ … <b>singen</b>", "✗ sie <b>willt</b> → ✓ sie <b>will</b>"])

RULE = rule(ELS, T, "Ich muss heute arbeiten.", {l: B(l) for l in ("ru", "de", "en")})
