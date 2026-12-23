# A2.11.0 Relativsätze: Nominativ und Akkusativ
from _lib import Bank, table, sections

def body(lang):
    tab = table(["", "m", "f", "n", "Pl."], [["Nom", "<b>der</b>", "<b>die</b>", "<b>das</b>", "<b>die</b>"], ["Akk", "<b>den</b>", "<b>die</b>", "<b>das</b>", "<b>die</b>"]])
    if lang == "ru":
        rule = ("<p>Придаточное «который» объясняет слово перед ним. Оно отделяется запятой, глагол в нём — <b>в конце</b>. "
                "Местоимение похоже на артикль: <b>род и число</b> — от слова перед запятой, <b>падеж</b> — от роли в придаточном. "
                "Если местоимение — <b>подлежащее</b> (кто? что? делает) — Nominativ. Если это <b>дополнение</b> (кого? что?) — Akkusativ. "
                "Отличается только мужской род: <b>der</b> → <b>den</b>.</p>" + tab)
        simple = ["Род слова перед запятой: der Zug → m, die Wohnung → f, das Hotel → n, die Leute → мн.",
                  "В придаточном местоимение само что-то делает? → der / die / das: der Zug, <b>der</b> nach Hamburg fährt.",
                  "В придаточном есть другое подлежащее (ich, du, wir …)? → кого? что? → Akkusativ: der Zug, <b>den</b> <b>ich</b> nehme.",
                  "Меняется только m: der → den. Остальные одинаковые.",
                  "Глагол — в самый конец: …, den ich jeden Tag <b>nehme</b>."]
        ex = [("Das ist der Zug, der nach Hamburg fährt.", "Это поезд, который едет в Гамбург."),
              ("Das ist der Zug, den ich jeden Tag nehme.", "Это поезд, на котором я езжу каждый день."),
              ("Die Wohnung, die wir gemietet haben, ist hell.", "Квартира, которую мы сняли, светлая."),
              ("Die Leute, die neben uns wohnen, sind nett.", "Люди, которые живут рядом с нами, милые.")]
        mist = ["✗ der Mann, <b>der</b> ich kenne → ✓ <b>den</b> ich kenne (подлежащее — ich, значит «кого?» → Akk)",
                "✗ der Mann, <b>den</b> hier wohnt → ✓ <b>der</b> hier wohnt (он сам живёт → Nom)",
                "✗ das Hotel, das ist am Meer → ✓ das Hotel, das am Meer <b>ist</b> (глагол в конец)",
                "✗ die Kinder, <b>den</b> … → ✓ <b>die</b> (во мн. числе den не бывает)"]
    elif lang == "de":
        rule = ("<p>Ein Relativsatz erklärt das Nomen davor. Er steht nach einem Komma, das Verb steht <b>am Ende</b>. "
                "Das Relativpronomen sieht aus wie der Artikel: <b>Genus und Numerus</b> vom Nomen davor, <b>Kasus</b> von der Rolle im Relativsatz. "
                "Ist das Pronomen das <b>Subjekt</b> (wer? was? tut etwas) — Nominativ. Ist es das <b>Objekt</b> (wen? was?) — Akkusativ. "
                "Nur das Maskulinum ändert sich: <b>der</b> → <b>den</b>.</p>" + tab)
        simple = ["Genus des Nomens vor dem Komma: der Zug → m, die Wohnung → f, das Hotel → n, die Leute → Pl.",
                  "Tut das Pronomen selbst etwas? → der / die / das: der Zug, <b>der</b> nach Hamburg fährt.",
                  "Gibt es im Relativsatz ein anderes Subjekt (ich, du, wir …)? → wen? was? → Akkusativ: der Zug, <b>den</b> <b>ich</b> nehme.",
                  "Nur m ändert sich: der → den. Die anderen bleiben gleich.",
                  "Das Verb ganz ans Ende: …, den ich jeden Tag <b>nehme</b>."]
        ex = [("Das ist der Zug, der nach Hamburg fährt.", ""), ("Das ist der Zug, den ich jeden Tag nehme.", ""),
              ("Die Wohnung, die wir gemietet haben, ist hell.", ""), ("Die Leute, die neben uns wohnen, sind nett.", "")]
        mist = ["✗ der Mann, <b>der</b> ich kenne → ✓ <b>den</b> ich kenne (Subjekt ist ich, also wen? → Akk)",
                "✗ der Mann, <b>den</b> hier wohnt → ✓ <b>der</b> hier wohnt (er wohnt selbst → Nom)",
                "✗ das Hotel, das ist am Meer → ✓ das Hotel, das am Meer <b>ist</b> (Verb ans Ende)",
                "✗ die Kinder, <b>den</b> … → ✓ <b>die</b> (im Plural gibt es kein den)"]
    else:
        rule = ("<p>A relative clause explains the noun before it. It comes after a comma, and its verb goes <b>to the end</b>. "
                "The relative pronoun looks like the article: <b>gender and number</b> from the noun before, <b>case</b> from its role in the clause. "
                "If the pronoun is the <b>subject</b> (who? what? does something) — nominative. If it is the <b>object</b> (whom? what?) — accusative. "
                "Only the masculine changes: <b>der</b> → <b>den</b>.</p>" + tab)
        simple = ["Gender of the noun before the comma: der Zug → m, die Wohnung → f, das Hotel → n, die Leute → pl.",
                  "Does the pronoun itself do something? → der / die / das: der Zug, <b>der</b> nach Hamburg fährt.",
                  "Is there another subject in the clause (ich, du, wir …)? → whom? what? → accusative: der Zug, <b>den</b> <b>ich</b> nehme.",
                  "Only m changes: der → den. The others stay the same.",
                  "Verb right to the end: …, den ich jeden Tag <b>nehme</b>."]
        ex = [("Das ist der Zug, der nach Hamburg fährt.", "That's the train that goes to Hamburg."),
              ("Das ist der Zug, den ich jeden Tag nehme.", "That's the train I take every day."),
              ("Die Wohnung, die wir gemietet haben, ist hell.", "The flat we rented is bright."),
              ("Die Leute, die neben uns wohnen, sind nett.", "The people who live next to us are nice.")]
        mist = ["✗ der Mann, <b>der</b> ich kenne → ✓ <b>den</b> ich kenne (the subject is ich, so whom? → acc.)",
                "✗ der Mann, <b>den</b> hier wohnt → ✓ <b>der</b> hier wohnt (he lives here himself → nom.)",
                "✗ das Hotel, das ist am Meer → ✓ das Hotel, das am Meer <b>ist</b> (verb to the end)",
                "✗ die Kinder, <b>den</b> … → ✓ <b>die</b> (there is no den in the plural)"]
    return sections(lang, rule, simple, ex, mist)

