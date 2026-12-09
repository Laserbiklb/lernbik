# A2.12.0 Relativsätze: Dativ und mit Präposition
from _lib import Bank, table, sections

def body(lang):
    tab = table(["", "m", "f", "n", "Pl."], [["Nom", "der", "die", "das", "die"], ["Akk", "den", "die", "das", "die"], ["Dat", "<b>dem</b>", "<b>der</b>", "<b>dem</b>", "<b>denen</b>"]])
    if lang == "ru":
        rule = ("<p>Придаточное «который» стоит после запятой, глагол в нём — <b>в конце</b>. Местоимение (der, die, das …) берёт <b>род и число</b> от слова, о котором речь, "
                "а <b>падеж</b> — от своей роли в придаточном. Если глагол требует Dativ (helfen, danken, gehören, gefallen, schmecken, antworten, gratulieren, zuhören, vertrauen), "
                "местоимение в Dativ: <b>dem</b> (m, n), <b>der</b> (f), <b>denen</b> (мн.).</p>" + tab +
                "<p>Если глагол требует <b>Präposition</b> (wohnen <b>bei</b>, sprechen <b>mit</b>, warten <b>auf</b>), предлог стоит <b>перед</b> местоимением, а падеж — как требует предлог: "
                "mit <b>dem</b>, bei <b>der</b>, für <b>den</b>, auf <b>das</b>.</p>")
        simple = ["Какой род у слова перед запятой? der Nachbar → m, die Frau → f, die Leute → мн.",
                  "Что делает глагол в придаточном? helfen + кому? → Dativ: der Nachbar, <b>dem</b> ich helfe.",
                  "Есть предлог? Ставь его впереди: die Leute, <b>mit denen</b> ich spiele.",
                  "Глагол — в конец: …, dem ich oft <b>helfe</b>."]
        ex = [("Das ist der Nachbar, dem ich oft helfe.", "Это сосед, которому я часто помогаю."),
              ("Die Frau, der das Auto gehört, wohnt hier.", "Женщина, которой принадлежит машина, живёт здесь."),
              ("Die Kinder, denen ich Nachhilfe gebe, sind fleißig.", "Дети, с которыми я занимаюсь, старательные."),
              ("Der Verein, in dem ich bin, ist toll.", "Клуб, в котором я состою, отличный.")]
        mist = ["✗ der Nachbar, <b>den</b> ich helfe → ✓ <b>dem</b> (helfen + Dativ)",
                "✗ die Leute, <b>den</b> ich danke → ✓ <b>denen</b> (Dativ мн. — denen, не den)",
                "✗ der Verein, <b>dem</b> ich bin in → ✓ der Verein, <b>in dem</b> ich bin (предлог впереди)",
                "✗ der Kurs, für <b>dem</b> … → ✓ für <b>den</b> (für + Akkusativ)"]
    elif lang == "de":
        rule = ("<p>Der Relativsatz steht nach einem Komma, das Verb steht <b>am Ende</b>. Das Relativpronomen (der, die, das …) hat <b>Genus und Numerus</b> vom Nomen davor "
                "und den <b>Kasus</b> von seiner Rolle im Relativsatz. Braucht das Verb den Dativ (helfen, danken, gehören, gefallen, schmecken, antworten, gratulieren, zuhören, vertrauen), "
                "steht das Pronomen im Dativ: <b>dem</b> (m, n), <b>der</b> (f), <b>denen</b> (Pl.).</p>" + tab +
                "<p>Braucht das Verb eine <b>Präposition</b> (wohnen <b>bei</b>, sprechen <b>mit</b>, warten <b>auf</b>), steht sie <b>vor</b> dem Pronomen, und der Kasus kommt von der Präposition: "
                "mit <b>dem</b>, bei <b>der</b>, für <b>den</b>, auf <b>das</b>.</p>")
        simple = ["Welches Genus hat das Nomen vor dem Komma? der Nachbar → m, die Frau → f, die Leute → Pl.",
                  "Was braucht das Verb im Relativsatz? helfen + wem? → Dativ: der Nachbar, <b>dem</b> ich helfe.",
                  "Gibt es eine Präposition? Sie kommt nach vorn: die Leute, <b>mit denen</b> ich spiele.",
                  "Das Verb ans Ende: …, dem ich oft <b>helfe</b>."]
        ex = [("Das ist der Nachbar, dem ich oft helfe.", ""), ("Die Frau, der das Auto gehört, wohnt hier.", ""),
              ("Die Kinder, denen ich Nachhilfe gebe, sind fleißig.", ""), ("Der Verein, in dem ich bin, ist toll.", "")]
        mist = ["✗ der Nachbar, <b>den</b> ich helfe → ✓ <b>dem</b> (helfen + Dativ)",
                "✗ die Leute, <b>den</b> ich danke → ✓ <b>denen</b> (Dativ Plural ist denen)",
                "✗ der Verein, <b>dem</b> ich bin in → ✓ der Verein, <b>in dem</b> ich bin (Präposition vorn)",
                "✗ der Kurs, für <b>dem</b> … → ✓ für <b>den</b> (für + Akkusativ)"]
    else:
        rule = ("<p>The relative clause comes after a comma, and its verb goes <b>to the end</b>. The relative pronoun (der, die, das …) takes its <b>gender and number</b> from the noun before it "
                "and its <b>case</b> from its role in the relative clause. If the verb takes the dative (helfen, danken, gehören, gefallen, schmecken, antworten, gratulieren, zuhören, vertrauen), "
                "the pronoun is dative: <b>dem</b> (m, n), <b>der</b> (f), <b>denen</b> (pl.).</p>" + tab +
                "<p>If the verb needs a <b>Präposition</b> (wohnen <b>bei</b>, sprechen <b>mit</b>, warten <b>auf</b>), it goes <b>before</b> the pronoun, and the case comes from the preposition: "
                "mit <b>dem</b>, bei <b>der</b>, für <b>den</b>, auf <b>das</b>.</p>")
        simple = ["What gender is the noun before the comma? der Nachbar → m, die Frau → f, die Leute → pl.",
                  "What does the verb in the clause need? helfen + to whom? → dative: der Nachbar, <b>dem</b> ich helfe.",
                  "Is there a preposition? Put it in front: die Leute, <b>mit denen</b> ich spiele.",
                  "Verb to the end: …, dem ich oft <b>helfe</b>."]
        ex = [("Das ist der Nachbar, dem ich oft helfe.", "That's the neighbour I often help."),
              ("Die Frau, der das Auto gehört, wohnt hier.", "The woman who owns the car lives here."),
              ("Die Kinder, denen ich Nachhilfe gebe, sind fleißig.", "The children I tutor are hard-working."),
              ("Der Verein, in dem ich bin, ist toll.", "The club I'm in is great.")]
        mist = ["✗ der Nachbar, <b>den</b> ich helfe → ✓ <b>dem</b> (helfen + dative)",
                "✗ die Leute, <b>den</b> ich danke → ✓ <b>denen</b> (dative plural is denen)",
                "✗ der Verein, <b>dem</b> ich bin in → ✓ der Verein, <b>in dem</b> ich bin (preposition in front)",
                "✗ der Kurs, für <b>dem</b> … → ✓ für <b>den</b> (für + accusative)"]
    return sections(lang, rule, simple, ex, mist)

