# A1.12.2 Komposita
from _lib import rule, note, table

ELS = {
 "Artikel": note("Артикль всегда от <b>последнего</b> слова: das Haus + <b>die</b> Tür = <b>die</b> Haustür.", "Der <b>Artikel</b> kommt immer vom <b>letzten</b> Wort: das Haus + <b>die</b> Tür = <b>die</b> Haustür.", "The <b>article</b> always comes from the <b>last</b> word: das Haus + <b>die</b> Tür = <b>die</b> Haustür."),
 "Nomen": note("<b>Nomen</b> + Nomen: первое слово уточняет, второе — главное: der Apfel + der Saft = der Apfelsaft (сок из яблок).", "<b>Nomen</b> + Nomen: Das erste Wort erklärt, das zweite ist die Hauptsache: der Apfelsaft.", "<b>Nomen</b> (noun) + noun: the first word describes, the second is the main thing: der Apfelsaft (apple juice)."),
 "Verb": note("<b>Verb</b> + Nomen: от глагола берём основу без -en: schreiben → <b>Schreib</b>tisch.", "<b>Verb</b> + Nomen: Verbstamm ohne -en: schreiben → <b>Schreib</b>tisch.", "<b>Verb</b> + noun: take the verb stem without -en: schreiben → <b>Schreib</b>tisch."),
 "Adjektiv": note("<b>Adjektiv</b> + Nomen: прилагательное без окончания: kühl + der Schrank = der <b>Kühl</b>schrank.", "<b>Adjektiv</b> + Nomen, ohne Endung: kühl + der Schrank = der <b>Kühl</b>schrank.", "<b>Adjektiv</b> (adjective) + noun, no ending: kühl + der Schrank = der <b>Kühl</b>schrank."),
}
T = """
P|Artikel|letztes Wort|___ Haustür ist offen. (das Haus + die Tür)|Die|Der;Das;Den|Входная дверь открыта.|The front door is open.
P|Artikel|letztes Wort|___ Kühlschrank ist leer. (kühl + der Schrank)|Der|Die;Das;Den|Холодильник пуст.|The fridge is empty.
P|Artikel|letztes Wort|___ Schlafzimmer ist klein. (schlafen + das Zimmer)|Das|Der;Die;Den|Спальня маленькая.|The bedroom is small.
T|Artikel|letztes Wort|___ Bushaltestelle ist dort. (der Bus + die Haltestelle)|Die||Автобусная остановка там.|The bus stop is over there.
E|Artikel|letztes Wort|Der Wohnzimmer ist hell.|Der|Das|Гостиная светлая.|The living room is bright.
P|Artikel|letztes Wort|Wo ist ___ Zahnbürste? (der Zahn + die Bürste)|die|der;das;den|Где зубная щётка?|Where's the toothbrush?
T|Artikel|letztes Wort|Ich trinke ___ Orangensaft. (die Orange + der Saft, Akk)|einen|den|Я пью апельсиновый сок.|I'm drinking an orange juice.
E|Artikel|letztes Wort|Die Kleiderschrank ist voll.|Die|Der|Шкаф для одежды полный.|The wardrobe is full.
P|Artikel|letztes Wort|___ Fußballspiel beginnt um acht. (der Fußball + das Spiel)|Das|Der;Die;Den|Футбольный матч начинается в восемь.|The football match starts at eight.
P|Artikel|letztes Wort|Ich brauche ___ Waschmaschine. (waschen + die Maschine)|eine|einen;ein;einer|Мне нужна стиральная машина.|I need a washing machine.
O|Artikel|letztes Wort|die Küche + der Tisch — ist neu|Der Küchentisch ist neu.||Кухня + стол — новый. — Кухонный стол новый.|Kitchen + table — is new. — The kitchen table is new.
E|Artikel|letztes Wort|Ich suche den Zahnbürste.|den|die|Я ищу зубную щётку.|I'm looking for the toothbrush.
P|Artikel|letztes Wort|___ Stadtplan ist alt. (die Stadt + der Plan)|Der|Die;Das;Den|Карта города старая.|The town map is old.
P|Nomen|Nomen + Nomen|der Apfel + der Saft = der ___|Apfelsaft|Saftapfel;Apfelsäfte;Apfel-saft|яблоко + сок = яблочный сок|apple + juice = apple juice
T|Nomen|Nomen + Nomen|das Haus + die Tür = die ___|Haustür||дом + дверь = входная дверь|house + door = front door
P|Nomen|Nomen + Nomen|Ein Tisch in der Küche ist ein ___.|Küchentisch|Tischküche;Küchetisch;Tischküchen|Стол на кухне — это кухонный стол.|A table in the kitchen is a kitchen table.
T|Nomen|Nomen + Nomen|der Geburtstag + die Party = die ___|Geburtstagsparty||день рождения + вечеринка = вечеринка в честь дня рождения|birthday + party = birthday party
P|Nomen|Nomen + Nomen|Ein Saft aus Tomaten ist ein ___.|Tomatensaft|Safttomate;Tomatesaft;Saft-Tomate|Сок из помидоров — это томатный сок.|Juice from tomatoes is tomato juice.
O|Nomen|Nomen + Nomen|der Kaffee + die Tasse — wo?|Wo ist die Kaffeetasse?||Кофе + чашка — где? — Где кофейная чашка?|Coffee + cup — where? — Where is the coffee cup?
T|Nomen|Nomen + Nomen|der Bus + die Fahrkarte = die ___|Busfahrkarte||автобус + билет = автобусный билет|bus + ticket = bus ticket
E|Nomen|Nomen + Nomen|Ich kaufe einen Saftapfel. (Saft aus Äpfeln)|Saftapfel|Apfelsaft|Я покупаю яблочный сок.|I'm buying apple juice.
P|Nomen|Nomen + Nomen|Ein Zimmer für Kinder ist ein ___.|Kinderzimmer|Zimmerkind;Kindzimmer;Kinderzimmers|Комната для детей — это детская.|A room for children is a children's room.
T|Nomen|Nomen + Nomen|die Hand + der Schuh = der ___|Handschuh||рука + обувь = перчатка|hand + shoe = glove
O|Nomen|Nomen + Nomen|die Stadt + das Zentrum — wir wohnen|Wir wohnen im Stadtzentrum.||Город + центр — мы живём. — Мы живём в центре города.|Town + centre — we live. — We live in the town centre.
P|Nomen|Nomen + Nomen|Ein Brot mit Käse ist ein ___.|Käsebrot|Brotkäse;Käsbrot;Käse-Brote|Хлеб с сыром — это бутерброд с сыром.|Bread with cheese is a cheese sandwich.
T|Nomen|Nomen + Nomen|die Wörter + das Buch = das ___|Wörterbuch||слова + книга = словарь|words + book = dictionary
T|Artikel|letztes Wort|Wie teuer ist ___ Busfahrkarte? (der Bus + die Fahrkarte)|die||Сколько стоит автобусный билет?|How much is the bus ticket?
P|Nomen|Nomen + Nomen|Ein Glas für Wein ist ein ___.|Weinglas|Glaswein;Weingläser;Weinesglas|Бокал для вина — это винный бокал.|A glass for wine is a wine glass.
P|Verb|Verbstamm|schreiben + der Tisch = der ___|Schreibtisch|Schreibentisch;Tischschreib;Schreibetisch|писать + стол = письменный стол|write + table = desk
P|Verb|Verbstamm|schlafen + das Zimmer = das ___|Schlafzimmer|Schlafenzimmer;Zimmerschlaf;Schlafzimmern|спать + комната = спальня|sleep + room = bedroom
T|Verb|Verbstamm|waschen + die Maschine = die ___|Waschmaschine||стирать + машина = стиральная машина|wash + machine = washing machine
E|Verb|Verbstamm|Mein Schreibentisch ist sehr groß.|Schreibentisch|Schreibtisch|Мой письменный стол очень большой.|My desk is very big.
P|Verb|Verbstamm|Ein Zimmer zum Essen ist ein ___.|Esszimmer|Essenzimmer;Zimmeressen;Essezimmer|Комната для еды — это столовая.|A room for eating is a dining room.
T|Verb|Verbstamm|parken + der Platz = der ___|Parkplatz||парковать + место = парковка|park + place = car park
O|Verb|Verbstamm|wohnen + das Zimmer — ist schön|Das Wohnzimmer ist schön.||Жить + комната — красивая. — Гостиная красивая.|Live + room — is nice. — The living room is nice.
P|Verb|Verbstamm|Hier dürfen Sie parken: Das ist ein ___.|Parkplatz|Parkenplatz;Platzpark;Parkeplatz|Здесь можно парковаться: это парковка.|You can park here: it's a car park.
E|Verb|Verbstamm|Wir brauchen eine neue Waschenmaschine.|Waschenmaschine|Waschmaschine|Нам нужна новая стиральная машина.|We need a new washing machine.
T|Verb|Verbstamm|backen + der Ofen = der ___|Backofen||печь (выпекать) + печь = духовка|bake + oven = oven
P|Verb|Verbstamm|Ein Tisch zum Spielen ist ein ___.|Spieltisch|Spielentisch;Tischspiel;Spieletische|Стол для игр — это игровой стол.|A table for playing is a games table.
O|Verb|Verbstamm|kochen + das Buch — ich lese|Ich lese ein Kochbuch.||Готовить + книга — я читаю. — Я читаю кулинарную книгу.|Cook + book — I'm reading. — I'm reading a cookbook.
P|Adjektiv|Adjektiv + Nomen|kühl + der Schrank = der ___|Kühlschrank|Kühlerschrank;Schrankkühl;Kühleschrank|прохладный + шкаф = холодильник|cool + cupboard = fridge
P|Adjektiv|Adjektiv + Nomen|groß + die Stadt = die ___|Großstadt|Großestadt;Stadtgroß;Großenstadt|большой + город = крупный город|big + town = city
T|Adjektiv|Adjektiv + Nomen|rot + der Wein = der ___|Rotwein||красный + вино = красное вино|red + wine = red wine
E|Adjektiv|Adjektiv + Nomen|Hamburg ist eine Großestadt.|Großestadt|Großstadt|Гамбург — крупный город.|Hamburg is a city.
O|Adjektiv|Adjektiv + Nomen|weiß + der Wein — ich trinke|Ich trinke gern Weißwein.||Белый + вино — я пью. — Я люблю белое вино.|White + wine — I drink. — I like white wine.
P|Adjektiv|Adjektiv + Nomen|Die Milch ist im ___.|Kühlschrank|Kühlenschrank;Kühleschrank;Schrankkühl|Молоко в холодильнике.|The milk is in the fridge.
T|Adjektiv|Adjektiv + Nomen|alt + die Stadt = die ___|Altstadt||старый + город = старый город|old + town = old town
P|Adjektiv|Adjektiv + Nomen|Lüneburg hat eine schöne ___.|Altstadt|Altestadt;Stadtalt;Altenstadt|В Люнебурге красивый старый город.|Lüneburg has a beautiful old town.
E|Adjektiv|Adjektiv + Nomen|Möchtest du ein Glas Rotenwein?|Rotenwein|Rotwein|Хочешь бокал красного вина?|Would you like a glass of red wine?
T|Adjektiv|Adjektiv + Nomen|schnell + der Imbiss = der ___|Schnellimbiss||быстрый + закусочная = фастфуд|fast + snack bar = fast-food stand
O|Adjektiv|Adjektiv + Nomen|klein + das Kind — schläft|Das Kleinkind schläft.||Маленький + ребёнок — спит. — Малыш спит.|Small + child — sleeps. — The toddler is asleep.
"""
TAB = lambda h: table(h[:2], [["Nomen + Nomen", "der Apfel + der Saft = <b>der</b> Apfelsaft"], ["Verb + Nomen", "schreib(en) + der Tisch = <b>der</b> Schreibtisch"], ["Adjektiv + Nomen", "kühl + der Schrank = <b>der</b> Kühlschrank"], ["Artikel", "das Haus + <b>die</b> Tür = <b>die</b> Haustür"]])
def B(lang):
    t = {"ru": ["Из чего", "Пример"], "de": ["Woraus", "Beispiel"], "en": ["Made of", "Example"]}[lang]
    if lang == "ru":
        return ("<p>Немцы склеивают слова в одно: <b>Kompositum</b>. Главное слово — <b>последнее</b>, первое его уточняет: Apfelsaft — это сок (из яблок). "
                "Поэтому и <b>Artikel</b> берётся от последнего слова. Первая часть может быть существительным (<b>Nomen</b>), основой глагола без -en (<b>Verb</b>) или прилагательным без окончания (<b>Adjektiv</b>). "
                "Иногда между частями появляется -s- или -n-: Geburtstag<b>s</b>party, Tomate<b>n</b>saft.</p>" + TAB(t),
                ["Последнее слово = что это + какой артикль.", "Первое слово = какое / для чего / из чего.", "Глагол → без -en: schlaf<s>en</s>zimmer → Schlafzimmer (иногда остаётся -e-: Lesebrille).", "Пишется слитно и с большой буквы: der Kühlschrank."],
                [("die Haustür", "входная дверь"), ("der Schreibtisch", "письменный стол"), ("der Kühlschrank", "холодильник"), ("das Kinderzimmer", "детская комната")],
                ["✗ <b>Der</b> Wohnzimmer → ✓ <b>Das</b> Wohnzimmer (das Zimmer)", "✗ <b>Schreiben</b>tisch → ✓ <b>Schreib</b>tisch", "✗ <b>Große</b>stadt → ✓ <b>Groß</b>stadt", "✗ Saftapfel (= яблоко) ≠ ✓ Apfelsaft (= сок)"])
    if lang == "de":
        return ("<p>Ein <b>Kompositum</b> verbindet Wörter zu einem. Das <b>letzte</b> Wort ist die Hauptsache, das erste erklärt es: Apfelsaft ist ein Saft. "
                "Deshalb kommt auch der <b>Artikel</b> vom letzten Wort. Vorn steht ein <b>Nomen</b>, ein <b>Verb</b>stamm (ohne -en) oder ein <b>Adjektiv</b> (ohne Endung). "
                "Manchmal steht -s- oder -n- dazwischen: Geburtstag<b>s</b>party, Tomate<b>n</b>saft.</p>" + TAB(t),
                ["Letztes Wort = was es ist + Artikel.", "Erstes Wort = was für ein / wofür.", "Verb → ohne -en: Schlafzimmer (manchmal bleibt -e-: Lesebrille).", "Zusammen und groß: der Kühlschrank."],
                [("die Haustür", ""), ("der Schreibtisch", ""), ("der Kühlschrank", ""), ("das Kinderzimmer", "")],
                ["✗ <b>Der</b> Wohnzimmer → ✓ <b>Das</b> Wohnzimmer", "✗ <b>Schreiben</b>tisch → ✓ <b>Schreib</b>tisch", "✗ <b>Große</b>stadt → ✓ <b>Groß</b>stadt", "✗ Saftapfel ≠ ✓ Apfelsaft"])
    return ("<p>German glues words together into one: a <b>Kompositum</b>. The <b>last</b> word is the main thing, the first describes it: Apfelsaft is juice (from apples). "
            "So the <b>Artikel</b> (article) also comes from the last word. The first part can be a noun (<b>Nomen</b>), a verb stem without -en (<b>Verb</b>; sometimes an -e- stays: Lesebrille) or an adjective with no ending (<b>Adjektiv</b>). "
            "Sometimes -s- or -n- goes in between: Geburtstag<b>s</b>party, Tomate<b>n</b>saft.</p>" + TAB(t),
            ["Last word = what it is + which article.", "First word = what kind / what for / made of what.", "Verb → drop -en: Schlafzimmer.", "Written as one word with a capital: der Kühlschrank."],
            [("die Haustür", "front door"), ("der Schreibtisch", "desk"), ("der Kühlschrank", "fridge"), ("das Kinderzimmer", "children's room")],
            ["✗ <b>Der</b> Wohnzimmer → ✓ <b>Das</b> Wohnzimmer (das Zimmer)", "✗ <b>Schreiben</b>tisch → ✓ <b>Schreib</b>tisch", "✗ <b>Große</b>stadt → ✓ <b>Groß</b>stadt", "✗ Saftapfel (an apple) ≠ ✓ Apfelsaft (juice)"])

RULE = rule(ELS, T, "der Kühlschrank = kühl + der Schrank", {l: B(l) for l in ("ru", "de", "en")})
