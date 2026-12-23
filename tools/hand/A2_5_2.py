# A2.5.2 Personalpronomen im Dativ (Wiederholung)
from _lib import rule, note, table

ELS = {
 "mir": note("ich → кому? <b>mir</b> (кого? — mich).", "ich → wem? <b>mir</b> (wen? — mich).", "ich → to whom? <b>mir</b> (whom? — mich)."),
 "dir": note("du → кому? <b>dir</b> (кого? — dich).", "du → wem? <b>dir</b> (wen? — dich).", "du → to whom? <b>dir</b> (whom? — dich)."),
 "ihm": note("er / es → кому? <b>ihm</b> (кого? — ihn / es).", "er / es → wem? <b>ihm</b> (wen? — ihn / es).", "er / es → to whom? <b>ihm</b> (whom? — ihn / es)."),
 "ihr": note("sie (она) → кому? <b>ihr</b> (кого? — sie).", "sie (Singular) → wem? <b>ihr</b> (wen? — sie).", "sie (she) → to whom? <b>ihr</b> (whom? — sie)."),
 "uns": note("wir → <b>uns</b>, ihr → <b>euch</b> (в Dativ и Akkusativ одинаково).", "wir → <b>uns</b>, ihr → <b>euch</b> (Dativ = Akkusativ).", "wir → <b>uns</b>, ihr → <b>euch</b> (same in dative and accusative)."),
 "Ihnen": note("Sie (вы, вежливо) → <b>Ihnen</b>; sie (они) → <b>ihnen</b>.", "Sie (höflich) → <b>Ihnen</b>; sie (Plural) → <b>ihnen</b>.", "Sie (polite you) → <b>Ihnen</b>; sie (they) → <b>ihnen</b>."),
}
T = """
P|mir|helfen + Dat|Kannst du ___ helfen?|mir|mich;ich;mein|Можешь мне помочь?|Can you help me?
P|mir|gefallen + Dat|Das Kleid gefällt ___ sehr.|mir|mich;ich;meiner|Платье мне очень нравится.|I really like the dress.
T|mir|geben + Dat|Gib ___ bitte das Salz! (ich)|mir||Дай мне, пожалуйста, соль!|Pass me the salt, please!
E|mir|helfen|Danke, dass du mich geholfen hast.|mich|mir|Спасибо, что помог мне.|Thanks for helping me.
P|mir|schmecken + Dat|Der Kuchen schmeckt ___ nicht.|mir|mich;ich;mein|Мне не нравится пирог.|I don't like the cake.
T|mir|zeigen + Dat|Zeig ___ bitte den Weg! (ich)|mir||Покажи мне, пожалуйста, дорогу!|Show me the way, please!
P|mir|gehören + Dat|Das Fahrrad gehört ___.|mir|mich;ich;mein|Велосипед мой.|The bike is mine.
E|dir|Wie geht es …?|Wie geht es dich? — Danke, mir geht es gut.|dich|dir|Как у тебя дела? — Спасибо, у меня хорошо.|How are you? — Thanks, I'm fine.
P|mir|tun + Dat|Mein Kopf tut ___ weh.|mir|mich;ich;meiner|У меня болит голова.|My head hurts.
P|dir|danken + Dat|Ich danke ___ für die Hilfe.|dir|dich;du;dein|Благодарю тебя за помощь.|Thank you for your help.
P|dir|gefallen + Dat|Gefällt ___ die Wohnung?|dir|dich;du;dein|Тебе нравится квартира?|Do you like the flat?
T|dir|schreiben + Dat|Ich schreibe ___ eine Nachricht. (du)|dir||Я напишу тебе сообщение.|I'll write you a message.
E|dir|helfen|Ich helfe dich gern.|dich|dir|Я с удовольствием тебе помогу.|I'm happy to help you.
P|dir|gratulieren + Dat|Wir gratulieren ___ zum Geburtstag!|dir|dich;du;dein|Поздравляем тебя с днём рождения!|Happy birthday to you!
T|dir|Wie geht es …?|Wie geht es ___? (du)|dir||Как у тебя дела?|How are you?
P|dir|glauben + Dat|Ich glaube ___ nicht.|dir|dich;du;dein|Я тебе не верю.|I don't believe you.
E|dir|antworten|Ich antworte dich morgen.|dich|dir|Я отвечу тебе завтра.|I'll answer you tomorrow.
P|dir|passen + Dat|Passt ___ der Termin am Montag?|dir|dich;du;dein|Тебе подходит встреча в понедельник?|Does Monday's appointment suit you?
P|ihm|helfen + Dat|Mein Bruder hat Probleme. Ich helfe ___.|ihm|ihn;er;sein|У брата проблемы. Я ему помогаю.|My brother has problems. I'm helping him.
P|ihm|gehören + Dat|Das Auto gehört ___ (Herr Weber).|ihm|ihn;er;ihr|Машина принадлежит ему (господину Веберу).|The car belongs to him (Mr Weber).
T|ihm|schenken + Dat|Was schenkst du ___? (dein Vater)|ihm|deinem Vater|Что ты подаришь ему (папе)?|What are you giving him (your father)?
E|ihm|gratulieren|Tom hat Geburtstag. Ich gratuliere ihn.|ihn|ihm|У Тома день рождения. Я его поздравляю.|It's Tom's birthday. I'm congratulating him.
P|ihm|schmecken + Dat|Das Baby isst nicht. Der Brei schmeckt ___ nicht.|ihm|ihn;es;sein|Малыш не ест. Ему не нравится каша.|The baby isn't eating. It doesn't like the porridge.
T|ihm|antworten + Dat|Hast du ___ schon geantwortet? (er)|ihm||Ты ему уже ответил?|Have you replied to him yet?
P|ihm|Wie geht es …?|Wie geht es ___ (deinem Opa)?|ihm|ihn;er;ihr|Как у него (у дедушки) дела?|How is he (your grandpa)?
E|ihm|danken|Er hat mir geholfen. Ich danke ihn.|ihn|ihm|Он мне помог. Я его благодарю.|He helped me. I'm thanking him.
P|ihm|zeigen + Dat|Der Kunde sucht den Ausgang. Zeig ___ den Weg!|ihm|ihn;er;ihr|Клиент ищет выход. Покажи ему дорогу!|The customer is looking for the exit. Show him the way!
P|ihr|helfen + Dat|Meine Oma ist alt. Ich helfe ___.|ihr|sie;ihm;ihre|Моя бабушка старенькая. Я ей помогаю.|My grandma is old. I help her.
P|ihr|gefallen + Dat|Das Geschenk gefällt ___ (meiner Frau).|ihr|sie;ihm;ihre|Подарок ей (жене) нравится.|She (my wife) likes the present.
T|ihr|schreiben + Dat|Ich schreibe ___ eine E-Mail. (meine Kollegin)|ihr|meiner Kollegin|Я пишу ей письмо (коллеге).|I'm writing her (my colleague) an email.
E|ihr|gratulieren|Anna hat heute Geburtstag. Wir gratulieren sie.|sie|ihr|У Анны сегодня день рождения. Мы её поздравляем.|It's Anna's birthday today. We're congratulating her.
P|ihr|gehören + Dat|Die Tasche gehört ___ (der Lehrerin).|ihr|sie;ihm;ihre|Сумка принадлежит ей (учительнице).|The bag belongs to her (the teacher).
T|ihr|Wie geht es …?|Wie geht es ___? (deine Mutter)|ihr|deiner Mutter|Как у неё (у мамы) дела?|How is she (your mother)?
P|ihr|antworten + Dat|Die Kundin hat gefragt. Hast du ___ geantwortet?|ihr|sie;ihm;ihre|Клиентка спросила. Ты ей ответил?|The customer asked. Did you answer her?
E|ihr|danken|Sie hat mir die Stadt gezeigt. Ich danke sie sehr.|sie|ihr|Она показала мне город. Я ей очень благодарен.|She showed me the town. I'm very grateful to her.
P|uns|helfen + Dat|Kannst du ___ beim Umzug helfen?|uns|wir;unser;unsere|Можешь помочь нам с переездом?|Can you help us with the move?
P|uns|gefallen + Dat|Die Stadt gefällt ___ sehr.|uns|wir;unser;unsere|Город нам очень нравится.|We really like the town.
T|uns|Wie geht es …?|Wie geht es euch? — ___ geht es gut. (wir)|Uns||Как у вас дела? — У нас всё хорошо.|How are you? — We're fine.
E|uns|zeigen|Zeig wir bitte die Fotos!|wir|uns|Покажи нам, пожалуйста, фото!|Show us the photos, please!
P|uns|danken|Liebe Freunde, wir danken ___ für die Einladung.|euch|uns;eure;euer|Дорогие друзья, благодарим вас за приглашение.|Dear friends, we thank you for the invitation.
T|uns|bringen + Dat|Bringt ihr ___ etwas mit? (wir)|uns||Принесёте нам что-нибудь?|Will you bring us something?
P|uns|schmecken + Dat|Schmeckt ___ das Essen, Kinder?|euch|dich;eure;euer|Вам нравится еда, дети?|Do you like the food, children?
E|uns|gehören|Der Garten gehört wir nicht, er ist nur gemietet.|wir|uns|Сад не наш, он арендованный.|The garden doesn't belong to us, it's only rented.
P|Ihnen|helfen + Dat|Kann ich ___ helfen? (Sie)|Ihnen|Sie;Ihr;Ihre|Могу я вам помочь?|Can I help you?
P|Ihnen|Wie geht es …?|Wie geht es ___, Frau Klein?|Ihnen|Sie;Ihr;Ihre|Как у вас дела, госпожа Кляйн?|How are you, Ms Klein?
T|Ihnen|danken + Dat|Ich danke ___ für Ihre Hilfe. (Sie)|Ihnen||Благодарю вас за помощь.|Thank you for your help.
E|Ihnen|wünschen|Ich wünsche Sie ein schönes Wochenende.|Sie|Ihnen|Желаю вам хороших выходных.|Have a nice weekend.
P|Ihnen|gehören + Dat|Die Kinder spielen mit dem Ball. Der Ball gehört ___.|ihnen|sie;ihr;Ihnen|Дети играют мячом. Мяч им принадлежит.|The children are playing with the ball. The ball belongs to them.
T|Ihnen|passen + Dat|Passt ___ der Termin um 10 Uhr? (Sie)|Ihnen||Вам подходит встреча в 10 часов?|Does the appointment at 10 suit you?
P|Ihnen|gefallen + Dat|Meine Eltern waren in Wien. Die Stadt hat ___ gut gefallen.|ihnen|sie;ihr;Ihnen|Мои родители были в Вене. Город им понравился.|My parents were in Vienna. They liked the city.
E|Ihnen|zeigen|Ich zeige Sie gern das Zimmer.|Sie|Ihnen|Я с удовольствием покажу вам комнату.|I'll be happy to show you the room.
O|mir|helfen|Ich brauche Hilfe.|Kannst du mir helfen?||Мне нужна помощь. — Можешь мне помочь?|I need help. — Can you help me?
O|dir|danken|Danke!|Ich danke dir für alles.||Спасибо! — Благодарю тебя за всё.|Thanks! — Thank you for everything.
O|Ihnen|helfen|Im Geschäft|Kann ich Ihnen helfen?||В магазине. — Могу я вам помочь?|In the shop. — Can I help you?
"""
TAB = lambda h: table(h, [["ich", "mich", "<b>mir</b>"], ["du", "dich", "<b>dir</b>"], ["er / es", "ihn / es", "<b>ihm</b>"], ["sie", "sie", "<b>ihr</b>"], ["wir", "uns", "<b>uns</b>"], ["ihr", "euch", "<b>euch</b>"], ["sie / Sie", "sie / Sie", "<b>ihnen / Ihnen</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p>Местоимения в <b>Dativ</b> отвечают на вопрос <b>кому?</b> Их требуют глаголы helfen, danken, gefallen, gehören, schmecken, antworten, gratulieren, glauben, passen, "
                "выражение Wie geht es …? и вторые дополнения при geben, zeigen, schenken (кому?). Akkusativ отвечает на вопрос <b>кого? что?</b></p>" + TAB(["Кто", "кого? (Akk)", "кому? (Dat)"]),
                ["Спроси «кому?» → Dativ: <b>mir, dir, ihm, ihr, uns, euch, ihnen / Ihnen</b>.", "Спроси «кого?» → Akkusativ: mich, dich, ihn, sie …",
                 "Глаголы с Dativ надо запомнить: helfen, danken, gefallen, gehören, schmecken, antworten, gratulieren.", "Буквы как у артиклей: de<b>m</b> → ih<b>m</b>, de<b>r</b> (f) → ih<b>r</b>."],
                [("Kannst du mir helfen?", "Можешь мне помочь?"), ("Das Kleid gefällt mir.", "Платье мне нравится."), ("Ich danke dir.", "Благодарю тебя."), ("Wie geht es Ihnen?", "Как у вас дела?")],
                ["✗ Ich helfe <b>dich</b> → ✓ Ich helfe <b>dir</b>", "✗ Ich gratuliere <b>ihn</b> → ✓ Ich gratuliere <b>ihm</b>", "✗ Wie geht es <b>dich</b>? → ✓ Wie geht es <b>dir</b>?", "✗ Ich wünsche <b>Sie</b> … → ✓ Ich wünsche <b>Ihnen</b> …"])
    if lang == "de":
        return ("<p>Pronomen im <b>Dativ</b> antworten auf <b>wem?</b> Man braucht sie nach helfen, danken, gefallen, gehören, schmecken, antworten, gratulieren, glauben, passen, "
                "bei Wie geht es …? und für die Person bei geben, zeigen, schenken. Der Akkusativ antwortet auf <b>wen? was?</b></p>" + TAB(["Person", "wen? (Akk)", "wem? (Dat)"]),
                ["Frage „wem?“ → Dativ: <b>mir, dir, ihm, ihr, uns, euch, ihnen / Ihnen</b>.", "Frage „wen?“ → Akkusativ: mich, dich, ihn, sie …",
                 "Verben mit Dativ lernen: helfen, danken, gefallen, gehören, schmecken, antworten, gratulieren.", "Die Endungen wie beim Artikel: de<b>m</b> → ih<b>m</b>, de<b>r</b> (f) → ih<b>r</b>."],
                [("Kannst du mir helfen?", ""), ("Das Kleid gefällt mir.", ""), ("Ich danke dir.", ""), ("Wie geht es Ihnen?", "")],
                ["✗ Ich helfe <b>dich</b> → ✓ Ich helfe <b>dir</b>", "✗ Ich gratuliere <b>ihn</b> → ✓ Ich gratuliere <b>ihm</b>", "✗ Wie geht es <b>dich</b>? → ✓ Wie geht es <b>dir</b>?", "✗ Ich wünsche <b>Sie</b> … → ✓ Ich wünsche <b>Ihnen</b> …"])
    return ("<p>Pronouns in the <b>dative</b> answer <b>to whom?</b> They follow helfen, danken, gefallen, gehören, schmecken, antworten, gratulieren, glauben, passen, "
            "the phrase Wie geht es …? and the person with geben, zeigen, schenken. The accusative answers <b>whom? what?</b></p>" + TAB(["Person", "whom? (acc.)", "to whom? (dat.)"]),
            ["Ask \"to whom?\" → dative: <b>mir, dir, ihm, ihr, uns, euch, ihnen / Ihnen</b>.", "Ask \"whom?\" → accusative: mich, dich, ihn, sie …",
             "Learn the dative verbs: helfen, danken, gefallen, gehören, schmecken, antworten, gratulieren.", "Endings like the article: de<b>m</b> → ih<b>m</b>, de<b>r</b> (f) → ih<b>r</b>."],
            [("Kannst du mir helfen?", "Can you help me?"), ("Das Kleid gefällt mir.", "I like the dress."), ("Ich danke dir.", "Thank you."), ("Wie geht es Ihnen?", "How are you?")],
            ["✗ Ich helfe <b>dich</b> → ✓ Ich helfe <b>dir</b>", "✗ Ich gratuliere <b>ihn</b> → ✓ Ich gratuliere <b>ihm</b>", "✗ Wie geht es <b>dich</b>? → ✓ Wie geht es <b>dir</b>?", "✗ Ich wünsche <b>Sie</b> … → ✓ Ich wünsche <b>Ihnen</b> …"])

RULE = rule(ELS, T, "Können Sie mir helfen?", {l: B(l) for l in ("ru", "de", "en")})
