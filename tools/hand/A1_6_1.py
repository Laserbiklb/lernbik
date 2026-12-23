# A1.6.1 möchten und mögen
from _lib import rule, note, table

ELS = {
 "möchte": note("Хочу сейчас (вежливо) → <b>möchten</b>: ich / er <b>möchte</b>, du <b>möchtest</b>, wir / sie / Sie möchten, ihr möchtet.", "Wunsch jetzt → <b>möchten</b>: ich / er möchte, du möchtest.", "Would like (now, politely) → <b>möchten</b>: ich / er <b>möchte</b>, du <b>möchtest</b>, wir / sie / Sie möchten, ihr möchtet."),
 "mag": note("Люблю, нравится вообще → <b>mögen</b>: ich / er <b>mag</b>, du <b>magst</b>, wir / sie / Sie mögen, ihr mögt.", "Geschmack, generell → <b>mögen</b>: ich / er mag, du magst.", "Like in general → <b>mögen</b>: ich / er <b>mag</b>, du <b>magst</b>, wir / sie / Sie mögen, ihr mögt."),
 "Wunsch": note("Сейчас хочу (Wunsch) → möchte. Вообще люблю (Geschmack) → mag. Ich <b>möchte</b> einen Kaffee. Ich <b>mag</b> Kaffee.", "<b>Wunsch</b> jetzt → möchte. Geschmack → mag.", "A wish right now (<b>Wunsch</b>) → möchte. A general taste → mag. Ich <b>möchte</b> einen Kaffee. Ich <b>mag</b> Kaffee."),
}
T = """
P|möchte|ich möchte|Ich ___ einen Kaffee, bitte.|möchte|möchtet;möchten;möchtest|Мне кофе, пожалуйста.|I'd like a coffee, please.
P|möchte|du möchtest|Was ___ du trinken?|möchtest|möchte;möchtet;möchten|Что ты хочешь выпить?|What would you like to drink?
T|möchte|er möchte|Mein Mann ___ ein Bier. (möchten)|möchte||Мой муж хочет пива.|My husband would like a beer.
E|möchte|er möchte|Sie möchtet ein Stück Kuchen.|möchtet|möchte|Она хочет кусок пирога.|She'd like a piece of cake.
P|möchte|wir möchten|Wir ___ bitte bezahlen.|möchten|möchte;möchtet;möchtest|Мы хотели бы заплатить.|We'd like to pay, please.
T|möchte|ihr möchtet|Was ___ ihr essen? (möchten)|möchtet||Что вы хотите поесть?|What would you (all) like to eat?
O|möchte|ich möchte|ich — ein Glas Wasser — bitte|Ich möchte ein Glas Wasser, bitte.|Ich möchte bitte ein Glas Wasser.|Я — стакан воды — пожалуйста. — Мне стакан воды, пожалуйста.|I — a glass of water — please. — I'd like a glass of water, please.
E|möchte|Sie möchten|Was möchtest Sie bestellen?|möchtest|möchten|Что вы хотите заказать?|What would you like to order?
P|möchte|Sie möchten|___ Sie noch etwas?|Möchten|Möchte;Möchtest;Möchtet|Хотите ещё что-нибудь?|Would you like anything else?
T|möchte|du möchtest|___ du mitkommen? (möchten)|Möchtest||Хочешь пойти с нами?|Would you like to come along?
P|möchte|sie möchten|Die Kinder ___ ein Eis.|möchten|möchte;möchtet;möchtest|Дети хотят мороженое.|The children would like an ice cream.
O|möchte|wir möchten|wir — heute — ins Kino gehen|Wir möchten heute ins Kino gehen.|Heute möchten wir ins Kino gehen.|Мы — сегодня — пойти в кино. — Мы хотим сегодня пойти в кино.|We — today — go to the cinema. — We'd like to go to the cinema today.
P|möchte|möchte + Akk|Ich möchte ___ Tee.|einen|ein;eine;einem|Я бы хотел чаю.|I'd like a tea.
E|möchte|möchte + Infinitiv|Ich möchte einen Termin machst.|machst|machen|Я хотел бы записаться на приём.|I'd like to make an appointment.
T|möchte|ich möchte|Ich ___ eine Fahrkarte nach Hamburg. (möchten)|möchte||Мне билет до Гамбурга.|I'd like a ticket to Hamburg.
O|möchte|möchte + Akk|der Salat — ich — bitte|Ich möchte den Salat, bitte.|Ich möchte bitte den Salat.|Салат — я — пожалуйста. — Мне салат, пожалуйста.|The salad — I — please. — I'd like the salad, please.
P|mag|ich mag|Ich ___ Schokolade.|mag|möge;magst;mögen|Я люблю шоколад.|I like chocolate.
P|mag|du magst|___ du Fisch?|Magst|Mag;Mögst;Mögt|Ты любишь рыбу?|Do you like fish?
T|mag|er mag|Mein Sohn ___ keine Tomaten. (mögen)|mag||Мой сын не любит помидоры.|My son doesn't like tomatoes.
E|mag|er mag|Sie magt Hunde sehr.|magt|mag|Она очень любит собак.|She really likes dogs.
P|mag|wir mögen|Wir ___ den Sommer.|mögen|mag;mögt;magen|Мы любим лето.|We like summer.
T|mag|ihr mögt|___ ihr Pizza? (mögen)|Mögt||Вы любите пиццу?|Do you (all) like pizza?
O|mag|ich mag|ich — Katzen — sehr|Ich mag Katzen sehr.|Katzen mag ich sehr.|Я — кошки — очень. — Я очень люблю кошек.|I — cats — very much. — I like cats very much.
E|mag|wir mögen|Wir mag unsere Nachbarn.|mag|mögen|Нам нравятся наши соседи.|We like our neighbours.
P|mag|Sie mögen|___ Sie Jazz?|Mögen|Mag;Mögt;Magst|Вы любите джаз?|Do you like jazz?
T|mag|du magst|Was ___ du lieber, Tee oder Kaffee? (mögen)|magst||Что ты больше любишь, чай или кофе?|What do you prefer, tea or coffee?
P|mag|sie mögen|Meine Eltern ___ das Meer.|mögen|mag;mögt;magst|Мои родители любят море.|My parents like the sea.
O|mag|er mag|er — kein Gemüse|Er mag kein Gemüse.||Он — никаких овощей. — Он не любит овощи.|He — no vegetables. — He doesn't like vegetables.
P|mag|mögen + Person|Ich ___ meinen Chef. Er ist nett.|mag|möchte;mögen;magst|Мне нравится мой шеф. Он милый.|I like my boss. He's nice.
E|mag|du magst|Mögst du Musik?|Mögst|Magst|Ты любишь музыку?|Do you like music?
T|mag|ich mag|Ich ___ dieses Lied! (mögen)|mag||Мне нравится эта песня!|I like this song!
O|mag|sie mag|Anna — Rockmusik — nicht|Anna mag Rockmusik nicht.|Rockmusik mag Anna nicht.|Анна — рок-музыка — не. — Анна не любит рок.|Anna — rock music — not. — Anna doesn't like rock music.
P|Wunsch|jetzt → möchte|Kellner: Was bekommen Sie? — Ich ___ eine Cola.|möchte|mag;mögen;möchten|Официант: Что вам принести? — Мне колу.|Waiter: What can I get you? — I'd like a cola.
P|Wunsch|generell → mag|Ich esse oft Pizza. Ich ___ Pizza.|mag|möchte;möchtest;mögen|Я часто ем пиццу. Я люблю пиццу.|I often eat pizza. I like pizza.
T|Wunsch|jetzt → möchte|Ich habe Hunger. Ich ___ etwas essen. (mögen oder möchten?)|möchte||Я голоден. Я хочу что-нибудь поесть.|I'm hungry. I'd like something to eat.
E|Wunsch|jetzt → möchte|Guten Tag, ich mag zwei Brötchen, bitte.|mag|möchte|Добрый день, мне две булочки, пожалуйста.|Hello, I'd like two rolls, please.
P|Wunsch|generell → mag|Tom ist Vegetarier. Er ___ kein Fleisch.|mag|mögen;möchtest;mögt|Том вегетарианец. Он не любит мясо.|Tom is a vegetarian. He doesn't like meat.
O|Wunsch|jetzt → möchte|Im Café: ein Tee — ich|Ich möchte einen Tee.||В кафе: чай — я. — Мне чай.|At the café: a tea — I. — I'd like a tea.
P|Wunsch|jetzt → möchte|Es ist heiß. ___ du ein Glas Wasser?|Möchtest|Magst du;Mögt;Mag|Жарко. Хочешь стакан воды?|It's hot. Would you like a glass of water?
T|Wunsch|generell → mag|Ich ___ Hunde, aber ich habe keinen Hund. (mögen oder möchten?)|mag||Я люблю собак, но у меня нет собаки.|I like dogs, but I don't have one.
E|Wunsch|generell → mag|Ich möchte Berlin sehr, die Stadt ist toll.|möchte|mag|Я очень люблю Берлин, город классный.|I really like Berlin, the city is great.
P|Wunsch|jetzt → möchte|Am Schalter: Ich ___ eine Briefmarke, bitte.|möchte|mag;mögen;möchtest|На почте: Мне марку, пожалуйста.|At the counter: I'd like a stamp, please.
O|Wunsch|generell → mag|Lieblingsessen: Nudeln — meine Kinder|Meine Kinder mögen Nudeln.|Nudeln mögen meine Kinder.|Любимая еда: макароны — мои дети. — Мои дети любят макароны.|Favourite food: pasta — my children. — My children like pasta.
P|Wunsch|generell → mag|Seit Jahren hört sie Mozart. Sie ___ klassische Musik.|mag|möchte;möchten;mögt|Она годами слушает Моцарта. Она любит классику.|She's listened to Mozart for years. She likes classical music.
T|Wunsch|jetzt → möchte|Wir ___ bitte die Speisekarte. (mögen oder möchten?)|möchten||Нам, пожалуйста, меню.|We'd like the menu, please.
E|Wunsch|jetzt → möchte|Guten Tag, ich mag bitte einen Termin beim Arzt.|mag|möchte|Добрый день, я хотел бы записаться к врачу.|Hello, I'd like an appointment with the doctor, please.
P|Wunsch|generell → mag|Ich ___ keinen Winter, es ist zu kalt.|mag|möchte;möchten;magst|Я не люблю зиму, слишком холодно.|I don't like winter, it's too cold.
O|Wunsch|jetzt → möchte|Im Restaurant: bestellen — wir|Wir möchten bestellen.||В ресторане: заказать — мы. — Мы хотим сделать заказ.|At the restaurant: order — we. — We'd like to order.
T|Wunsch|generell → mag|Meine Oma ___ Blumen, ihr Garten ist voll. (mögen oder möchten?)|mag||Бабушка любит цветы, её сад полон ими.|My grandma likes flowers, her garden is full of them.
P|Wunsch|jetzt → möchte|Entschuldigung, ich ___ eine Frage stellen.|möchte|mag;mögen;möchtest|Извините, я хотел бы задать вопрос.|Excuse me, I'd like to ask a question.
"""
TAB = lambda h: table(["", "möchten", "mögen"], [["ich", "<b>möchte</b>", "<b>mag</b>"], ["du", "<b>möchtest</b>", "<b>magst</b>"], ["er / sie / es", "<b>möchte</b>", "<b>mag</b>"], ["wir / sie / Sie", "möchten", "mögen"], ["ihr", "möchtet", "mögt"]])
def B(lang):
    if lang == "ru":
        return ("<p><b>möchten</b> — «хотел бы» (сейчас, конкретно, вежливо): в кафе, в магазине, на почте. <b>mögen</b> — «люблю, нравится» (вообще, всегда). "
                "Ich <b>möchte</b> einen Kaffee (сейчас). Ich <b>mag</b> Kaffee (вообще). У ich и er — одинаковые формы: möchte / mag. В разговоре можно услышать и «Magst du einen Kaffee?» (= хочешь?), но вежливая просьба — всегда möchte.</p>" + TAB(None),
                ["Сейчас хочу, прошу → <b>möchte</b>.", "Нравится вообще → <b>mag</b>.", "ich = er: ich möchte, er möchte; ich mag, er mag.", "После möchte: что? (Akkusativ) или Infinitiv в конце: Ich möchte bezahl<b>en</b>."],
                [("Ich möchte einen Kaffee, bitte.", "Мне кофе, пожалуйста."), ("Ich mag Kaffee.", "Я люблю кофе."), ("Was möchtest du trinken?", "Что ты будешь пить?"), ("Magst du Fisch?", "Ты любишь рыбу?")],
                ["✗ Ich <b>mag</b> zwei Brötchen, bitte (в пекарне) → ✓ Ich <b>möchte</b> …", "✗ Ich <b>möchte</b> Berlin sehr → ✓ Ich <b>mag</b> Berlin sehr", "✗ sie <b>möchtet</b> → ✓ sie <b>möchte</b>", "✗ sie <b>magt</b> → ✓ sie <b>mag</b>"])
    if lang == "de":
        return ("<p><b>möchten</b> = Wunsch jetzt, höflich (im Café, im Geschäft). <b>mögen</b> = Geschmack, generell. Ich möchte einen Kaffee. Ich mag Kaffee. ich = er: möchte / mag. Umgangssprachlich auch: Magst du einen Kaffee? Höfliche Bitte: möchte.</p>" + TAB(None),
                ["Wunsch jetzt → <b>möchte</b>.", "Generell → <b>mag</b>.", "ich = er.", "möchte + Akkusativ oder Infinitiv am Ende."],
                [("Ich möchte einen Kaffee, bitte.", ""), ("Ich mag Kaffee.", ""), ("Was möchtest du trinken?", ""), ("Magst du Fisch?", "")],
                ["✗ Ich <b>mag</b> zwei Brötchen, bitte → ✓ Ich <b>möchte</b> …", "✗ Ich <b>möchte</b> Berlin sehr → ✓ Ich <b>mag</b> Berlin sehr", "✗ sie <b>möchtet</b> → ✓ sie <b>möchte</b>", "✗ sie <b>magt</b> → ✓ sie <b>mag</b>"])
    return ("<p><b>möchten</b> — \"would like\" (right now, a specific thing, polite): at a café, in a shop, at the post office. <b>mögen</b> — \"like\" (in general, always). "
            "Ich <b>möchte</b> einen Kaffee (now). Ich <b>mag</b> Kaffee (in general). ich and er share the same form: möchte / mag. In speech you'll also hear \"Magst du einen Kaffee?\" (= would you like); for polite requests use möchte.</p>" + TAB(None),
            ["Want it now, asking → <b>möchte</b>.", "Like it in general → <b>mag</b>.", "ich = er: ich möchte, er möchte; ich mag, er mag.", "After möchte: a thing (accusative) or an infinitive at the end: Ich möchte bezahl<b>en</b>."],
            [("Ich möchte einen Kaffee, bitte.", "I'd like a coffee, please."), ("Ich mag Kaffee.", "I like coffee."), ("Was möchtest du trinken?", "What would you like to drink?"), ("Magst du Fisch?", "Do you like fish?")],
            ["✗ Ich <b>mag</b> zwei Brötchen, bitte (at the bakery) → ✓ Ich <b>möchte</b> …", "✗ Ich <b>möchte</b> Berlin sehr → ✓ Ich <b>mag</b> Berlin sehr", "✗ sie <b>möchtet</b> → ✓ sie <b>möchte</b>", "✗ sie <b>magt</b> → ✓ sie <b>mag</b>"])

RULE = rule(ELS, T, "Ich möchte Kaffee. · Ich mag Kaffee.", {l: B(l) for l in ("ru", "de", "en")})
