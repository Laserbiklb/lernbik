# A1.4.2 Verben mit Vokalwechsel
from _lib import rule, note, table

ELS = {
 "spricht": note("<b>e → i</b>: sprechen → du sprichst, er <b>spricht</b>; essen → isst; geben → gibt; nehmen → nimmt; helfen → hilft.", "<b>e → i</b>: er <b>spricht</b>, isst, gibt, nimmt, hilft.", "<b>e → i</b>: sprechen → du sprichst, er <b>spricht</b>; essen → isst; geben → gibt; nehmen → nimmt; helfen → hilft."),
 "liest": note("<b>e → ie</b>: lesen → du liest, er <b>liest</b>; sehen → sieht.", "<b>e → ie</b>: er <b>liest</b>, sieht.", "<b>e → ie</b>: lesen → du liest, er <b>liest</b>; sehen → sieht."),
 "fährt": note("<b>a → ä</b> (au → äu): fahren → du fährst, er <b>fährt</b>; schlafen → schläft; waschen → wäscht; laufen → läuft.", "<b>a → ä</b>: er <b>fährt</b>, schläft, wäscht, läuft.", "<b>a → ä</b> (au → äu): fahren → du fährst, er <b>fährt</b>; schlafen → schläft; waschen → wäscht; laufen → läuft."),
 "wir": note("Меняются только <b>du</b> и <b>er/sie/es</b>. ich, <b>wir</b>, ihr, sie — без изменения: ich spreche, wir sprechen, ihr sprecht.", "Nur du und er/sie/es. ich, <b>wir</b>, ihr, sie bleiben: wir sprechen.", "Only <b>du</b> and <b>er/sie/es</b> change. ich, <b>wir</b>, ihr, sie stay the same: ich spreche, wir sprechen, ihr sprecht."),
}
T = """
P|spricht|e → i|Er ___ gut Deutsch.|spricht|sprecht;sprechet;sprech|Он хорошо говорит по-немецки.|He speaks German well.
P|spricht|e → i|Was ___ du zum Frühstück?|isst|esst;essest;ist|Что ты ешь на завтрак?|What do you have for breakfast?
T|spricht|e → i|Anna ___ mir das Buch. (geben)|gibt||Анна даёт мне книгу.|Anna gives me the book.
E|spricht|e → i|Er nehmt den Bus.|nehmt|nimmt|Он едет на автобусе.|He takes the bus.
P|spricht|e → i|___ du mir bitte?|Hilfst|Helfst;Hilft;Helft|Ты мне поможешь?|Will you help me?
T|spricht|e → i|Mein Sohn ___ gern Pizza. (essen)|isst||Мой сын любит пиццу.|My son likes eating pizza.
O|spricht|e → i|Anna — drei Sprachen — sprechen|Anna spricht drei Sprachen.||Анна — три языка — говорить. — Анна говорит на трёх языках.|Anna — three languages — speak. — Anna speaks three languages.
E|spricht|e → i|Du sprechst sehr schnell.|sprechst|sprichst|Ты говоришь очень быстро.|You speak very fast.
P|spricht|e → i|Was ___ es heute?|gibt|gebt;gebt es;gibst|Что сегодня есть?|What is there today?
T|spricht|e → i|___ du einen Kaffee? (nehmen)|Nimmst||Ты будешь кофе?|Will you have a coffee?
P|spricht|e → i|Der Lehrer ___ uns bei den Hausaufgaben.|hilft|helft;helfet;hilfst|Учитель помогает нам с домашним заданием.|The teacher helps us with our homework.
O|spricht|e → i|er — ein Stück Kuchen — nehmen|Er nimmt ein Stück Kuchen.||Он — кусок пирога — взять. — Он берёт кусок пирога.|He — a piece of cake — take. — He takes a piece of cake.
P|wir|ohne Wechsel|Wo ___ ich dich morgen?|treffe|triffe;trifft;triffst|Где я тебя завтра встречу?|Where will I meet you tomorrow?
P|spricht|e → i|Er ___ dich morgen am Bahnhof.|trifft|treffet;trefft;triffst|Он встретит тебя завтра на вокзале.|He'll meet you at the station tomorrow.
P|liest|e → ie|Er ___ die Zeitung.|liest|lest;lesst;lies|Он читает газету.|He reads the newspaper.
P|liest|e → ie|___ du den Bus da?|Siehst|Sehst;Sieht;Seht|Ты видишь вон тот автобус?|Can you see the bus over there?
T|liest|e → ie|Meine Mutter ___ jeden Abend ein Buch. (lesen)|liest||Моя мама каждый вечер читает книгу.|My mother reads a book every evening.
E|liest|e → ie|Er seht gern Fußball.|seht|sieht|Он любит смотреть футбол.|He likes watching football.
O|liest|e → ie|mein Opa — die Zeitung — lesen|Mein Opa liest die Zeitung.||Мой дедушка — газета — читать. — Дедушка читает газету.|My grandad — the newspaper — read. — My grandad reads the newspaper.
P|liest|e → ie|Was ___ du heute Abend? — Einen Film.|siehst|sehst;sieht;sehe|Что ты будешь смотреть вечером? — Фильм.|What are you watching tonight? — A film.
T|liest|e → ie|Du ___ sehr gut! (lesen)|liest||Ты очень хорошо читаешь!|You read very well!
E|liest|e → ie|Lest du gern Krimis?|Lest|Liest|Ты любишь читать детективы?|Do you like reading crime novels?
P|liest|e → ie|Das Kind ___ fern.|sieht|seht;sehet;siehst|Ребёнок смотрит телевизор.|The child is watching TV.
O|liest|e → ie|du — müde — aussehen|Du siehst müde aus.||Ты — уставший — выглядеть. — Ты выглядишь уставшим.|You — tired — look. — You look tired.
T|liest|e → ie|Er ___ sehr gut aus. (sehen)|sieht||Он очень хорошо выглядит.|He looks very good.
P|liest|e → ie|___ Anna die E-Mail?|Liest|Lest;Lesst;Lies|Анна читает письмо?|Is Anna reading the email?
P|fährt|a → ä|Er ___ mit dem Bus.|fährt|fahrt;fahret;fährst|Он едет на автобусе.|He goes by bus.
P|fährt|a → ä|Das Baby ___ noch.|schläft|schlaft;schlafet;schläfst|Малыш ещё спит.|The baby is still asleep.
T|fährt|a → ä|___ du morgen nach Berlin? (fahren)|Fährst||Ты завтра едешь в Берлин?|Are you going to Berlin tomorrow?
E|fährt|a → ä|Sie schlaft bis zehn.|schlaft|schläft|Она спит до десяти.|She sleeps until ten.
O|fährt|a → ä|mein Vater — das Auto — waschen|Mein Vater wäscht das Auto.||Папа — машина — мыть. — Папа моет машину.|My dad — the car — wash. — My dad is washing the car.
P|fährt|au → äu|Tom ___ jeden Morgen fünf Kilometer.|läuft|lauft;laufet;läufst|Том каждое утро бегает пять километров.|Tom runs five kilometres every morning.
T|fährt|a → ä|Wie lange ___ du am Wochenende? (schlafen)|schläfst||Сколько ты спишь на выходных?|How long do you sleep at the weekend?
E|fährt|a → ä|Er fahrt sehr schnell.|fahrt|fährt|Он ездит очень быстро.|He drives very fast.
O|fährt|a → ä|sie — eine rote Jacke — tragen|Sie trägt eine rote Jacke.||Она — красная куртка — носить. — На ней красная куртка.|She — a red jacket — wear. — She's wearing a red jacket.
P|fährt|a → ä|___ du dir die Hände?|Wäschst|Waschst;Wäscht;Wascht|Ты моешь руки?|Are you washing your hands?
T|fährt|a → ä|Der Zug ___ um acht ab. (fahren)|fährt||Поезд отправляется в восемь.|The train leaves at eight.
E|fährt|au → äu|Der Hund lauft im Park.|lauft|läuft|Собака бегает в парке.|The dog is running in the park.
P|fährt|a → ä|Er ___ die Tasche für mich.|trägt|tragt;traget;trägst|Он несёт сумку за меня.|He carries the bag for me.
P|wir|ohne Wechsel|Wir ___ Deutsch.|sprechen|sprichen;spricht;sprechst|Мы говорим по-немецки.|We speak German.
P|wir|ohne Wechsel|Ich ___ gern Bücher.|lese|liese;liest;lies|Я люблю читать книги.|I like reading books.
T|wir|ohne Wechsel|Wir ___ mit dem Zug. (fahren)|fahren||Мы едем на поезде.|We're going by train.
E|wir|ohne Wechsel|Ich isse gern Fisch.|isse|esse|Я люблю рыбу.|I like eating fish.
O|wir|ohne Wechsel|ihr — viel — schlafen|Ihr schlaft viel.||Вы — много — спать. — Вы много спите.|You (all) — a lot — sleep. — You sleep a lot.
P|wir|ohne Wechsel|___ ihr den Film heute?|Seht|Sieht;Siehst;Seht ihr|Вы сегодня смотрите фильм?|Are you watching the film today?
T|wir|ohne Wechsel|Ich ___ heute den Bus. (nehmen)|nehme||Сегодня я поеду на автобусе.|I'm taking the bus today.
E|wir|ohne Wechsel|Wir fähren nach Polen.|fähren|fahren|Мы едем в Польшу.|We're going to Poland.
P|wir|ohne Wechsel|Ich ___ dir gern.|helfe|hilfe;hilft;helfst|Я с удовольствием тебе помогу.|I'm happy to help you.
O|wir|ohne Wechsel|die Kinder — schon — lesen|Die Kinder lesen schon.||Дети — уже — читать. — Дети уже читают.|The children — already — read. — The children can already read.
T|wir|ohne Wechsel|Was ___ ihr zum Mittag? (essen)|esst||Что вы едите на обед?|What are you (all) having for lunch?
P|wir|ohne Wechsel|Ich ___ jeden Morgen.|laufe|läufe;läuft;läufst|Я бегаю каждое утро.|I run every morning.
"""
TAB = lambda h: table(["", "sprechen (e → i)", "lesen (e → ie)", "fahren (a → ä)"], [["ich", "spreche", "lese", "fahre"], ["du", "<b>sprichst</b>", "<b>liest</b>", "<b>fährst</b>"], ["er / sie / es", "<b>spricht</b>", "<b>liest</b>", "<b>fährt</b>"], ["wir / sie / Sie", "sprechen", "lesen", "fahren"], ["ihr", "sprecht", "lest", "fahrt"]])
def B(lang):
    if lang == "ru":
        return ("<p>У некоторых глаголов в настоящем времени меняется гласная — но <b>только у du и er/sie/es</b>. Три группы: <b>e → i</b> (sprechen → spricht), <b>e → ie</b> (lesen → liest), <b>a → ä</b> (fahren → fährt). "
                "У ich, wir, ihr, sie/Sie — как обычно (ich spreche, wir fahren).</p>" + TAB(None),
                ["e → i: sprechen, essen, geben, nehmen, helfen → er spricht, isst, gibt, nimmt, hilft.", "e → ie: lesen, sehen → er liest, sieht.", "a → ä: fahren, schlafen, waschen, tragen, laufen → er fährt, schläft, wäscht, trägt, läuft.", "Только du и er/sie/es! ich, wir, ihr — без изменений."],
                [("Er spricht gut Deutsch.", "Он хорошо говорит по-немецки."), ("Sie liest die Zeitung.", "Она читает газету."), ("Fährst du mit dem Bus?", "Ты едешь на автобусе?"), ("Wir fahren nach Polen.", "Мы едем в Польшу.")],
                ["✗ er <b>nehmt</b> → ✓ er <b>nimmt</b>", "✗ er <b>seht</b> → ✓ er <b>sieht</b>", "✗ sie <b>schlaft</b> → ✓ sie <b>schläft</b>", "✗ wir <b>fähren</b> / ich <b>isse</b> → ✓ wir <b>fahren</b> / ich <b>esse</b>"])
    if lang == "de":
        return ("<p>Manche Verben wechseln den Vokal — <b>nur bei du und er/sie/es</b>: <b>e → i</b> (spricht), <b>e → ie</b> (liest), <b>a → ä</b> (fährt). ich, wir, ihr, sie bleiben normal.</p>" + TAB(None),
                ["e → i: spricht, isst, gibt, nimmt, hilft.", "e → ie: liest, sieht.", "a → ä: fährt, schläft, wäscht, trägt, läuft.", "Nur du und er/sie/es."],
                [("Er spricht gut Deutsch.", ""), ("Sie liest die Zeitung.", ""), ("Fährst du mit dem Bus?", ""), ("Wir fahren nach Polen.", "")],
                ["✗ er <b>nehmt</b> → ✓ er <b>nimmt</b>", "✗ er <b>seht</b> → ✓ er <b>sieht</b>", "✗ sie <b>schlaft</b> → ✓ sie <b>schläft</b>", "✗ wir <b>fähren</b> / ich <b>isse</b> → ✓ wir <b>fahren</b> / ich <b>esse</b>"])
    return ("<p>Some verbs change their vowel in the present tense — but <b>only for du and er/sie/es</b>. Three groups: <b>e → i</b> (sprechen → spricht), <b>e → ie</b> (lesen → liest), <b>a → ä</b> (fahren → fährt). "
            "ich, wir, ihr, sie/Sie are regular (ich spreche, wir fahren).</p>" + TAB(None),
            ["e → i: sprechen, essen, geben, nehmen, helfen → er spricht, isst, gibt, nimmt, hilft.", "e → ie: lesen, sehen → er liest, sieht.", "a → ä: fahren, schlafen, waschen, tragen, laufen → er fährt, schläft, wäscht, trägt, läuft.", "Only du and er/sie/es! ich, wir, ihr — no change."],
            [("Er spricht gut Deutsch.", "He speaks German well."), ("Sie liest die Zeitung.", "She reads the newspaper."), ("Fährst du mit dem Bus?", "Are you going by bus?"), ("Wir fahren nach Polen.", "We're going to Poland.")],
            ["✗ er <b>nehmt</b> → ✓ er <b>nimmt</b>", "✗ er <b>seht</b> → ✓ er <b>sieht</b>", "✗ sie <b>schlaft</b> → ✓ sie <b>schläft</b>", "✗ wir <b>fähren</b> / ich <b>isse</b> → ✓ wir <b>fahren</b> / ich <b>esse</b>"])

RULE = rule(ELS, T, "lesen → er liest · fahren → er fährt", {l: B(l) for l in ("ru", "de", "en")})
