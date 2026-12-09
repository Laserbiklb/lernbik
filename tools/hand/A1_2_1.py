# A1.2.1 Artikel: der, die, das / ein, eine
from _lib import rule, note, table

ELS = {
 "der → ein": note("Мужской род: <b>der</b> Stift → <b>ein</b> Stift.", "Maskulin: <b>der → ein</b>: der Stift → ein Stift.", "Masculine: <b>der</b> Stift → <b>ein</b> Stift."),
 "die → eine": note("Женский род: <b>die</b> Tasche → <b>eine</b> Tasche.", "Feminin: <b>die → eine</b>: die Tasche → eine Tasche.", "Feminine: <b>die</b> Tasche → <b>eine</b> Tasche."),
 "das → ein": note("Средний род: <b>das</b> Buch → <b>ein</b> Buch.", "Neutrum: <b>das → ein</b>: das Buch → ein Buch.", "Neuter: <b>das</b> Buch → <b>ein</b> Buch."),
 "neu → bekannt": note("Новое, впервые → <b>ein/eine</b>. Уже знакомое, конкретное → <b>der/die/das</b>: Das ist ein Stift. Der Stift ist rot. (neu → bekannt)", "Neu → ein/eine. Bekannt → der/die/das (neu → bekannt).", "New, first mention → <b>ein/eine</b>. Already known, specific → <b>der/die/das</b>: Das ist ein Stift. Der Stift ist rot."),
}
T = """
P|der → ein|der|___ Tisch ist groß.|Der|Die;Das;Eine|Стол большой.|The table is big.
P|der → ein|ein|Das ist ___ Stift.|ein|eine;einen;der eine|Это ручка.|This is a pen.
T|der → ein|der|___ Kuli ist blau. (der/die/das?)|Der||Ручка синяя.|The biro is blue.
E|der → ein|der|Die Computer ist neu.|Die|Der|Компьютер новый.|The computer is new.
P|der → ein|ein|Das ist ___ Radiergummi.|ein|eine;einer;einen|Это ластик.|This is a rubber.
O|der → ein|ein|das — ein Kuli — sein|Das ist ein Kuli.||Это — ручка — быть. — Это ручка.|That — a biro — be. — That's a biro.
P|der → ein|der|___ Kaffee ist heiß.|Der|Die;Das;Den|Кофе горячий.|The coffee is hot.
T|der → ein|ein|Das ist ___ Stuhl. (ein/eine?)|ein||Это стул.|This is a chair.
E|der → ein|ein|Das ist eine Schlüssel.|eine|ein|Это ключ.|This is a key.
P|der → ein|der|Wo ist ___ Bahnhof?|der|die;das;den|Где вокзал?|Where's the station?
O|der → ein|der|der Laptop — teuer — sein|Der Laptop ist teuer.||Ноутбук — дорогой — быть. — Ноутбук дорогой.|The laptop — expensive — be. — The laptop is expensive.
T|der → ein|der|___ Apfel ist rot. (der/die/das?)|Der||Яблоко красное.|The apple is red.
P|der → ein|ein|Ist das ___ Hund?|ein|eine;einer;einem|Это собака?|Is that a dog?
P|die → eine|die|___ Tasche ist schwarz.|Die|Der;Das;Ein|Сумка чёрная.|The bag is black.
P|die → eine|eine|Das ist ___ Lampe.|eine|ein;einen;einer|Это лампа.|This is a lamp.
T|die → eine|die|___ Brille ist neu. (der/die/das?)|Die||Очки новые.|The glasses are new.
E|die → eine|eine|Das ist ein Uhr.|ein|eine|Это часы.|This is a clock.
P|die → eine|die|Wie teuer ist ___ Jacke?|die|der;das;den|Сколько стоит куртка?|How much is the jacket?
O|die → eine|eine|das — eine Tasse — sein|Das ist eine Tasse.||Это — чашка — быть. — Это чашка.|That — a cup — be. — That's a cup.
T|die → eine|eine|Das ist ___ Flasche. (ein/eine?)|eine||Это бутылка.|This is a bottle.
E|die → eine|die|Der Zeitung ist von heute.|Der|Die|Газета сегодняшняя.|The newspaper is today's.
P|die → eine|die|___ Schule ist neben dem Park.|Die|Der;Das;Ein|Школа рядом с парком.|The school is next to the park.
O|die → eine|die|die Wohnung — klein — sein|Die Wohnung ist klein.||Квартира — маленькая — быть. — Квартира маленькая.|The flat — small — be. — The flat is small.
P|die → eine|eine|Ich habe ___ Frage.|eine|ein;einen;einer|У меня есть вопрос.|I have a question.
T|die → eine|die|___ Banane ist gelb. (der/die/das?)|Die||Банан жёлтый.|The banana is yellow.
P|die → eine|eine|Ist das ___ Kirche?|eine|ein;einen;einer|Это церковь?|Is that a church?
P|das → ein|das|___ Buch ist interessant.|Das|Der;Die;Eine|Книга интересная.|The book is interesting.
P|das → ein|ein|Das ist ___ Heft.|ein|eine;einen;einer|Это тетрадь.|This is an exercise book.
T|das → ein|das|___ Handy ist kaputt. (der/die/das?)|Das||Телефон сломан.|The phone is broken.
E|das → ein|das|Die Auto ist rot.|Die|Das|Машина красная.|The car is red.
P|das → ein|ein|Das ist ___ Foto von meiner Familie.|ein|eine;einen;einer|Это фото моей семьи.|This is a photo of my family.
O|das → ein|ein|das — ein Wörterbuch — sein|Das ist ein Wörterbuch.||Это — словарь — быть. — Это словарь.|That — a dictionary — be. — That's a dictionary.
T|das → ein|ein|Das ist ___ Fenster. (ein/eine?)|ein||Это окно.|This is a window.
E|das → ein|ein|Das ist eine Glas Wasser.|eine|ein|Это стакан воды.|This is a glass of water.
P|das → ein|das|Wo ist ___ Bad?|das|der;die;den|Где ванная?|Where's the bathroom?
O|das → ein|das|das Zimmer — hell — sein|Das Zimmer ist hell.||Комната — светлая — быть. — Комната светлая.|The room — bright — be. — The room is bright.
P|das → ein|das|___ Wetter ist heute schön.|Das|Der;Die;Ein|Погода сегодня хорошая.|The weather is nice today.
T|das → ein|das|___ Kind spielt. (der/die/das?)|Das||Ребёнок играет.|The child is playing.
P|das → ein|ein|Ich brauche ___ Messer.|ein|eine;einer;einem|Мне нужен нож.|I need a knife.
P|neu → bekannt|neu → ein|Das ist ___ Stift. Der Stift ist rot.|ein|der;die;eine|Это ручка. Ручка красная.|This is a pen. The pen is red.
P|neu → bekannt|bekannt → der|Das ist ein Stift. ___ Stift ist rot.|Der|Ein;Eine;Die|Это ручка. Ручка красная.|This is a pen. The pen is red.
T|neu → bekannt|bekannt → die|Das ist eine Tasche. ___ Tasche ist neu.|Die||Это сумка. Сумка новая.|This is a bag. The bag is new.
E|neu → bekannt|bekannt → das|Hier ist ein Foto. Ein Foto ist alt.|Ein|Das|Вот фотография. Фотография старая.|Here's a photo. The photo is old.
O|neu → bekannt|bekannt → der|Das ist ein Tisch. — der Tisch — groß — sein|Der Tisch ist groß.||Это стол. — стол — большой — быть. — Стол большой.|That's a table. — the table — big — be. — The table is big.
P|neu → bekannt|neu → eine|Ich habe ___ Idee!|eine|die;ein;der|У меня есть идея!|I have an idea!
T|neu → bekannt|bekannt → das|Hier ist ein Handy. ___ Handy ist teuer.|Das||Вот телефон. Телефон дорогой.|Here's a phone. The phone is expensive.
E|neu → bekannt|neu → ein|Was ist das? — Das ist der Kuli.|der|ein|Что это? — Это ручка.|What's that? — It's a biro.
P|neu → bekannt|bekannt → der|Ich habe einen Hund. ___ Hund heißt Bello.|Der|Ein;Einen;Die|У меня есть собака. Её зовут Белло.|I have a dog. The dog is called Bello.
O|neu → bekannt|bekannt → die|Da ist eine Katze. — die Katze — schwarz — sein|Die Katze ist schwarz.||Там кошка. — кошка — чёрная — быть. — Кошка чёрная.|There's a cat. — the cat — black — be. — The cat is black.
P|neu → bekannt|neu → ein|Was ist das? — Das ist ___ Kalender.|ein|der;eine;einen|Что это? — Это календарь.|What's that? — It's a calendar.
"""
TAB = lambda h: table(["", "bestimmt (bekannt)", "unbestimmt (neu)"], [["maskulin", "<b>der</b> Stift", "<b>ein</b> Stift (der → ein)"], ["feminin", "<b>die</b> Tasche", "<b>eine</b> Tasche (die → eine)"], ["neutral", "<b>das</b> Buch", "<b>ein</b> Buch (das → ein)"]])
def B(lang):
    if lang == "ru":
        return ("<p>У каждого существительного есть род: мужской — <b>der</b>, женский — <b>die</b>, средний — <b>das</b>. Род часто не совпадает с русским (der Kuli, die Uhr, das Auto), поэтому учим слово <b>вместе с артиклем</b>. "
                "Неопределённый артикль: der → <b>ein</b>, die → <b>eine</b>, das → <b>ein</b>. ein/eine — когда что-то новое, впервые; der/die/das — когда уже известно, о чём речь (neu → bekannt).</p>" + TAB(None),
                ["Учи слово с артиклем: der Tisch, die Lampe, das Buch.", "der и das → ein; die → eine.", "Впервые: Das ist <b>ein</b> Stift. Дальше: <b>Der</b> Stift ist rot.", "Не переводи род с русского: das Auto (машина), die Uhr (часы)."],
                [("Das ist ein Stift. Der Stift ist rot.", "Это ручка. Ручка красная."), ("Das ist eine Tasche.", "Это сумка."), ("Das ist ein Buch.", "Это книга."), ("Die Uhr ist neu.", "Часы новые.")],
                ["✗ <b>Die</b> Computer → ✓ <b>Der</b> Computer", "✗ <b>eine</b> Schlüssel → ✓ <b>ein</b> Schlüssel", "✗ <b>Die</b> Auto → ✓ <b>Das</b> Auto", "✗ Was ist das? — Das ist <b>der</b> Kuli → ✓ … <b>ein</b> Kuli"])
    if lang == "de":
        return ("<p>Jedes Nomen hat ein Genus: <b>der</b>, <b>die</b>, <b>das</b>. Nomen immer mit Artikel lernen. Unbestimmt: der → ein, die → eine, das → ein. Neu → ein/eine, bekannt → der/die/das (neu → bekannt).</p>" + TAB(None),
                ["Nomen mit Artikel lernen.", "der / das → ein; die → eine.", "Neu: ein Stift. Bekannt: der Stift.", "das Auto, die Uhr …"],
                [("Das ist ein Stift. Der Stift ist rot.", ""), ("Das ist eine Tasche.", ""), ("Das ist ein Buch.", ""), ("Die Uhr ist neu.", "")],
                ["✗ <b>Die</b> Computer → ✓ <b>Der</b> Computer", "✗ <b>eine</b> Schlüssel → ✓ <b>ein</b> Schlüssel", "✗ <b>Die</b> Auto → ✓ <b>Das</b> Auto", "✗ Was ist das? — Das ist <b>der</b> Kuli → ✓ … <b>ein</b> Kuli"])
    return ("<p>Every noun has a gender: masculine — <b>der</b>, feminine — <b>die</b>, neuter — <b>das</b>. The gender is often unpredictable (der Kuli, die Uhr, das Auto), so learn each word <b>with its article</b>. "
            "The indefinite article: der → <b>ein</b>, die → <b>eine</b>, das → <b>ein</b>. Use ein/eine for something new, mentioned for the first time; der/die/das once it's known (neu → bekannt).</p>" + TAB(None),
            ["Learn nouns with the article: der Tisch, die Lampe, das Buch.", "der and das → ein; die → eine.", "First mention: Das ist <b>ein</b> Stift. After that: <b>Der</b> Stift ist rot.", "Gender is grammatical: das Auto (car), die Uhr (clock)."],
            [("Das ist ein Stift. Der Stift ist rot.", "This is a pen. The pen is red."), ("Das ist eine Tasche.", "This is a bag."), ("Das ist ein Buch.", "This is a book."), ("Die Uhr ist neu.", "The clock is new.")],
            ["✗ <b>Die</b> Computer → ✓ <b>Der</b> Computer", "✗ <b>eine</b> Schlüssel → ✓ <b>ein</b> Schlüssel", "✗ <b>Die</b> Auto → ✓ <b>Das</b> Auto", "✗ Was ist das? — Das ist <b>der</b> Kuli → ✓ … <b>ein</b> Kuli"])

RULE = rule(ELS, T, "der Stift → ein Stift · die Tasche → eine Tasche", {l: B(l) for l in ("ru", "de", "en")})