ELS = {
    "der": {"ru": "Мужской род, местоимение — подлежащее (само делает) → <b>der</b>.", "de": "Maskulinum, das Pronomen ist Subjekt (tut selbst etwas) → <b>der</b>.", "en": "Masculine, the pronoun is the subject (does it itself) → <b>der</b>."},
    "den": {"ru": "Мужской род, кого? что? (подлежащее другое) → <b>den</b>.", "de": "Maskulinum, wen? was? (ein anderes Subjekt) → <b>den</b>.", "en": "Masculine, whom? what? (another subject) → <b>den</b>."},
    "die": {"ru": "Женский род или множественное число → <b>die</b> (в Nom и Akk одинаково).", "de": "Femininum oder Plural → <b>die</b> (Nom und Akk gleich).", "en": "Feminine or plural → <b>die</b> (same in nom. and acc.)."},
    "das": {"ru": "Средний род → <b>das</b> (в Nom и Akk одинаково).", "de": "Neutrum → <b>das</b> (Nom und Akk gleich).", "en": "Neuter → <b>das</b> (same in nom. and acc.)."},
    "am Ende": {"ru": "В придаточном изменяемый глагол — <b>в самом конце</b>.", "de": "Im Relativsatz steht das konjugierte Verb <b>am Ende</b>.", "en": "In the relative clause the conjugated verb goes <b>at the end</b>."},
}
V = "am Ende"
b = Bank()
# der (Nom m)
b.pick("der", "Nom m", "Das ist der Zug, ___ nach Hamburg fährt.", "der", ["den", "die", "das"], "Это поезд, который едет в Гамбург.", "That's the train that goes to Hamburg.")
b.pick("der", "Nom m", "Ich suche einen Rucksack, ___ nicht so schwer ist.", "der", ["den", "die", "das"], "Я ищу рюкзак, который не такой тяжёлый.", "I'm looking for a rucksack that isn't so heavy.")
b.typ("der", "Nom m", "Der Flug, ___ um 8 Uhr startet, ist schon voll.", "der", "Рейс, который вылетает в 8 часов, уже заполнен.", "The flight that leaves at 8 is already full.")
b.err("der", "Nom m", "Der Mann, den neben mir wohnt, ist Arzt.", "den", "der", "Мужчина, который живёт рядом со мной, врач.", "The man who lives next to me is a doctor.")
b.pick("der", "Nom m", "Kennst du einen Kiosk, ___ sonntags geöffnet hat?", "der", ["den", "das", "die"], "Ты знаешь киоск, который работает по воскресеньям?", "Do you know a kiosk that's open on Sundays?")
b.typ("der", "Nom m", "Das ist der Reiseführer, ___ alle Burgen in der Region kennt.", "der", "Это гид, который знает все замки в регионе.", "That's the tour guide who knows all the castles in the region.")
b.pick("der", "Nom m", "Wo ist der Bus, ___ zum Flughafen fährt?", "der", ["den", "die", "dem"], "Где автобус, который едет в аэропорт?", "Where is the bus that goes to the airport?")
b.err("der", "Nom m", "Ein Urlaub, den nicht viel kostet, ist ideal für uns.", "den", "der", "Отпуск, который стоит недорого, — идеальный для нас.", "A holiday that doesn't cost much is ideal for us.")
b.pick("der", "Nom m", "Der Stau, ___ heute Morgen auf der Autobahn war, war sehr lang.", "der", ["den", "die", "das"], "Пробка, которая была утром на автобане, была очень длинной.", "The traffic jam on the motorway this morning was very long.")
b.typ("der", "Nom m", "Ich habe einen Kollegen, ___ jeden Tag mit dem Fahrrad kommt.", "der", "У меня есть коллега, который каждый день приезжает на велосипеде.", "I have a colleague who comes by bike every day.")
b.pick("der", "Nom m", "Wie heißt der Strand, ___ so feinen Sand hat?", "der", ["den", "die", "das"], "Как называется пляж с таким мелким песком?", "What's the name of the beach with such fine sand?")
# den (Akk m)
b.pick("den", "Akk m", "Das ist der Zug, ___ ich jeden Tag nehme.", "den", ["der", "dem", "die"], "Это поезд, на котором я езжу каждый день.", "That's the train I take every day.")
b.pick("den", "Akk m", "Der Rucksack, ___ ich gekauft habe, ist sehr praktisch.", "den", ["der", "das", "die"], "Рюкзак, который я купил, очень удобный.", "The rucksack I bought is very practical.")
b.typ("den", "Akk m", "Wie heißt der Film, ___ wir gestern gesehen haben?", "den", "Как называется фильм, который мы вчера смотрели?", "What's the name of the film we saw yesterday?")
b.err("den", "Akk m", "Der Mann, der ich im Hotel getroffen habe, kommt aus Wien.", "der", "den", "Мужчина, которого я встретил в отеле, из Вены.", "The man I met at the hotel is from Vienna.")
b.pick("den", "Akk m", "Ich suche den Ausweis, ___ ich gestern noch hatte.", "den", ["der", "dem", "das"], "Я ищу удостоверение, которое у меня ещё вчера было.", "I'm looking for the ID card I still had yesterday.")
b.typ("den", "Akk m", "Der Katalog, ___ du mir gegeben hast, ist sehr interessant.", "den", "Каталог, который ты мне дал, очень интересный.", "The catalogue you gave me is very interesting.")
b.pick("den", "Akk m", "Das ist der Kollege, ___ ich sehr mag.", "den", ["der", "dem", "die"], "Это коллега, которого я очень люблю.", "That's the colleague I really like.")
b.err("den", "Akk m", "Danke für den Schlafsack, der du mir geliehen hast.", "der", "den", "Спасибо за спальник, который ты мне одолжил.", "Thanks for the sleeping bag that you lent me.")
b.pick("den", "Akk m", "Der Ausflug, ___ wir gemacht haben, war super.", "den", ["der", "das", "die"], "Экскурсия, которую мы совершили, была супер.", "The trip we went on was great.")
b.typ("den", "Akk m", "Ist das der Flug, ___ du online gebucht hast?", "den", "Это тот рейс, который ты забронировал онлайн?", "Is that the flight you booked online?")
b.pick("den", "Akk m", "Der Wagen, ___ wir gemietet haben, ist kaputt.", "den", ["der", "dem", "das"], "Машина, которую мы взяли напрокат, сломалась.", "The car we rented has broken down.")
# die (f / Pl)
b.pick("die", "f / Pl", "Die Wohnung, ___ wir gemietet haben, ist hell.", "die", ["der", "den", "das"], "Квартира, которую мы сняли, светлая.", "The flat we rented is bright.")
b.pick("die", "f / Pl", "Die Leute, ___ neben uns wohnen, sind nett.", "die", ["den", "der", "denen"], "Люди, которые живут рядом с нами, милые.", "The people who live next to us are nice.")
b.typ("die", "f / Pl", "Die Insel, ___ wir besucht haben, ist autofrei.", "die", "Остров, который мы посетили, без машин.", "The island we visited is car-free.")
b.err("die", "f / Pl", "Die Kinder, den im Garten spielen, sind laut.", "den", "die", "Дети, которые играют в саду, шумные.", "The children playing in the garden are noisy.")
b.pick("die", "f / Pl", "Ich habe eine Kamera, ___ sehr gute Fotos macht.", "die", ["der", "den", "das"], "У меня есть камера, которая делает очень хорошие фото.", "I have a camera that takes very good photos.")
b.typ("die", "f / Pl", "Die Sonnencreme, ___ du gekauft hast, ist für Kinder geeignet.", "die", "Солнцезащитный крем, который ты купил, подходит для детей.", "The sun cream you bought is suitable for children.")
b.pick("die", "f / Pl", "Die Touristen, ___ wir am Strand getroffen haben, kommen aus Spanien.", "die", ["den", "denen", "der"], "Туристы, которых мы встретили на пляже, из Испании.", "The tourists we met on the beach are from Spain.")
b.err("die", "f / Pl", "Die Burg, der wir besichtigt haben, ist 800 Jahre alt.", "der", "die", "Замку, который мы осмотрели, 800 лет.", "The castle we visited is 800 years old.")
b.pick("die", "f / Pl", "Kennst du eine Unterkunft, ___ nicht so teuer ist?", "die", ["der", "den", "das"], "Ты знаешь жильё, которое не такое дорогое?", "Do you know some accommodation that isn't so expensive?")
b.typ("die", "f / Pl", "Wo sind die Badesachen, ___ ich eingepackt habe?", "die", "Где пляжные вещи, которые я упаковал?", "Where are the swimming things I packed?")
b.pick("die", "f / Pl", "Die Wanderung, ___ fünf Stunden gedauert hat, war anstrengend.", "die", ["der", "den", "das"], "Поход, который длился пять часов, был тяжёлым.", "The hike, which took five hours, was exhausting.")
# das (n)
b.pick("das", "n", "Das Hotel, ___ direkt am Meer liegt, ist sehr teuer.", "das", ["der", "den", "die"], "Отель, который стоит прямо у моря, очень дорогой.", "The hotel right by the sea is very expensive.")
b.pick("das", "n", "Das Flugticket, ___ ich gebucht habe, war billig.", "das", ["den", "der", "die"], "Билет на самолёт, который я забронировал, был дешёвым.", "The plane ticket I booked was cheap.")
b.typ("das", "n", "Das Museum, ___ wir besucht haben, war interessant.", "das", "Музей, который мы посетили, был интересным.", "The museum we visited was interesting.")
b.err("das", "n", "Das Zelt, den wir mitgenommen haben, ist zu klein.", "den", "das", "Палатка, которую мы взяли, слишком маленькая.", "The tent we took is too small.")
b.pick("das", "n", "Ich kenne ein Lokal, ___ sehr gutes Essen hat.", "das", ["der", "den", "die"], "Я знаю ресторанчик, где очень хорошая еда.", "I know a restaurant that has very good food.")
b.typ("das", "n", "Wo ist das Reisedokument, ___ ich dir gegeben habe?", "das", "Где документ для поездки, который я тебе дал?", "Where is the travel document I gave you?")
b.pick("das", "n", "Das Kind, ___ dort weint, hat seine Eltern verloren.", "das", ["der", "den", "die"], "Ребёнок, который там плачет, потерял родителей.", "The child crying over there has lost its parents.")
b.err("das", "n", "Das Foto, der ich gemacht habe, ist sehr schön.", "der", "das", "Фото, которое я сделал, очень красивое.", "The photo I took is very nice.")
b.pick("das", "n", "Wir suchen ein Ausflugsziel, ___ für Kinder geeignet ist.", "das", ["der", "den", "die"], "Мы ищем место для поездки, которое подходит детям.", "We're looking for a place to visit that's suitable for children.")
b.typ("das", "n", "Das Auto, ___ vor dem Haus steht, gehört meinem Bruder.", "das", "Машина, которая стоит перед домом, принадлежит моему брату.", "The car in front of the house belongs to my brother.")
# Verb am Ende
b.order(V, "Verb am Ende", "Der Zug fährt nach Hamburg.", "Das ist der Zug, der nach Hamburg fährt.", "Поезд едет в Гамбург. — Это поезд, который едет в Гамбург.", "The train goes to Hamburg. — That's the train that goes to Hamburg.")
b.order(V, "Verb am Ende", "Ich habe den Rucksack gekauft.", "Hier ist der Rucksack, den ich gekauft habe.", "Я купил рюкзак. — Вот рюкзак, который я купил.", "I bought the rucksack. — Here is the rucksack I bought.")
b.order(V, "Verb am Ende", "Die Leute wohnen neben uns.", "Die Leute, die neben uns wohnen, sind nett.", "Люди живут рядом с нами. — Люди, которые живут рядом, милые.", "The people live next to us. — The people who live next to us are nice.")
b.order(V, "Verb am Ende", "Wir haben das Hotel gebucht.", "Das ist das Hotel, das wir gebucht haben.", "Мы забронировали отель. — Это отель, который мы забронировали.", "We booked the hotel. — That's the hotel we booked.")
b.order(V, "Verb am Ende", "Ich liebe diese Stadt sehr.", "Das ist die Stadt, die ich sehr liebe.", "Я очень люблю этот город. — Это город, который я очень люблю.", "I love this town very much. — That's the town I love very much.")
b.order(V, "Verb am Ende", "Die Wanderung war lang.", "Ich mag Wanderungen, die nicht so lang sind.", "Поход был длинным. — Я люблю походы, которые не такие длинные.", "The hike was long. — I like hikes that aren't so long.")
b.order(V, "Verb am Ende", "Meine Freundin hat mir den Reiseführer geschenkt.", "Das ist der Reiseführer, den sie mir geschenkt hat.", "Подруга подарила мне путеводитель. — Это путеводитель, который она мне подарила.", "My friend gave me the guidebook. — That's the guidebook she gave me.")
b.order(V, "Verb am Ende", "Die Kamera macht gute Fotos.", "Ich suche eine Kamera, die gute Fotos macht.", "Камера делает хорошие фото. — Я ищу камеру, которая делает хорошие фото.", "The camera takes good photos. — I'm looking for a camera that takes good photos.")

RULE = {"b": {l: body(l) for l in ("ru", "de", "en")}, "ex": "der Zug, der nach Hamburg fährt · der Zug, den ich nehme", "els": ELS, "tasks": b.tasks}
