# A1.5.1 gehen + Infinitiv
from _lib import rule, note, table

ELS = {
 "gehe": note("gehen спрягается: ich <b>gehe</b>, du gehst, er geht, wir gehen, ihr geht.", "gehen konjugieren: ich <b>gehe</b>, du gehst, er geht …", "gehen is conjugated: ich <b>gehe</b>, du gehst, er geht, wir gehen, ihr geht."),
 "schwimmen": note("Второй глагол — Infinitiv в <b>конце</b>, без изменений: Wir gehen heute <b>schwimmen</b>.", "Zweites Verb im Infinitiv am Ende: Wir gehen heute <b>schwimmen</b>.", "The second verb is an infinitive at the <b>end</b>, unchanged: Wir gehen heute <b>schwimmen</b>."),
 "Samstag": note("Время впереди → gehen сразу после него: Am <b>Samstag</b> gehen wir tanzen.", "Zeit auf Position 1 → gehen auf Position 2: Am <b>Samstag</b> gehen wir tanzen.", "Time first → gehen straight after it: Am <b>Samstag</b> gehen wir tanzen."),
}
T = """
P|gehe|ich gehe|Ich ___ heute einkaufen.|gehe|gehst;geht;gehen|Я сегодня иду за покупками.|I'm going shopping today.
P|gehe|du gehst|___ du mit uns schwimmen?|Gehst|Geht;Gehe;Gehen|Ты пойдёшь с нами плавать?|Are you coming swimming with us?
T|gehe|er geht|Mein Opa ___ jeden Tag spazieren. (gehen)|geht||Мой дедушка каждый день ходит гулять.|My grandad goes for a walk every day.
E|gehe|wir gehen|Wir geht am Freitag tanzen.|geht|gehen|В пятницу мы идём танцевать.|We're going dancing on Friday.
P|gehe|ihr geht|___ ihr heute Abend essen?|Geht|Gehst;Gehen;Gehe|Вы идёте сегодня вечером в ресторан?|Are you (all) going out to eat this evening?
T|gehe|sie gehen|Die Kinder ___ draußen spielen. (gehen)|gehen||Дети идут играть на улицу.|The children are going out to play.
O|gehe|ich gehe|ich — morgen — joggen|Ich gehe morgen joggen.|Morgen gehe ich joggen.|Я — завтра — бегать. — Завтра я иду на пробежку.|I — tomorrow — jog. — I'm going jogging tomorrow.
E|gehe|du gehst|Gehen du oft schwimmen?|Gehen|Gehst|Ты часто ходишь плавать?|Do you often go swimming?
P|gehe|sie geht|Anna ___ gern tanzen.|geht|gehen;gehst;gehe|Анна любит ходить на танцы.|Anna likes going dancing.
T|gehe|wir gehen|Wir ___ heute Pizza essen. (gehen)|gehen||Мы сегодня идём есть пиццу.|We're going out for pizza today.
P|gehe|Sie gehen|___ Sie heute noch einkaufen?|Gehen|Geht;Gehst;Gehe|Вы сегодня ещё пойдёте за покупками?|Are you going shopping today?
O|gehe|wir gehen|wir — heute — schwimmen|Wir gehen heute schwimmen.|Heute gehen wir schwimmen.|Мы — сегодня — плавать. — Сегодня мы идём плавать.|We — today — swim. — We're going swimming today.
E|gehe|ich gehe|Ich gehst jetzt schlafen.|gehst|gehe|Я иду спать.|I'm going to bed now.
P|gehe|er geht|Tom ___ heute nicht arbeiten, er ist krank.|geht|gehen;gehst;gehe|Том сегодня не идёт на работу, он болен.|Tom isn't going to work today, he's ill.
T|gehe|ihr geht|Wann ___ ihr einkaufen? (gehen)|geht||Когда вы пойдёте за покупками?|When are you (all) going shopping?
O|gehe|sie gehen|meine Eltern — am Sonntag — wandern|Meine Eltern gehen am Sonntag wandern.|Am Sonntag gehen meine Eltern wandern.|Мои родители — в воскресенье — в поход. — Мои родители в воскресенье идут в поход.|My parents — on Sunday — hike. — My parents are going hiking on Sunday.
P|schwimmen|Infinitiv am Ende|Wir gehen heute ___.|schwimmen|schwimmt;schwimme;geschwommen|Сегодня мы идём плавать.|We're going swimming today.
P|schwimmen|Infinitiv am Ende|Gehst du mit mir ___?|einkaufen|kaufst ein;einkaufst;eingekauft|Пойдёшь со мной за покупками?|Will you go shopping with me?
T|schwimmen|Infinitiv am Ende|Ich gehe jetzt ___. (schlafen)|schlafen||Я иду спать.|I'm going to bed now.
E|schwimmen|Infinitiv am Ende|Wir gehen heute Abend tanzt.|tanzt|tanzen|Сегодня вечером мы идём танцевать.|We're going dancing tonight.
P|schwimmen|Infinitiv am Ende|Am Wochenende gehen wir ___.|wandern|wandert;wander;gewandert|На выходных мы идём в поход.|We're going hiking at the weekend.
T|schwimmen|Infinitiv am Ende|Gehen wir heute ___? (essen)|essen||Пойдём сегодня поесть (в ресторан)?|Shall we go out to eat today?
O|schwimmen|Infinitiv am Ende|der Hund — ich — spazieren gehen|Ich gehe mit dem Hund spazieren.|Mit dem Hund gehe ich spazieren.|Собака — я — гулять. — Я иду гулять с собакой.|The dog — I — go for a walk. — I'm taking the dog for a walk.
E|schwimmen|Infinitiv am Ende|Er geht jeden Morgen joggt.|joggt|joggen|Он каждое утро бегает.|He goes jogging every morning.
P|schwimmen|Infinitiv am Ende|Die Kinder gehen im Park ___.|spielen|spielt;spiele;gespielt|Дети идут играть в парк.|The children are going to play in the park.
T|schwimmen|Infinitiv am Ende|Ich gehe heute Abend ___. (tanzen)|tanzen||Сегодня вечером я иду танцевать.|I'm going dancing tonight.
O|schwimmen|Infinitiv am Ende|ihr — im See — baden — gehen?|Geht ihr im See baden?||Вы — в озере — купаться — идти? — Вы идёте купаться в озере?|You (all) — in the lake — bathe — go? — Are you going swimming in the lake?
P|schwimmen|Infinitiv am Ende|Nach der Arbeit gehe ich noch ___.|einkaufen|kaufe ein;einkaufe;eingekauft|После работы я ещё зайду за покупками.|After work I'm going shopping.
E|schwimmen|Infinitiv am Ende|Wir gehen morgen Ski fahrt.|fahrt|fahren|Завтра мы едем кататься на лыжах.|We're going skiing tomorrow.
T|schwimmen|Infinitiv am Ende|Gehst du am Samstag mit ___? (schwimmen)|schwimmen||Пойдёшь в субботу с нами плавать?|Are you coming swimming on Saturday?
P|schwimmen|Infinitiv am Ende|Opa geht jeden Tag ___.|spazieren|spaziert;spaziere;spaziergang|Дедушка каждый день ходит гулять.|Grandad goes for a walk every day.
O|schwimmen|Infinitiv am Ende|Anna — heute — essen gehen — mit Freunden|Anna geht heute mit Freunden essen.|Heute geht Anna mit Freunden essen.|Анна — сегодня — в ресторан — с друзьями. — Анна сегодня идёт с друзьями в ресторан.|Anna — today — go out to eat — with friends. — Anna is going out to eat with friends today.
P|Samstag|Zeit + gehen|Am Samstag ___ wir tanzen.|gehen|wir gehen;geht;gehst|В субботу мы идём танцевать.|On Saturday we're going dancing.
P|Samstag|Zeit + gehen|Heute Abend gehe ___ essen.|ich|mich;mir;mein|Сегодня вечером я иду в ресторан.|This evening I'm going out to eat.
T|Samstag|Zeit + gehen|Morgen ___ ich schwimmen. (gehen)|gehe||Завтра я иду плавать.|Tomorrow I'm going swimming.
P|Samstag|Zeit + gehen|Am Sonntag ___ wandern.|gehen wir|wir gehen;geht wir;gehen uns|В воскресенье мы идём в поход.|On Sunday we're going hiking.
O|Samstag|Zeit + gehen|am Freitag — wir — tanzen gehen|Am Freitag gehen wir tanzen.|Wir gehen am Freitag tanzen.|В пятницу — мы — на танцы. — В пятницу мы идём танцевать.|On Friday — we — go dancing. — On Friday we're going dancing.
P|Samstag|Zeit + gehen|Nach dem Kurs ___ wir einen Kaffee trinken.|gehen|wir gehen;geht;gehst|После курса мы идём пить кофе.|After the course we're going for a coffee.
T|Samstag|Zeit + gehen|Jeden Morgen ___ er joggen. (gehen)|geht||Каждое утро он бегает.|He goes jogging every morning.
O|Samstag|Zeit + gehen|heute — ich — früh — schlafen gehen|Heute gehe ich früh schlafen.|Ich gehe heute früh schlafen.|Сегодня — я — рано — ложиться спать. — Сегодня я рано лягу спать.|Today — I — early — go to bed. — I'm going to bed early today.
P|Samstag|Zeit + gehen|Im Sommer ___ oft baden.|gehen wir|wir gehen;wir geht;geht uns|Летом мы часто ходим купаться.|In summer we often go swimming.
P|Samstag|Zeit + gehen|Am Wochenende ___ du einkaufen?|gehst|du gehst;geht;gehen|На выходных ты идёшь за покупками?|Are you going shopping at the weekend?
T|Samstag|Zeit + gehen|Um acht ___ die Kinder schlafen. (gehen)|gehen||В восемь дети идут спать.|At eight the children go to bed.
O|Samstag|Zeit + gehen|nach der Arbeit — sie — spazieren gehen|Nach der Arbeit geht sie spazieren.|Sie geht nach der Arbeit spazieren.|После работы — она — гулять. — После работы она идёт гулять.|After work — she — go for a walk. — After work she goes for a walk.
P|Samstag|Zeit + gehen|Heute ___ ihr nicht schwimmen, es ist zu kalt.|geht|ihr geht;gehst;gehen|Сегодня вы не пойдёте плавать, слишком холодно.|You're not going swimming today, it's too cold.
T|Samstag|Zeit + gehen|Am Abend gehen wir ___. (tanzen)|tanzen||Вечером мы идём танцевать.|In the evening we're going dancing.
O|Samstag|Zeit + gehen|morgen — ihr — einkaufen gehen?|Geht ihr morgen einkaufen?||Завтра — вы — за покупками? — Вы завтра идёте за покупками?|Tomorrow — you (all) — go shopping? — Are you going shopping tomorrow?
P|Samstag|Zeit + gehen|Heute ___ ich nicht arbeiten.|gehe|ich gehe;gehst;geht|Сегодня я не иду на работу.|I'm not going to work today.
E|Samstag|Zeit + gehen|Morgen gehst ich einkaufen.|gehst|gehe|Завтра я иду за покупками.|Tomorrow I'm going shopping.
P|Samstag|Zeit + gehen|Später ___ wir noch spazieren.|gehen|wir gehen;geht;gehst|Позже мы ещё пойдём гулять.|Later we're going for a walk.
"""
TAB = lambda h: table(h[:2], [["gehen + Infinitiv", "Wir <b>gehen</b> heute <b>schwimmen</b>."], ["Zeit vorn", "Am <b>Samstag</b> <b>gehen</b> wir <b>tanzen</b>."], ["Frage", "<b>Gehst</b> du mit <b>einkaufen</b>?"], ["oft", "einkaufen · schwimmen · spazieren · essen · tanzen · joggen · schlafen · wandern"]])
def B(lang):
    t = {"ru": ["", "Пример"], "de": ["", "Beispiel"], "en": ["", "Example"]}[lang]
    if lang == "ru":
        return ("<p><b>gehen + Infinitiv</b> = «пойти что-то делать»: Wir gehen schwimmen (идём плавать). gehen спрягается и стоит на 2-м месте, второй глагол — Infinitiv в <b>конце</b>. "
                "Если впереди время (Am Samstag, Heute), gehen идёт сразу за ним, а потом подлежащее.</p>" + TAB(t),
                ["gehen + второй глагол в конце: Ich gehe <b>einkaufen</b>.", "Второй глагол не меняется: er geht <b>schwimmen</b> (не schwimmt).", "Время первым → gehen вторым: Heute <b>gehe ich</b> …", "Частые: einkaufen, schwimmen, spazieren, essen, tanzen, schlafen."],
                [("Wir gehen heute schwimmen.", "Сегодня мы идём плавать."), ("Ich gehe einkaufen.", "Я иду за покупками."), ("Am Samstag gehen wir tanzen.", "В субботу мы идём танцевать."), ("Gehst du mit spazieren?", "Пойдёшь гулять?")],
                ["✗ Wir gehen heute Abend <b>tanzt</b> → ✓ <b>tanzen</b>", "✗ Am Sonntag <b>wir gehen</b> → ✓ Am Sonntag <b>gehen wir</b>", "✗ <b>Gehen</b> du …? → ✓ <b>Gehst</b> du …?", "✗ Wir <b>geht</b> tanzen → ✓ Wir <b>gehen</b> tanzen"])
    if lang == "de":
        return ("<p><b>gehen + Infinitiv</b>: gehen auf Position 2, zweites Verb im Infinitiv am <b>Ende</b>. Mit Zeit vorn: Am Samstag gehen wir tanzen.</p>" + TAB(t),
                ["gehen + Infinitiv am Ende.", "Infinitiv bleibt: er geht <b>schwimmen</b>.", "Zeit vorn → gehen auf Position 2.", "einkaufen, schwimmen, spazieren, essen, tanzen, schlafen."],
                [("Wir gehen heute schwimmen.", ""), ("Ich gehe einkaufen.", ""), ("Am Samstag gehen wir tanzen.", ""), ("Gehst du mit spazieren?", "")],
                ["✗ Wir gehen heute Abend <b>tanzt</b> → ✓ <b>tanzen</b>", "✗ Am Sonntag <b>wir gehen</b> → ✓ Am Sonntag <b>gehen wir</b>", "✗ <b>Gehen</b> du …? → ✓ <b>Gehst</b> du …?", "✗ Wir <b>geht</b> tanzen → ✓ Wir <b>gehen</b> tanzen"])
    return ("<p><b>gehen + infinitive</b> = \"go and do something\": Wir gehen schwimmen (we're going swimming). gehen is conjugated and sits in position 2; the second verb is an infinitive at the <b>end</b>. "
            "If a time comes first (Am Samstag, Heute), gehen comes straight after it, then the subject.</p>" + TAB(t),
            ["gehen + second verb at the end: Ich gehe <b>einkaufen</b>.", "The second verb doesn't change: er geht <b>schwimmen</b> (not schwimmt).", "Time first → gehen second: Heute <b>gehe ich</b> …", "Common: einkaufen, schwimmen, spazieren, essen, tanzen, schlafen."],
            [("Wir gehen heute schwimmen.", "We're going swimming today."), ("Ich gehe einkaufen.", "I'm going shopping."), ("Am Samstag gehen wir tanzen.", "On Saturday we're going dancing."), ("Gehst du mit spazieren?", "Are you coming for a walk?")],
            ["✗ Wir gehen heute Abend <b>tanzt</b> → ✓ <b>tanzen</b>", "✗ Am Sonntag <b>wir gehen</b> → ✓ Am Sonntag <b>gehen wir</b>", "✗ <b>Gehen</b> du …? → ✓ <b>Gehst</b> du …?", "✗ Wir <b>geht</b> tanzen → ✓ Wir <b>gehen</b> tanzen"])

RULE = rule(ELS, T, "Wir gehen einkaufen.", {l: B(l) for l in ("ru", "de", "en")})