ELS = {
    "dem": {"ru": "Слово мужского или среднего рода, глагол с Dativ → <b>dem</b>.", "de": "Maskulines oder neutrales Nomen, Verb mit Dativ → <b>dem</b>.", "en": "Masculine or neuter noun, verb with dative → <b>dem</b>."},
    "der": {"ru": "Слово женского рода, глагол с Dativ → <b>der</b>.", "de": "Feminines Nomen, Verb mit Dativ → <b>der</b>.", "en": "Feminine noun, verb with dative → <b>der</b>."},
    "denen": {"ru": "Множественное число, глагол с Dativ → <b>denen</b>.", "de": "Plural, Verb mit Dativ → <b>denen</b>.", "en": "Plural, verb with dative → <b>denen</b>."},
    "Präposition": {"ru": "Предлог стоит <b>перед</b> местоимением, падеж — как требует предлог.", "de": "Die Präposition steht <b>vor</b> dem Pronomen, der Kasus kommt von der Präposition.", "en": "The preposition goes <b>before</b> the pronoun; the case comes from the preposition."},
}
P = "Präposition"
b = Bank()
# dem
b.pick("dem", "helfen + Dat", "Das ist der Nachbar, ___ ich oft helfe.", "dem", ["den", "der", "denen"], "Это сосед, которому я часто помогаю.", "That's the neighbour I often help.")
b.pick("dem", "gehören + Dat", "Das Kind, ___ der Ball gehört, weint.", "dem", ["das", "den", "der"], "Ребёнок, которому принадлежит мяч, плачет.", "The child whose ball it is is crying.")
b.typ("dem", "zeigen + Dat", "Wie heißt der Mann, ___ du die Wohnung gezeigt hast?", "dem", "Как зовут мужчину, которому ты показал квартиру?", "What's the name of the man you showed the flat to?")
b.order("dem", "vertrauen + Dat", "Der Kollege ist sehr nett. Ich vertraue ihm.", "Das ist der Kollege, dem ich vertraue.", "Коллега очень милый. Я ему доверяю. — Это коллега, которому я доверяю.", "My colleague is very nice. I trust him. — That's the colleague I trust.")
b.err("dem", "gratulieren + Dat", "Der Freund, den ich zum Geburtstag gratuliert habe, ist 30.", "den", "dem", "Другу, которого я поздравил с днём рождения, 30 лет.", "The friend I congratulated on his birthday is 30.")
b.pick("dem", "helfen + Dat", "Das ist das Mädchen, ___ ich bei den Hausaufgaben helfe.", "dem", ["das", "der", "den"], "Это девочка, которой я помогаю с домашкой.", "That's the girl I help with her homework.")
b.pick("dem", "zuhören + Dat", "Der Lehrer, ___ wir zuhören, spricht sehr schnell.", "dem", ["den", "der", "die"], "Учитель, которого мы слушаем, говорит очень быстро.", "The teacher we're listening to speaks very fast.")
b.typ("dem", "gehören + Dat", "Wo ist der Rentner, ___ das Fahrrad gehört?", "dem", "Где пенсионер, которому принадлежит велосипед?", "Where is the pensioner the bike belongs to?")
b.order("dem", "antworten + Dat", "Ich habe dem Bewohner geantwortet.", "Wo wohnt der Bewohner, dem ich geantwortet habe?", "Я ответил жильцу. — Где живёт жилец, которому я ответил?", "I replied to the resident. — Where does the resident I replied to live?")
b.err("dem", "helfen + Dat", "Der Jugendliche, der ich geholfen habe, sagt danke.", "der", "dem", "Подросток, которому я помог, говорит спасибо.", "The young man I helped says thank you.")
b.pick("dem", "gehören + Dat", "Kennst du den Mann, ___ das Auto gehört?", "dem", ["den", "der", "das"], "Ты знаешь мужчину, которому принадлежит машина?", "Do you know the man who owns the car?")
b.typ("dem", "schenken + Dat", "Das Kind, ___ ich das Buch geschenkt habe, freut sich.", "dem", "Ребёнок, которому я подарил книгу, радуется.", "The child I gave the book to is happy.")
b.pick("dem", "Fragen stellen + Dat", "Der Bankberater, ___ ich meine Fragen gestellt habe, war sehr freundlich.", "dem", ["den", "der", "denen"], "Банковский консультант, которому я задал вопросы, был очень дружелюбен.", "The bank adviser I asked my questions was very friendly.")
b.pick("dem", "vorsingen + Dat", "Das Baby, ___ die Mutter ein Lied singt, schläft schon.", "dem", ["das", "den", "der"], "Малыш, которому мама поёт песню, уже спит.", "The baby the mother is singing to is already asleep.")
# der
b.pick("der", "helfen + Dat", "Das ist die Frau, ___ ich helfe.", "der", ["die", "dem", "denen"], "Это женщина, которой я помогаю.", "That's the woman I help.")
b.pick("der", "gratulieren + Dat", "Die Kollegin, ___ ich gratuliert habe, hat heute Geburtstag.", "der", ["die", "dem", "den"], "У коллеги, которую я поздравил, сегодня день рождения.", "The colleague I congratulated has her birthday today.")
b.typ("der", "gehören + Dat", "Wie heißt die Nachbarin, ___ der Hund gehört?", "der", "Как зовут соседку, которой принадлежит собака?", "What's the name of the neighbour who owns the dog?")
b.order("der", "zuhören + Dat", "Die Lehrerin ist toll. Wir hören ihr gern zu.", "Das ist die Lehrerin, der wir gern zuhören.", "Учительница классная. Мы любим её слушать. — Это учительница, которую мы любим слушать.", "The teacher is great. We like listening to her. — That's the teacher we like listening to.")
b.err("der", "antworten + Dat", "Die Frau, die ich geantwortet habe, war sehr freundlich.", "die", "der", "Женщина, которой я ответил, была очень дружелюбной.", "The woman I replied to was very friendly.")
b.pick("der", "gehören + Dat", "Die Chefin, ___ das Büro gehört, ist im Urlaub.", "der", ["die", "dem", "denen"], "Начальница, которой принадлежит офис, в отпуске.", "The boss who owns the office is on holiday.")
b.typ("der", "vertrauen + Dat", "Die Ärztin, ___ ich vertraue, hat ihre Praxis im Stadtteil.", "der", "Врач, которой я доверяю, принимает в нашем районе.", "The doctor I trust has her practice in our district.")
b.pick("der", "geben + Dat", "Das ist die Mitarbeiterin, ___ ich die Unterlagen gegeben habe.", "der", ["die", "dem", "den"], "Это сотрудница, которой я отдал документы.", "That's the employee I gave the documents to.")
b.err("der", "gehören + Dat", "Kennst du die Frau, dem die Katze gehört?", "dem", "der", "Ты знаешь женщину, которой принадлежит кошка?", "Do you know the woman who owns the cat?")
b.pick("der", "helfen + Dat", "Die Rentnerin, ___ wir beim Einkaufen helfen, wohnt allein.", "der", ["die", "dem", "denen"], "Пенсионерка, которой мы помогаем с покупками, живёт одна.", "The pensioner we help with the shopping lives alone.")
b.order("der", "gratulieren + Dat", "Ich habe meiner Freundin gratuliert.", "Die Freundin, der ich gratuliert habe, ist 40.", "Я поздравил подругу. — Подруге, которую я поздравил, 40.", "I congratulated my friend. — The friend I congratulated is 40.")
b.typ("der", "geben + Dat", "Wo ist die Verkäuferin, ___ ich das Geld gegeben habe?", "der", "Где продавщица, которой я дал деньги?", "Where is the shop assistant I gave the money to?")
b.pick("der", "danken + Dat", "Die Krankenschwester, ___ ich danke, heißt Anna.", "der", ["die", "dem", "denen"], "Медсестру, которую я благодарю, зовут Анна.", "The nurse I'm thanking is called Anna.")
b.pick("der", "gefallen + Dat", "Meine Tochter, ___ das Geschenk sehr gefallen hat, hat sofort angerufen.", "der", ["die", "dem", "den"], "Дочь, которой очень понравился подарок, сразу позвонила.", "My daughter, who really liked the present, called right away.")
# denen
b.pick("denen", "helfen + Dat", "Das sind die Leute, ___ ich oft helfe.", "denen", ["den", "dem", "die"], "Это люди, которым я часто помогаю.", "Those are the people I often help.")
b.pick("denen", "gehören + Dat", "Die Kinder, ___ die Spielsachen gehören, sind draußen.", "denen", ["die", "den", "der"], "Дети, которым принадлежат игрушки, на улице.", "The children the toys belong to are outside.")
b.typ("denen", "helfen + Dat", "Die Nachbarn, ___ wir geholfen haben, haben uns zum Essen eingeladen.", "denen", "Соседи, которым мы помогли, пригласили нас на ужин.", "The neighbours we helped invited us to dinner.")
b.order("denen", "vertrauen + Dat", "Ich vertraue meinen Kollegen.", "Das sind die Kollegen, denen ich vertraue.", "Я доверяю своим коллегам. — Это коллеги, которым я доверяю.", "I trust my colleagues. — These are the colleagues I trust.")
b.err("denen", "zeigen + Dat", "Die Bewohner, den wir das Haus gezeigt haben, waren zufrieden.", "den", "denen", "Жильцы, которым мы показали дом, остались довольны.", "The residents we showed the house to were happy.")
b.pick("denen", "schicken + Dat", "Die Freunde, ___ ich die Fotos geschickt habe, haben sofort geantwortet.", "denen", ["die", "den", "dem"], "Друзья, которым я отправил фото, сразу ответили.", "The friends I sent the photos to replied straight away.")
b.typ("denen", "schmecken + Dat", "Das sind die Gäste, ___ das Essen nicht geschmeckt hat.", "denen", "Это гости, которым не понравилась еда.", "Those are the guests who didn't like the food.")
b.pick("denen", "gratulieren + Dat", "Die Mitglieder, ___ wir zum Geburtstag gratulieren, bekommen eine Karte.", "denen", ["die", "den", "dem"], "Члены клуба, которых мы поздравляем с днём рождения, получают открытку.", "The members we congratulate on their birthday get a card.")
b.err("denen", "Nachhilfe geben + Dat", "Das sind die Schüler, dem ich Nachhilfe gebe.", "dem", "denen", "Это ученики, с которыми я занимаюсь.", "These are the pupils I tutor.")
b.order("denen", "danken + Dat", "Ich danke den Helfern.", "Die Helfer, denen ich danke, sind sehr nett.", "Я благодарю помощников. — Помощники, которых я благодарю, очень милые.", "I thank the helpers. — The helpers I'm thanking are very nice.")
b.typ("denen", "gehören + Dat", "Die Leute, ___ der Garten gehört, sind im Urlaub.", "denen", "Люди, которым принадлежит сад, в отпуске.", "The people who own the garden are on holiday.")
b.pick("denen", "zeigen + Dat", "Wie heißen die Studenten, ___ du die Stadt gezeigt hast?", "denen", ["die", "den", "dem"], "Как зовут студентов, которым ты показал город?", "What are the names of the students you showed the town to?")
b.pick("denen", "schreiben + Dat", "Meine Eltern, ___ ich jede Woche schreibe, wohnen in Polen.", "denen", ["die", "den", "dem"], "Мои родители, которым я пишу каждую неделю, живут в Польше.", "My parents, who I write to every week, live in Poland.")
# Präposition
b.pick(P, "sein in + Dat", "Der Verein, in ___ ich bin, ist toll.", "dem", ["den", "der", "das"], "Клуб, в котором я состою, отличный.", "The club I'm in is great.")
b.pick(P, "spielen mit + Dat", "Die Leute, mit ___ ich Fußball spiele, sind nett.", "denen", ["den", "die", "dem"], "Люди, с которыми я играю в футбол, милые.", "The people I play football with are nice.")
b.pick(P, "sein mit + Dat", "Das ist die Freundin, mit ___ ich im Urlaub war.", "der", ["die", "dem", "denen"], "Это подруга, с которой я был в отпуске.", "That's the friend I went on holiday with.")
b.typ(P, "wohnen in + Dat", "Das ist das Haus, in ___ ich wohne.", "dem", "Это дом, в котором я живу.", "That's the house I live in.")
b.order(P, "wohnen bei + Dat", "Ich wohne bei einer Familie.", "Die Familie, bei der ich wohne, ist nett.", "Я живу у семьи. — Семья, у которой я живу, милая.", "I live with a family. — The family I live with is nice.")
b.err(P, "sich interessieren für + Akk", "Der Kurs, für dem ich mich interessiere, beginnt im Mai.", "dem", "den", "Курс, которым я интересуюсь, начинается в мае.", "The course I'm interested in starts in May.")
b.pick(P, "sprechen über + Akk", "Das Thema, über ___ wir sprechen, ist wichtig.", "das", ["dem", "den", "der"], "Тема, о которой мы говорим, важная.", "The topic we're talking about is important.")
b.pick(P, "warten auf + Akk", "Der Kollege, auf ___ ich warte, kommt immer zu spät.", "den", ["dem", "der", "denen"], "Коллега, которого я жду, всегда опаздывает.", "The colleague I'm waiting for is always late.")
b.typ(P, "kommen aus + Dat", "Die Stadt, aus ___ ich komme, liegt am Meer.", "der", "Город, из которого я родом, у моря.", "The town I come from is by the sea.")
b.err(P, "arbeiten bei + Dat", "Meine Firma, bei die ich arbeite, ist sehr groß.", "die", "der", "Фирма, в которой я работаю, очень большая.", "The company I work for is very big.")
b.pick(P, "schlafen in + Dat", "Ich suche ein Hotel, ___ man ruhig schlafen kann.", "in dem", ["in das", "in den", "dem"], "Я ищу отель, в котором можно спокойно спать.", "I'm looking for a hotel where you can sleep peacefully.")
b.order(P, "sprechen mit + Dat", "Ich spreche mit dem Bankberater.", "Das ist der Bankberater, mit dem ich spreche.", "Я говорю с банковским консультантом. — Это консультант, с которым я говорю.", "I'm talking to the bank adviser. — That's the adviser I'm talking to.")
b.typ(P, "bekommen von + Dat", "Die Nachbarin, von ___ ich die Blumen bekommen habe, wohnt im dritten Stock.", "der", "Соседка, от которой я получил цветы, живёт на четвёртом этаже.", "The neighbour I got the flowers from lives on the third floor.")
b.pick(P, "organisieren für + Akk", "Die Kinder, für ___ wir das Fest organisieren, freuen sich sehr.", "die", ["denen", "den", "der"], "Дети, для которых мы устраиваем праздник, очень рады.", "The children we're organising the party for are very excited.")
b.err(P, "öffnen mit + Dat", "Wo ist der Schlüssel, mit den ich die Tür öffne?", "den", "dem", "Где ключ, которым я открываю дверь?", "Where is the key I open the door with?")
b.pick(P, "arbeiten für + Akk", "Die Firma, für ___ ich arbeite, ist sehr groß.", "die", ["der", "denen", "dem"], "Фирма, на которую я работаю, очень большая.", "The company I work for is very big.")
b.pick(P, "sich freuen auf + Akk", "Das Fest, auf ___ ich mich freue, ist am Samstag.", "das", ["dem", "den", "der"], "Праздник, которого я жду, в субботу.", "The party I'm looking forward to is on Saturday.")

RULE = {"b": {l: body(l) for l in ("ru", "de", "en")}, "ex": "der Nachbar, dem ich helfe · die Leute, mit denen ich spiele", "els": ELS, "tasks": b.tasks}
