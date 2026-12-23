# A2.7.2 Verben mit Dativ und Akkusativ
from _lib import rule, note, table

ELS = {
 "Dativ": note("Кому? (человек) → <b>Dativ</b>: dem Kind, meiner Mutter, ihm, ihr.", "Wem? (die Person) → <b>Dativ</b>: dem Kind, meiner Mutter, ihm, ihr.", "To whom? (the person) → <b>dative</b>: dem Kind, meiner Mutter, ihm, ihr."),
 "Akkusativ": note("Что? (вещь) → <b>Akkusativ</b>: einen Teddybären, das Buch, ihn.", "Was? (die Sache) → <b>Akkusativ</b>: einen Teddybären, das Buch, ihn.", "What? (the thing) → <b>accusative</b>: einen Teddybären, das Buch, ihn."),
 "es ihm": note("Два местоимения: сначала Akkusativ, потом Dativ — Ich gebe <b>es ihm</b>.", "Zwei Pronomen: erst Akkusativ, dann Dativ — Ich gebe <b>es ihm</b>.", "Two pronouns: accusative first, then dative — Ich gebe <b>es ihm</b>."),
}
T = """
P|Dativ|schenken|Ich schenke ___ Mutter Blumen.|meiner|meine;meinen;mein|Я дарю маме цветы.|I'm giving my mother flowers.
P|Dativ|geben|Gib ___ Kind bitte einen Apfel!|dem|das;den;der|Дай, пожалуйста, ребёнку яблоко!|Please give the child an apple!
T|Dativ|zeigen|Ich zeige ___ (der Gast) die Wohnung.|dem Gast||Я показываю гостю квартиру.|I'm showing the guest the flat.
E|Dativ|schicken|Ich schicke meinen Freund eine Karte.|meinen|meinem|Я отправляю другу открытку.|I'm sending my friend a card.
P|Dativ|wünschen|Wir wünschen ___ alles Gute!|dir|dich;du;dein|Желаем тебе всего хорошего!|We wish you all the best!
T|Dativ|erklären|Kannst du ___ (ich) die Aufgabe erklären?|mir||Можешь объяснить мне задание?|Can you explain the task to me?
P|Dativ|kaufen|Er kauft ___ Tochter ein Fahrrad.|seiner|seine;seinen;sein|Он покупает дочери велосипед.|He's buying his daughter a bike.
E|Dativ|bringen|Bringst du die Oma einen Kaffee?|die|der|Ты принесёшь бабушке кофе?|Will you bring grandma a coffee?
P|Dativ|geben|Ich gebe ___ Kindern Geld für Eis.|den|die;der;dem|Я даю детям деньги на мороженое.|I give the children money for ice cream.
T|Dativ|schenken|Was schenkst du ___ (dein Vater)?|deinem Vater||Что ты подаришь папе?|What are you giving your father?
P|Dativ|zeigen|Zeig ___ bitte das Foto!|uns|wir;unser;unsere|Покажи нам, пожалуйста, фото!|Please show us the photo!
E|Dativ|wünschen|Ich wünsche Sie einen schönen Tag.|Sie|Ihnen|Желаю вам хорошего дня.|Have a nice day.
P|Dativ|schicken|Wir schicken ___ eine Einladung.|euch|euer;eure;eurer|Мы отправим вам приглашение.|We'll send you an invitation.
T|Dativ|leihen|Kannst du ___ (ich) dein Fahrrad leihen?|mir||Можешь одолжить мне свой велосипед?|Can you lend me your bike?
P|Dativ|erzählen|Die Mutter erzählt ___ Kindern eine Geschichte.|den|die;der;dem|Мама рассказывает детям сказку.|The mother tells the children a story.
P|Dativ|empfehlen|Können Sie ___ ein Restaurant empfehlen?|mir|mich;ich;mein|Можете порекомендовать мне ресторан?|Can you recommend a restaurant to me?
P|Akkusativ|schenken|Ich schenke meinem Sohn ___ Teddybären.|einen|ein;einem;eine|Я дарю сыну плюшевого мишку.|I'm giving my son a teddy bear.
P|Akkusativ|geben|Gibst du mir bitte ___ Löffel?|den|dem;der;des|Дашь мне, пожалуйста, ложку?|Can you pass me the spoon, please?
T|Akkusativ|kaufen|Ich kaufe meiner Frau ___ (ein Ring).|einen Ring||Я покупаю жене кольцо.|I'm buying my wife a ring.
E|Akkusativ|schicken|Ich schicke dir einem Link.|einem|einen|Я пришлю тебе ссылку.|I'll send you a link.
P|Akkusativ|zeigen|Zeig mir ___ neuen Rucksack!|deinen|deinem;dein;deine|Покажи мне свой новый рюкзак!|Show me your new rucksack!
T|Akkusativ|bringen|Der Kellner bringt uns ___ (der Salat).|den Salat||Официант приносит нам салат.|The waiter brings us the salad.
P|Akkusativ|erklären|Der Lehrer erklärt uns ___ Regel.|die|der;den;dem|Учитель объясняет нам правило.|The teacher explains the rule to us.
E|Akkusativ|geben|Kannst du mir deinem Stift geben?|deinem|deinen|Можешь дать мне свою ручку?|Can you give me your pen?
P|Akkusativ|schenken|Wir schenken ihr ___ Kochbuch.|ein|einen;einem;eine|Мы дарим ей кулинарную книгу.|We're giving her a cookbook.
T|Akkusativ|leihen|Leihst du mir ___ (dein Auto)?|dein Auto||Одолжишь мне свою машину?|Will you lend me your car?
P|Akkusativ|empfehlen|Ich empfehle dir ___ Film.|diesen|diesem;dieser;dieses|Я советую тебе этот фильм.|I recommend this film to you.
E|Akkusativ|kaufen|Sie kauft ihrem Mann einer Pullover.|einer|einen|Она покупает мужу свитер.|She's buying her husband a jumper.
P|Akkusativ|bringen|Bringst du mir ___ Brief?|den|dem;der;des|Принесёшь мне письмо?|Will you bring me the letter?
T|Akkusativ|schreiben|Ich schreibe meiner Oma ___ (ein Brief).|einen Brief||Я пишу бабушке письмо.|I'm writing my grandma a letter.
P|Akkusativ|zeigen|Der Vermieter zeigt uns ___ Keller.|den|dem;der;das|Арендодатель показывает нам подвал.|The landlord shows us the cellar.
P|Akkusativ|erzählen|Erzähl mir ___ Witz!|einen|einem;ein;eine|Расскажи мне анекдот!|Tell me a joke!
P|es ihm|geben|Hast du dem Kind das Buch gegeben? — Ja, ich habe ___ gegeben.|es ihm|ihm es;ihn ihm;es ihn|Ты дал ребёнку книгу? — Да, дал.|Did you give the child the book? — Yes, I gave it to him.
P|es ihm|zeigen|Zeigst du mir das Foto? — Ja, ich zeige ___ dir.|es|ihn;ihm;sie|Покажешь мне фото? — Да, покажу тебе его.|Will you show me the photo? — Yes, I'll show it to you.
T|es ihm|schenken|Wem schenkst du den Ring? — Ich schenke ___ meiner Frau. (der Ring)|ihn||Кому ты даришь кольцо? — Дарю его жене.|Who are you giving the ring to? — I'm giving it to my wife.
P|es ihm|geben|Wo ist der Schlüssel? Hast du ihn Tom gegeben? — Ja, ich habe ___ gegeben.|ihn ihm|ihm ihn;ihn ihn;er ihm|Где ключ? Ты отдал его Тому? — Да, я отдал его ему.|Where is the key? Did you give it to Tom? — Yes, I gave it to him.
O|es ihm|geben|Das Geld ist für Anna?|Ich gebe es ihr.||Деньги для Анны? — Да, я отдам их ей.|Is the money for Anna? — Yes, I'll give it to her.
P|es ihm|bringen|Bringst du der Oma die Zeitung? — Ja, ich bringe ___ ihr.|sie|ihr;ihn;es|Принесёшь бабушке газету? — Да, принесу ей.|Will you bring grandma the paper? — Yes, I'll bring it to her.
T|es ihm|erklären|Verstehst du die Regel nicht? Ich erkläre ___ dir. (die Regel)|sie||Не понимаешь правило? Я объясню его тебе.|Don't you understand the rule? I'll explain it to you.
O|es ihm|schicken|Die Fotos? — Ich schicke sie …|Ich schicke sie euch morgen.||Фото? — Пришлю вам завтра.|The photos? — I'll send them to you tomorrow.
P|es ihm|leihen|Leihst du ihm das Auto? — Nein, ich leihe ___ nicht.|es ihm|ihm es;ihn ihm;es ihn|Ты одолжишь ему машину? — Нет, не одолжу.|Will you lend him the car? — No, I won't lend it to him.
E|es ihm|zeigen|Das Zimmer? Ich zeige ihn Ihnen gleich.|ihn|es|Комната? Я сейчас вам её покажу.|The room? I'll show it to you right away.
T|es ihm|kaufen|Der Pullover ist schön. Ich kaufe ___ meinem Bruder. (der Pullover)|ihn||Свитер красивый. Куплю его брату.|The jumper is nice. I'll buy it for my brother.
O|es ihm|geben|Die Hausaufgaben? — Ich gebe sie …|Ich gebe sie dem Lehrer.||Домашку? — Я отдам её учителю.|The homework? — I'll give it to the teacher.
P|es ihm|schenken|Das Buch ist für Anna? — Ja, ich schenke ___ zum Geburtstag.|es ihr|ihr es;sie ihr;es sie|Книга для Анны? — Да, дарю ей на день рождения.|Is the book for Anna? — Yes, I'm giving it to her for her birthday.
O|Dativ|schenken|Geschenk für die Mutter: Blumen|Ich schenke meiner Mutter Blumen.||Подарок маме: цветы. — Я дарю маме цветы.|Present for mum: flowers. — I'm giving my mother flowers.
O|Dativ|wünschen|Geburtstag!|Wir wünschen dir alles Gute.||День рождения! — Желаем тебе всего хорошего.|Birthday! — We wish you all the best.
O|Akkusativ|zeigen|Neue Wohnung|Ich zeige dir die Wohnung.||Новая квартира. — Я покажу тебе квартиру.|New flat. — I'll show you the flat.
O|Akkusativ|kaufen|Für den Sohn: ein Fahrrad|Er kauft seinem Sohn ein Fahrrad.||Для сына: велосипед. — Он покупает сыну велосипед.|For the son: a bike. — He's buying his son a bike.
O|Dativ|erklären|Der Lehrer und die Klasse|Der Lehrer erklärt den Schülern die Regel.||Учитель и класс. — Учитель объясняет ученикам правило.|The teacher and the class. — The teacher explains the rule to the pupils.
"""
TAB = lambda h: table(h, [["Ich schenke", "<b>meinem Sohn</b>", "<b>einen Teddybären</b>."], ["Ich gebe", "<b>dem Kind</b>", "<b>das Buch</b>."], ["Ich gebe", "<b>ihm</b>", "<b>das Buch</b>."], ["Ich gebe", "<b>es</b>", "<b>ihm</b>."]])
def B(lang):
    if lang == "ru":
        return ("<p>Глаголы geben, schenken, zeigen, bringen, schicken, kaufen, erklären, erzählen, leihen, wünschen, empfehlen имеют два дополнения: "
                "<b>кому?</b> — человек в <b>Dativ</b>, <b>что?</b> — вещь в <b>Akkusativ</b>. Обычно сначала Dativ, потом Akkusativ. "
                "Но если оба — местоимения, сначала Akkusativ: Ich gebe <b>es ihm</b>.</p>" + TAB(["", "кому? (Dativ)", "что? (Akkusativ)"]),
                ["Кому? → Dativ: dem / der / den …-n, meinem / meiner, mir, dir, ihm, ihr, uns, euch, Ihnen.", "Что? → Akkusativ: den / einen (m), die, das, ihn.",
                 "Два существительных или Dativ-местоимение + существительное: сначала <b>кому</b>, потом <b>что</b>. Местоимение всегда стоит раньше существительного: Ich schenke <b>ihn</b> meiner Frau.", "Два местоимения: сначала <b>что</b>, потом <b>кому</b> — es ihm, ihn ihr, sie dir."],
                [("Ich schenke meiner Mutter Blumen.", "Я дарю маме цветы."), ("Gib dem Kind bitte einen Apfel!", "Дай ребёнку яблоко!"),
                 ("Wir wünschen dir alles Gute.", "Желаем тебе всего хорошего."), ("Ich gebe es ihm morgen.", "Я отдам это ему завтра.")],
                ["✗ Ich schicke mein<b>en</b> Freund eine Karte → ✓ mein<b>em</b> Freund (кому → Dativ)", "✗ Ich wünsche <b>Sie</b> einen schönen Tag → ✓ <b>Ihnen</b>",
                 "✗ Ich habe <b>ihm ihn</b> gegeben → ✓ <b>ihn ihm</b> (сначала Akkusativ)", "✗ Kannst du mir dein<b>em</b> Stift geben? → ✓ dein<b>en</b> Stift (что → Akk)"])
    if lang == "de":
        return ("<p>Verben wie geben, schenken, zeigen, bringen, schicken, kaufen, erklären, erzählen, leihen, wünschen, empfehlen haben zwei Objekte: "
                "<b>wem?</b> — die Person im <b>Dativ</b>, <b>was?</b> — die Sache im <b>Akkusativ</b>. Meist kommt erst der Dativ, dann der Akkusativ. "
                "Sind beide Pronomen, kommt erst der Akkusativ: Ich gebe <b>es ihm</b>.</p>" + TAB(["", "wem? (Dativ)", "was? (Akkusativ)"]),
                ["Wem? → Dativ: dem / der / den …-n, meinem / meiner, mir, dir, ihm, ihr, uns, euch, Ihnen.", "Was? → Akkusativ: den / einen (m), die, das, ihn.",
                 "Zwei Nomen oder Dativpronomen + Nomen: erst <b>wem</b>, dann <b>was</b>. Ein Pronomen steht immer vor dem Nomen: Ich schenke <b>ihn</b> meiner Frau.", "Zwei Pronomen: erst <b>was</b>, dann <b>wem</b> — es ihm, ihn ihr, sie dir."],
                [("Ich schenke meiner Mutter Blumen.", ""), ("Gib dem Kind bitte einen Apfel!", ""), ("Wir wünschen dir alles Gute.", ""), ("Ich gebe es ihm morgen.", "")],
                ["✗ Ich schicke mein<b>en</b> Freund eine Karte → ✓ mein<b>em</b> Freund (wem → Dativ)", "✗ Ich wünsche <b>Sie</b> einen schönen Tag → ✓ <b>Ihnen</b>",
                 "✗ Ich habe <b>ihm ihn</b> gegeben → ✓ <b>ihn ihm</b> (erst Akkusativ)", "✗ Kannst du mir dein<b>em</b> Stift geben? → ✓ dein<b>en</b> Stift (was → Akk)"])
    return ("<p>Verbs like geben, schenken, zeigen, bringen, schicken, kaufen, erklären, erzählen, leihen, wünschen, empfehlen have two objects: "
            "<b>to whom?</b> — the person in the <b>dative</b> (Dativ), <b>what?</b> — the thing in the <b>accusative</b> (Akkusativ). Usually the dative comes first. "
            "If both are pronouns, the accusative comes first: Ich gebe <b>es ihm</b>.</p>" + TAB(["", "to whom? (Dativ)", "what? (Akkusativ)"]),
            ["To whom? → dative: dem / der / den …-n, meinem / meiner, mir, dir, ihm, ihr, uns, euch, Ihnen.", "What? → accusative: den / einen (m), die, das, ihn.",
             "Two nouns, or a dative pronoun + noun: <b>to whom</b> first, then <b>what</b>. A pronoun always comes before a noun: Ich schenke <b>ihn</b> meiner Frau.", "Two pronouns: <b>what</b> first, then <b>to whom</b> — es ihm, ihn ihr, sie dir."],
            [("Ich schenke meiner Mutter Blumen.", "I'm giving my mother flowers."), ("Gib dem Kind bitte einen Apfel!", "Give the child an apple, please!"),
             ("Wir wünschen dir alles Gute.", "We wish you all the best."), ("Ich gebe es ihm morgen.", "I'll give it to him tomorrow.")],
            ["✗ Ich schicke mein<b>en</b> Freund eine Karte → ✓ mein<b>em</b> Freund (to whom → dative)", "✗ Ich wünsche <b>Sie</b> einen schönen Tag → ✓ <b>Ihnen</b>",
             "✗ Ich habe <b>ihm ihn</b> gegeben → ✓ <b>ihn ihm</b> (accusative first)", "✗ Kannst du mir dein<b>em</b> Stift geben? → ✓ dein<b>en</b> Stift (what → acc.)"])

RULE = rule(ELS, T, "Ich schenke meiner Mutter Blumen. · Ich gebe es ihm.", {l: B(l) for l in ("ru", "de", "en")})
