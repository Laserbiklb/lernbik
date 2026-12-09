# A1.12.1 welch-?
from _lib import rule, note, table

ELS = {
 "welcher": note("der-слово (кто? что?) → <b>welcher</b>: Welcher Rock? — Der blaue.", "der-Wort im Nominativ → <b>welcher</b>: Welcher Rock? — Der blaue.", "der-word (nominative) → <b>welcher</b>: Welcher Rock? — Der blaue."),
 "welche": note("die-слово и множественное число → <b>welche</b>: Welche Jacke? Welche Schuhe?", "die-Wort und Plural → <b>welche</b>: Welche Jacke? Welche Schuhe?", "die-word and plural → <b>welche</b>: Welche Jacke? Welche Schuhe?"),
 "welches": note("das-слово → <b>welches</b>: Welches Kleid? — Das rote.", "das-Wort → <b>welches</b>: Welches Kleid? — Das rote.", "das-word → <b>welches</b>: Welches Kleid? — Das rote."),
 "welchen": note("der-слово в Akkusativ (кого? что?) → <b>welchen</b>: Welchen Mantel nimmst du? — Den blauen.", "der-Wort im Akkusativ → <b>welchen</b>: Welchen Mantel nimmst du? — Den blauen.", "der-word in the accusative → <b>welchen</b>: Welchen Mantel nimmst du? — Den blauen."),
}
T = """
P|welcher|der → welcher|___ Rock gefällt dir?|Welcher|Welche;Welches;Welchen|Какая юбка тебе нравится?|Which skirt do you like?
P|welcher|der → welcher|___ Pullover ist billiger?|Welcher|Welche;Welches;Welchen|Какой свитер дешевле?|Which jumper is cheaper?
T|welcher|der → welcher|___ Bus fährt zum Bahnhof? (der Bus)|Welcher||Какой автобус едет к вокзалу?|Which bus goes to the station?
E|welcher|der → welcher|Welches Tag ist heute?|Welches|Welcher|Какой сегодня день?|What day is it today?
P|welcher|Antwort: der + -e|Welcher Schal ist deiner? — ___ grüne.|Der|Den;Die;Das|Какой шарф твой? — Зелёный.|Which scarf is yours? — The green one.
O|welcher|der → welcher|der Film — heute|Welcher Film läuft heute?||Фильм — сегодня. — Какой фильм идёт сегодня?|The film — today. — Which film is on today?
T|welcher|der → welcher|___ Zug ist schneller? (der Zug)|Welcher||Какой поезд быстрее?|Which train is faster?
P|welcher|der → welcher|___ Tisch ist frei?|Welcher|Welche;Welches;Welchen|Какой стол свободен?|Which table is free?
E|welcher|der → welcher|Welche Monat ist der schönste?|Welche|Welcher|Какой месяц самый красивый?|Which month is the nicest?
O|welcher|der → welcher|der Kuchen — lecker?|Welcher Kuchen ist lecker?||Пирог — вкусный? — Какой пирог вкусный?|The cake — tasty? — Which cake is tasty?
T|welcher|der → welcher|___ Arzt ist gut? (der Arzt)|Welcher||Какой врач хороший?|Which doctor is good?
P|welcher|der → welcher|___ Laden ist am Sonntag offen?|Welcher|Welche;Welches;Welchen|Какой магазин открыт в воскресенье?|Which shop is open on Sunday?
P|welche|die → welche|___ Jacke ist neu?|Welche|Welcher;Welches;Welchen|Какая куртка новая?|Which jacket is new?
P|welche|Plural → welche|___ Schuhe trägst du heute?|Welche|Welcher;Welches;Welchen|Какие туфли ты сегодня наденешь?|Which shoes are you wearing today?
T|welche|die → welche|___ Farbe magst du? (die Farbe)|Welche||Какой цвет тебе нравится?|Which colour do you like?
E|welche|die → welche|Welcher Tasche gehört dir?|Welcher|Welche|Какая сумка твоя?|Which bag is yours?
P|welche|Antwort: die + -e|Welche Bluse nimmst du? — ___ weiße.|Die|Den;Der;Das|Какую блузку ты берёшь? — Белую.|Which blouse are you taking? — The white one.
O|welche|die → welche|die Sprache — sprechen Sie?|Welche Sprache sprechen Sie?||Язык — вы говорите? — На каком языке вы говорите?|The language — do you speak? — Which language do you speak?
T|welche|Plural → welche|___ Bücher liest du gern? (die Bücher)|Welche||Какие книги ты любишь читать?|Which books do you like reading?
P|welche|die → welche|___ Straße ist das?|Welche|Welcher;Welches;Welchen|Какая это улица?|Which street is that?
E|welche|Plural → welche|Welches Hosen sind im Angebot?|Welches|Welche|Какие брюки по акции?|Which trousers are on offer?
O|welche|Plural → welche|die Kinder — sind deine?|Welche Kinder sind deine?||Дети — твои? — Какие дети твои?|The children — yours? — Which children are yours?
T|welche|die → welche|___ Nummer hast du? (die Nummer)|Welche||Какой у тебя номер?|What's your number?
P|welche|Plural → welche|___ Stiefel sind bequemer, die braunen oder die schwarzen?|Welche|Welcher;Welches;Welchen|Какие сапоги удобнее, коричневые или чёрные?|Which boots are more comfortable, the brown or the black ones?
P|welches|das → welches|___ Kleid kaufst du?|Welches|Welcher;Welche;Welchen|Какое платье ты покупаешь?|Which dress are you buying?
P|welches|das → welches|___ Hemd ist sauber?|Welches|Welcher;Welche;Welchen|Какая рубашка чистая?|Which shirt is clean?
T|welches|das → welches|___ Buch liest du gerade? (das Buch)|Welches||Какую книгу ты сейчас читаешь?|Which book are you reading at the moment?
E|welches|das → welches|Welcher T-Shirt ist das neue?|Welcher|Welches|Какая футболка новая?|Which T-shirt is the new one?
P|welches|Antwort: das + -e|Welches Auto ist deins? — ___ rote.|Das|Den;Der;Die|Какая машина твоя? — Красная.|Which car is yours? — The red one.
O|welches|das → welches|das Zimmer — ist frei?|Welches Zimmer ist frei?||Комната — свободна? — Какая комната свободна?|The room — free? — Which room is free?
T|welches|das → welches|___ Restaurant ist gut? (das Restaurant)|Welches||Какой ресторан хороший?|Which restaurant is good?
P|welches|das → welches|___ Brot möchten Sie?|Welches|Welcher;Welche;Welchen|Какой хлеб вы хотите?|Which bread would you like?
E|welches|das → welches|Welchen Fahrrad gehört Tom?|Welchen|Welches|Какой велосипед принадлежит Тому?|Which bike belongs to Tom?
O|welches|das → welches|das Datum — heute?|Welches Datum ist heute?||Дата — сегодня? — Какое сегодня число?|The date — today? — What's the date today?
T|welches|das → welches|___ Wort verstehst du nicht? (das Wort)|Welches||Какое слово ты не понимаешь?|Which word don't you understand?
P|welches|das → welches|___ Obst isst du am liebsten?|Welches|Welcher;Welche;Welchen|Какие фрукты ты любишь больше всего?|Which fruit do you like best?
P|welchen|Akk: welchen|___ Mantel nimmst du?|Welchen|Welcher;Welches;Welchem|Какое пальто ты берёшь?|Which coat are you taking?
P|welchen|Akk: welchen|___ Film möchtest du sehen?|Welchen|Welcher;Welches;Welchem|Какой фильм ты хочешь посмотреть?|Which film do you want to see?
T|welchen|Akk: welchen|___ Kuchen backst du? (der Kuchen, Akk)|Welchen||Какой пирог ты печёшь?|Which cake are you baking?
E|welchen|Akk: welchen|Welcher Pullover kaufst du?|Welcher|Welchen|Какой свитер ты покупаешь?|Which jumper are you buying?
P|welchen|Antwort: den + -en|Welchen Rock nimmst du? — ___ blauen.|Den|Der;Die;Das|Какую юбку ты берёшь? — Синюю.|Which skirt are you taking? — The blue one.
O|welchen|Akk: welchen|der Bus — nimmst du?|Welchen Bus nimmst du?||Автобус — ты садишься? — На какой автобус ты садишься?|The bus — are you taking? — Which bus are you taking?
T|welchen|Akk: welchen|___ Tee trinkst du gern? (der Tee, Akk)|Welchen||Какой чай ты любишь пить?|Which tea do you like to drink?
P|welchen|Akk: welchen|___ Beruf hast du?|Welchen|Welcher;Welches;Welchem|Какая у тебя профессия?|What's your job?
E|welchen|Akk: welchen|Welcher Wein empfehlen Sie?|Welcher|Welchen|Какое вино вы порекомендуете?|Which wine do you recommend?
O|welchen|Akk: welchen|der Salat — bestellst du?|Welchen Salat bestellst du?||Салат — ты заказываешь? — Какой салат ты заказываешь?|The salad — are you ordering? — Which salad are you ordering?
T|welchen|Akk: welchen|___ Schal findest du schöner? (der Schal, Akk)|Welchen||Какой шарф тебе кажется красивее?|Which scarf do you think is nicer?
P|welchen|Akk: welchen|___ Kurs besuchst du?|Welchen|Welcher;Welches;Welchem|Какой курс ты посещаешь?|Which course are you attending?
P|welchen|Antwort: den + -en|Welchen Stift möchtest du? — ___ roten.|Den|Der;Die;Das|Какую ручку ты хочешь? — Красную.|Which pen do you want? — The red one.
T|welchen|Akk: welchen|___ Platz möchten Sie? (der Platz, Akk)|Welchen||Какое место вы хотите?|Which seat would you like?
"""
TAB = lambda h: table(h[:2], [["der (Nom)", "<b>Welcher</b> Rock? — <b>Der</b> blaue."], ["die / Plural", "<b>Welche</b> Jacke? · <b>Welche</b> Schuhe? — <b>Die</b> rote(n)."], ["das", "<b>Welches</b> Kleid? — <b>Das</b> grüne."], ["der (Akk)", "<b>Welchen</b> Mantel nimmst du? — <b>Den</b> blauen."]])
def B(lang):
    t = {"ru": ["Род", "Пример"], "de": ["Genus", "Beispiel"], "en": ["Gender", "Example"]}[lang]
    if lang == "ru":
        return ("<p><b>welch-?</b> = «какой из?» — выбор из нескольких. Окончание повторяет артикль: de<b>r</b> → welche<b>r</b>, di<b>e</b> → welch<b>e</b>, da<b>s</b> → welche<b>s</b>, "
                "de<b>n</b> (Akkusativ) → welche<b>n</b>. В ответе — артикль + прилагательное: Der blaue.</p>" + TAB(t),
                ["Смотри на артикль: der → welcher, die → welche, das → welches.", "Если это дополнение (nehmen, kaufen …) и слово der → <b>welchen</b>.",
                 "Множественное число всегда → <b>welche</b>.", "Ответ коротко: Der blaue. / Die rote. / Den blauen."],
                [("Welcher Rock gefällt dir? — Der blaue.", "Какая юбка тебе нравится? — Синяя."), ("Welche Jacke ist neu?", "Какая куртка новая?"), ("Welches Kleid kaufst du?", "Какое платье ты покупаешь?"), ("Welchen Mantel nimmst du? — Den blauen.", "Какое пальто ты берёшь? — Синее.")],
                ["✗ <b>Welches</b> Tag (der Tag) → ✓ <b>Welcher</b> Tag", "✗ <b>Welcher</b> Pullover kaufst du? → ✓ <b>Welchen</b> Pullover …", "✗ <b>Welches</b> Hosen → ✓ <b>Welche</b> Hosen", "✗ — <b>Der</b> blauen (Akk) → ✓ — <b>Den</b> blauen"])
    if lang == "de":
        return ("<p><b>welch-?</b> fragt nach einer Auswahl. Die Endung ist wie beim Artikel: de<b>r</b> → welche<b>r</b>, di<b>e</b> → welch<b>e</b>, da<b>s</b> → welche<b>s</b>, de<b>n</b> → welche<b>n</b>. "
                "Antwort: Artikel + Adjektiv: Der blaue.</p>" + TAB(t),
                ["Artikel ansehen: der → welcher, die → welche, das → welches.", "Akkusativ mit der-Wort → <b>welchen</b>.", "Plural → immer <b>welche</b>.", "Kurze Antwort: Der blaue. / Den blauen."],
                [("Welcher Rock gefällt dir? — Der blaue.", ""), ("Welche Jacke ist neu?", ""), ("Welches Kleid kaufst du?", ""), ("Welchen Mantel nimmst du? — Den blauen.", "")],
                ["✗ <b>Welches</b> Tag → ✓ <b>Welcher</b> Tag", "✗ <b>Welcher</b> Pullover kaufst du? → ✓ <b>Welchen</b> Pullover …", "✗ <b>Welches</b> Hosen → ✓ <b>Welche</b> Hosen", "✗ — <b>Der</b> blauen (Akk) → ✓ — <b>Den</b> blauen"])
    return ("<p><b>welch-?</b> = \"which?\" — choosing from several. The ending copies the article: de<b>r</b> → welche<b>r</b>, di<b>e</b> → welch<b>e</b>, da<b>s</b> → welche<b>s</b>, "
            "de<b>n</b> (accusative) → welche<b>n</b>. The answer: article + adjective: Der blaue.</p>" + TAB(t),
            ["Look at the article: der → welcher, die → welche, das → welches.", "Object (nehmen, kaufen …) with a der-word → <b>welchen</b>.",
             "Plural is always <b>welche</b>.", "Short answer: Der blaue. / Die rote. / Den blauen."],
            [("Welcher Rock gefällt dir? — Der blaue.", "Which skirt do you like? — The blue one."), ("Welche Jacke ist neu?", "Which jacket is new?"), ("Welches Kleid kaufst du?", "Which dress are you buying?"), ("Welchen Mantel nimmst du? — Den blauen.", "Which coat are you taking? — The blue one.")],
            ["✗ <b>Welches</b> Tag (der Tag) → ✓ <b>Welcher</b> Tag", "✗ <b>Welcher</b> Pullover kaufst du? → ✓ <b>Welchen</b> Pullover …", "✗ <b>Welches</b> Hosen → ✓ <b>Welche</b> Hosen", "✗ — <b>Der</b> blauen (acc.) → ✓ — <b>Den</b> blauen"])

RULE = rule(ELS, T, "Welcher Rock? — Der blaue.", {l: B(l) for l in ("ru", "de", "en")})
