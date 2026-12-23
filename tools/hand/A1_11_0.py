# A1.11.0 Pronomen im Dativ
from _lib import rule, note, table

ELS = {
 "mir": note("ich → <b>mir</b>, du → <b>dir</b>: Kannst du <b>mir</b> helfen? Das gefällt <b>dir</b>.", "ich → <b>mir</b>, du → <b>dir</b>.", "ich → <b>mir</b>, du → <b>dir</b>: Kannst du <b>mir</b> helfen?"),
 "ihm": note("er / es → <b>ihm</b>, sie → <b>ihr</b>: Ich helfe <b>ihm</b>. Das Kleid steht <b>ihr</b>.", "er / es → <b>ihm</b>, sie → <b>ihr</b>.", "er / es → <b>ihm</b>, sie → <b>ihr</b>: Ich helfe <b>ihm</b>."),
 "uns": note("wir → <b>uns</b>, ihr → <b>euch</b>: Das schmeckt <b>uns</b>. Gefällt <b>euch</b> die Stadt?", "wir → <b>uns</b>, ihr → <b>euch</b>.", "wir → <b>uns</b>, ihr → <b>euch</b>: Das schmeckt <b>uns</b>."),
 "Ihnen": note("Sie (вежливо) → <b>Ihnen</b>, sie (они) → <b>ihnen</b>: Wie geht es <b>Ihnen</b>?", "Sie → <b>Ihnen</b>, sie (Plural) → <b>ihnen</b>.", "Sie (polite) → <b>Ihnen</b>, sie (they) → <b>ihnen</b>: Wie geht es <b>Ihnen</b>?"),
}
T = """
P|mir|ich → mir|Kannst du ___ morgen helfen?|mir|mich;ich;mein|Ты можешь мне завтра помочь?|Can you help me tomorrow?
P|mir|du → dir|Gefällt ___ die neue Lampe?|dir|dich;du;dein|Тебе нравится новая лампа?|Do you like the new lamp?
T|mir|ich → mir|Die Suppe schmeckt ___ sehr gut. (ich)|mir||Суп мне очень нравится.|I really like the soup.
E|mir|ich → mir|Mein Bruder hilft mich bei den Hausaufgaben.|mich|mir|Брат помогает мне с домашкой.|My brother helps me with my homework.
P|mir|du → dir|Ich gebe ___ das Buch morgen.|dir|dich;du;deiner|Я дам тебе книгу завтра.|I'll give you the book tomorrow.
T|mir|du → dir|Hallo Lena! Wie geht es ___? (du)|dir||Как у тебя дела?|How are you?
O|mir|ich → mir|gefallen — die Jacke — ich|Die Jacke gefällt mir.|Mir gefällt die Jacke.|Нравиться — куртка — я. — Мне нравится куртка.|Like — the jacket — me. — I like the jacket.
E|mir|du → dir|Gehört dich das Fahrrad?|dich|dir|Это твой велосипед?|Does the bike belong to you?
P|mir|ich → mir|Die Schuhe passen ___ nicht.|mir|mich;ich;meine|Туфли мне не подходят.|The shoes don't fit me.
T|mir|du → dir|Ich danke ___! (du)|dir||Спасибо тебе!|Thank you!
P|mir|ich → mir|Gib ___ bitte das Salz!|mir|mich;ich;mein|Дай мне, пожалуйста, соль!|Pass me the salt, please!
O|mir|du → dir|Hilfe — ich — du|Ich helfe dir.||Помощь — я — ты. — Я помогу тебе.|Help — I — you. — I'll help you.
T|mir|ich → mir|Kannst du ___ das erklären? (ich)|mir||Можешь мне это объяснить?|Can you explain that to me?
P|ihm|er → ihm|Das ist Tom. Ich helfe ___.|ihm|ihn;er;ihr|Это Том. Я ему помогаю.|That's Tom. I'm helping him.
P|ihm|sie → ihr|Das ist Anna. Das Kleid steht ___ gut.|ihr|sie;ihm;ihnen|Это Анна. Платье ей идёт.|That's Anna. The dress suits her.
T|ihm|er → ihm|Mein Opa hat Geburtstag. Ich schenke ___ ein Buch. (er)|ihm||У дедушки день рождения. Я дарю ему книгу.|It's my grandad's birthday. I'm giving him a book.
E|ihm|er → ihm|Peter ist krank. Ich bringe ihn Suppe.|ihn|ihm|Петер болен. Я приношу ему суп.|Peter is ill. I'm bringing him soup.
P|ihm|sie → ihr|Maria hat Hunger. Die Pizza schmeckt ___.|ihr|sie;ihm;ihre|Мария голодна. Пицца ей нравится.|Maria is hungry. She likes the pizza.
T|ihm|sie → ihr|Wie geht es deiner Mutter? — Es geht ___ gut. (sie)|ihr||Как дела у твоей мамы? — У неё всё хорошо.|How is your mother? — She's fine.
O|ihm|er → ihm|antworten — ich — er|Ich antworte ihm.||Отвечать — я — он. — Я отвечаю ему.|Answer — I — he. — I answer him.
E|ihm|sie → ihr|Lisa hat Geburtstag. Wir gratulieren sie.|sie|ihr|У Лизы день рождения. Мы её поздравляем.|It's Lisa's birthday. We congratulate her.
P|ihm|es → ihm|Das Kind weint. Was fehlt ___?|ihm|ihn;es;ihr|Ребёнок плачет. Что с ним?|The child is crying. What's wrong with it?
T|ihm|er → ihm|Gehört das Auto Herrn Klein? — Ja, es gehört ___. (er)|ihm||Машина принадлежит господину Кляйну? — Да, ему.|Does the car belong to Mr Klein? — Yes, it belongs to him.
P|ihm|sie → ihr|Frau Weber sucht den Weg. Ich zeige ___ den Weg.|ihr|sie;ihm;Ihnen|Госпожа Вебер ищет дорогу. Я показываю ей дорогу.|Mrs Weber is looking for the way. I show her the way.
O|ihm|sie → ihr|gefallen — die Stadt — sie (Anna)|Die Stadt gefällt ihr.|Ihr gefällt die Stadt.|Нравиться — город — она. — Ей нравится город.|Like — the town — she. — She likes the town.
P|ihm|er → ihm|Ben hat Durst. Gib ___ ein Glas Wasser.|ihm|ihn;er;sein|Бен хочет пить. Дай ему стакан воды.|Ben is thirsty. Give him a glass of water.
P|uns|wir → uns|Das Essen schmeckt ___ sehr gut.|uns|wir;unser;unsere|Еда нам очень нравится.|We really like the food.
P|uns|ihr → euch|Gefällt ___ die neue Wohnung?|euch|euer;eure;eurem|Вам нравится новая квартира?|Do you (all) like the new flat?
T|uns|wir → uns|Könnt ihr ___ helfen? (wir)|uns||Вы можете нам помочь?|Can you help us?
E|uns|ihr → euch|Kinder, ich helfe eure gleich bei den Hausaufgaben.|eure|euch|Дети, я сейчас помогу вам с домашним заданием.|Kids, I'll help you with your homework in a moment.
P|uns|ihr → euch|Wie geht es ___, Kinder?|euch|eure;euer;eurem|Как у вас дела, дети?|How are you, children?
T|uns|wir → uns|Der Lehrer erklärt ___ die Grammatik. (wir)|uns||Учитель объясняет нам грамматику.|The teacher explains the grammar to us.
O|uns|wir → uns|gehören — der Garten — wir|Der Garten gehört uns.|Uns gehört der Garten.|Принадлежать — сад — мы. — Сад принадлежит нам.|Belong — the garden — we. — The garden belongs to us.
E|uns|wir → uns|Der Kuchen schmeckt wir sehr.|wir|uns|Пирог нам очень нравится.|We really like the cake.
P|uns|ihr → euch|Ich danke ___ für die Hilfe!|euch|eure;euer;eurer|Спасибо вам за помощь!|Thank you (all) for your help!
T|uns|ihr → euch|Passt ___ der Termin am Montag? (ihr)|euch||Вам подходит встреча в понедельник?|Does the appointment on Monday suit you (all)?
O|uns|ihr → euch|zeigen — ich — ihr — die Fotos|Ich zeige euch die Fotos.||Показать — я — вы — фото. — Я покажу вам фото.|Show — I — you (all) — the photos. — I'll show you the photos.
P|uns|wir → uns|Unsere Eltern schenken ___ ein Auto.|uns|wir;unser;unsere|Родители дарят нам машину.|Our parents are giving us a car.
P|Ihnen|Sie → Ihnen|Wie geht es ___, Herr Müller?|Ihnen|Sie;Ihr;Ihre|Как у вас дела, господин Мюллер?|How are you, Mr Müller?
P|Ihnen|Sie → Ihnen|Kann ich ___ helfen?|Ihnen|Sie;Ihr;Ihre|Могу я вам помочь?|Can I help you?
T|Ihnen|Sie → Ihnen|Gefällt ___ das Hotel, Frau Schmidt? (Sie)|Ihnen||Вам нравится отель, госпожа Шмидт?|Do you like the hotel, Mrs Schmidt?
E|Ihnen|Sie → Ihnen|Ich danke Sie für Ihre Hilfe.|Sie|Ihnen|Благодарю вас за помощь.|Thank you for your help.
P|Ihnen|sie → ihnen|Die Kinder spielen. Das Spiel gefällt ___.|ihnen|sie;ihr;Ihnen|Дети играют. Игра им нравится.|The children are playing. They like the game.
T|Ihnen|sie → ihnen|Meine Eltern kommen. Ich zeige ___ die Stadt. (sie, Plural)|ihnen||Мои родители приезжают. Я покажу им город.|My parents are coming. I'll show them the town.
O|Ihnen|Sie → Ihnen|schmecken — der Kaffee — Sie?|Schmeckt Ihnen der Kaffee?||Нравиться (вкус) — кофе — вы? — Вам нравится кофе?|Taste — the coffee — you? — Do you like the coffee?
E|Ihnen|sie → ihnen|Die Gäste haben Hunger. Wir geben sie Brot.|sie|ihnen|Гости голодны. Мы даём им хлеб.|The guests are hungry. We give them bread.
P|Ihnen|Sie → Ihnen|Passt ___ 10 Uhr, Frau Doktor?|Ihnen|Sie;Ihr;Ihre|Вам подходит 10 часов, доктор?|Does 10 o'clock suit you, doctor?
T|Ihnen|Sie → Ihnen|Ich gebe ___ meine Telefonnummer. (Sie)|Ihnen||Я дам вам свой номер телефона.|I'll give you my phone number.
O|Ihnen|sie → ihnen|gehören — die Häuser — sie (Plural)|Die Häuser gehören ihnen.|Ihnen gehören die Häuser.|Принадлежать — дома — они. — Дома принадлежат им.|Belong — the houses — they. — The houses belong to them.
P|Ihnen|sie → ihnen|Die Nachbarn fahren weg. Ich gieße ___ die Blumen.|ihnen|sie;ihr;Ihnen|Соседи уезжают. Я поливаю им цветы.|The neighbours are going away. I water their flowers for them.
"""
TAB = lambda h: table(["Nom", "Dativ"], [["ich / du", "<b>mir</b> / <b>dir</b>"], ["er / es / sie", "<b>ihm</b> / <b>ihm</b> / <b>ihr</b>"], ["wir / ihr", "<b>uns</b> / <b>euch</b>"], ["sie / Sie", "<b>ihnen</b> / <b>Ihnen</b>"]])
VERBS = "helfen, danken, gefallen, gehören, schmecken, passen, antworten, gratulieren · geben, schenken, zeigen, erklären (wem? + was?)"
def B(lang):
    if lang == "ru":
        return ("<p>Dativ отвечает на вопрос <b>кому?</b> (wem?). Местоимения в Dativ: mir, dir, ihm, ihr, uns, euch, ihnen, Ihnen. "
                "Некоторые глаголы всегда требуют Dativ: <i>" + VERBS + "</i>.</p>" + TAB(None),
                ["«Мне, тебе, ему …» → Dativ: <b>mir</b>, <b>dir</b>, <b>ihm</b> …", "helfen, gefallen, schmecken, gehören, passen, danken → всегда Dativ: Ich helfe <b>dir</b> (не dich!).",
                 "geben / schenken / zeigen: кому → Dativ, что → Akkusativ: Ich gebe <b>dir</b> das Buch.", "Gefällt dir …? = Тебе нравится …? (кто нравится — подлежащее)."],
                [("Kannst du mir helfen?", "Можешь мне помочь?"), ("Die Jacke gefällt ihr.", "Ей нравится куртка."), ("Das Essen schmeckt uns.", "Нам нравится еда."), ("Wie geht es Ihnen?", "Как у вас дела?")],
                ["✗ hilft <b>mich</b> → ✓ hilft <b>mir</b>", "✗ ich bringe <b>ihn</b> Suppe → ✓ <b>ihm</b>", "✗ Ich danke <b>Sie</b> → ✓ <b>Ihnen</b>", "✗ wir gratulieren <b>sie</b> → ✓ <b>ihr</b>"])
    if lang == "de":
        return ("<p>Der Dativ antwortet auf <b>Wem?</b>. Pronomen: mir, dir, ihm, ihr, uns, euch, ihnen, Ihnen. "
                "Diese Verben brauchen den Dativ: <i>" + VERBS + "</i>.</p>" + TAB(None),
                ["Wem? → <b>mir</b>, <b>dir</b>, <b>ihm</b> …", "helfen, gefallen, schmecken, gehören, passen, danken → Dativ.", "geben / schenken / zeigen: wem → Dativ, was → Akkusativ.", "Gefällt dir …? — das Ding ist das Subjekt."],
                [("Kannst du mir helfen?", ""), ("Die Jacke gefällt ihr.", ""), ("Das Essen schmeckt uns.", ""), ("Wie geht es Ihnen?", "")],
                ["✗ hilft <b>mich</b> → ✓ hilft <b>mir</b>", "✗ ich bringe <b>ihn</b> Suppe → ✓ <b>ihm</b>", "✗ Ich danke <b>Sie</b> → ✓ <b>Ihnen</b>", "✗ wir gratulieren <b>sie</b> → ✓ <b>ihr</b>"])
    return ("<p>The dative answers <b>to whom?</b> (wem?). Dative pronouns: mir, dir, ihm, ihr, uns, euch, ihnen, Ihnen. "
            "Some verbs always take the dative: <i>" + VERBS + "</i>.</p>" + TAB(None),
            ["\"To me, to you, to him …\" → dative: <b>mir</b>, <b>dir</b>, <b>ihm</b> …", "helfen, gefallen, schmecken, gehören, passen, danken → always dative: Ich helfe <b>dir</b> (not dich!).",
             "geben / schenken / zeigen: to whom → dative, what → accusative: Ich gebe <b>dir</b> das Buch.", "Gefällt dir …? = Do you like …? (the thing liked is the subject)."],
            [("Kannst du mir helfen?", "Can you help me?"), ("Die Jacke gefällt ihr.", "She likes the jacket."), ("Das Essen schmeckt uns.", "We like the food."), ("Wie geht es Ihnen?", "How are you?")],
            ["✗ hilft <b>mich</b> → ✓ hilft <b>mir</b>", "✗ ich bringe <b>ihn</b> Suppe → ✓ <b>ihm</b>", "✗ Ich danke <b>Sie</b> → ✓ <b>Ihnen</b>", "✗ wir gratulieren <b>sie</b> → ✓ <b>ihr</b>"])

RULE = rule(ELS, T, "Kannst du mir helfen?", {l: B(l) for l in ("ru", "de", "en")})
