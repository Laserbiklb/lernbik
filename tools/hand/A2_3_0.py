# A2.3.0 Wechselpräpositionen: Wo? / Wohin?
from _lib import rule, note, table

ELS = {
 "Dativ": note("Где? (места не меняем: sein, liegen, stehen, wohnen, arbeiten) → <b>Dativ</b>: dem / der / dem / den.", "Wo? (kein Ortswechsel: sein, liegen, stehen, wohnen, arbeiten) → <b>Dativ</b>.", "Where? (no change of place) → <b>dative</b>."),
 "Akkusativ": note("Куда? (движение к цели: gehen, fahren, legen, stellen, hängen) → <b>Akkusativ</b>: den / die / das / die.", "Wohin? (Bewegung zum Ziel: gehen, fahren, legen, stellen) → <b>Akkusativ</b>.", "Where to? (movement to a goal) → <b>accusative</b>."),
 "im": note("Где? in + dem → <b>im</b> (im Park, im Kino).", "Wo? in + dem → <b>im</b>.", "Where? in + dem → <b>im</b>."),
 "ins": note("Куда? in + das → <b>ins</b> (ins Kino, ins Bett).", "Wohin? in + das → <b>ins</b>.", "Where to? in + das → <b>ins</b>."),
 "am": note("Где? an + dem → <b>am</b>; куда? an + das → <b>ans</b>.", "Wo? an + dem → <b>am</b>; wohin? an + das → <b>ans</b>.", "Where? an + dem → <b>am</b>; where to? an + das → <b>ans</b>."),
}
T = """
P|Dativ|Wo? sein|Ich bin in ___ Stadt.|der|die;den;das|Я в городе.|I'm in town.
P|Dativ|Wo? liegen|Das Handy liegt auf ___ Tisch.|dem|den;der;das|Телефон лежит на столе.|The phone is on the table.
T|Dativ|Wo? wohnen|Wir wohnen in ___ Wohnung im dritten Stock. (eine)|einer||Мы живём в квартире на четвёртом этаже.|We live in a flat on the third floor.
E|Dativ|Wo? arbeiten|Er arbeitet in die Bäckerei.|die|der|Он работает в пекарне.|He works at the bakery.
P|Dativ|Wo? sitzen|Die Katze sitzt unter ___ Tisch.|dem|den;der;das|Кошка сидит под столом.|The cat is sitting under the table.
T|Dativ|Wo? hängen|Das Bild hängt über ___ Sofa. (das)|dem||Картина висит над диваном.|The picture hangs above the sofa.
P|Dativ|Wo? stehen|Das Auto steht vor ___ Haus.|dem|das;den;der|Машина стоит перед домом.|The car is in front of the house.
E|Dativ|Wo? warten|Ich warte vor den Kino.|den|dem|Я жду перед кинотеатром.|I'm waiting outside the cinema.
P|Dativ|Wo? sein|Die Kinder sind in ___ Schule.|der|die;den;dem|Дети в школе.|The children are at school.
T|Dativ|Wo? liegen|Der Schlüssel liegt neben ___ Telefon. (das)|dem||Ключ лежит рядом с телефоном.|The key is next to the phone.
P|Dativ|Wo? sein|Der Garten ist hinter ___ Haus.|dem|das;den;der|Сад за домом.|The garden is behind the house.
P|Dativ|Wo? stehen|Die Lampe steht zwischen ___ Betten.|den|die;dem;der|Лампа стоит между кроватями.|The lamp is between the beds.
P|Akkusativ|Wohin? gehen|Ich gehe in ___ Stadt.|die|der;den;dem|Я иду в город.|I'm going into town.
P|Akkusativ|Wohin? legen|Ich lege das Handy auf ___ Tisch.|den|dem;der;das|Я кладу телефон на стол.|I'm putting the phone on the table.
T|Akkusativ|Wohin? fahren|Wir fahren in ___ Berge. (die, Pl.)|die||Мы едем в горы.|We're going to the mountains.
E|Akkusativ|Wohin? gehen|Er geht in der Bäckerei.|der|die|Он идёт в пекарню.|He's going to the bakery.
P|Akkusativ|Wohin? laufen|Die Katze läuft unter ___ Tisch.|den|dem;der;das|Кошка бежит под стол.|The cat runs under the table.
T|Akkusativ|Wohin? hängen|Ich hänge das Bild über ___ Sofa. (das)|das||Я вешаю картину над диваном.|I'm hanging the picture above the sofa.
P|Akkusativ|Wohin? stellen|Stell das Auto vor ___ Haus!|das|dem;den;der|Поставь машину перед домом!|Park the car in front of the house!
E|Akkusativ|Wohin? setzen|Setz dich auf dem Stuhl!|dem|den|Садись на стул!|Sit down on the chair!
P|Akkusativ|Wohin? bringen|Ich bringe die Kinder in ___ Schule.|die|der;den;dem|Я отвожу детей в школу.|I'm taking the children to school.
T|Akkusativ|Wohin? legen|Leg den Schlüssel neben ___ Telefon! (das)|das||Положи ключ рядом с телефоном!|Put the key next to the phone!
P|Akkusativ|Wohin? gehen|Wir gehen hinter ___ Haus in den Garten.|das|dem;den;der|Мы идём за дом в сад.|We're going behind the house into the garden.
P|Akkusativ|Wohin? stellen|Stell die Lampe zwischen ___ Betten!|die|den;dem;der|Поставь лампу между кроватями!|Put the lamp between the beds!
P|im|Wo? in + dem|Wir sind ___ Park.|im|in den;ins;in die|Мы в парке.|We're in the park.
P|im|Wo? in + dem|Das Essen ist ___ Kühlschrank.|im|ins;in den;am|Еда в холодильнике.|The food is in the fridge.
T|im|Wo? in + dem|Ich arbeite ___ Büro.|im||Я работаю в офисе.|I work in the office.
E|im|Wo? in + dem|Die Kinder schlafen ins Kinderzimmer.|ins|im|Дети спят в детской.|The children are sleeping in the children's room.
P|im|Wo? in + dem|Ich war gestern ___ Kino.|im|ins;in das;am|Вчера я был в кино.|I was at the cinema yesterday.
T|im|Wo? in + dem|Der Mantel hängt ___ Schrank.|im||Пальто висит в шкафу.|The coat is in the wardrobe.
P|im|Wo? in + dem|Mein Bruder liegt ___ Krankenhaus.|im|ins;in den;am|Мой брат лежит в больнице.|My brother is in hospital.
E|im|Wo? in + dem|Wir treffen uns ins Café.|ins|im|Встретимся в кафе.|Let's meet at the café.
P|ins|Wohin? in + das|Wir gehen heute ___ Kino.|ins|im;in dem;am|Сегодня мы идём в кино.|We're going to the cinema today.
P|ins|Wohin? in + das|Die Kinder gehen ___ Bett.|ins|im;in dem;in den|Дети идут спать (в кровать).|The children are going to bed.
T|ins|Wohin? in + das|Ich fahre morgen ___ Büro.|ins||Завтра я еду в офис.|I'm going to the office tomorrow.
E|ins|Wohin? in + das|Leg die Milch bitte im Kühlschrank.|im|in den|Положи молоко в холодильник.|Put the milk in the fridge, please.
P|ins|Wohin? in + das|Er muss ___ Krankenhaus.|ins|im;in dem;am|Ему нужно в больницу.|He has to go to hospital.
T|ins|Wohin? in + das|Kommst du mit ___ Schwimmbad?|ins||Пойдёшь со мной в бассейн?|Are you coming to the swimming pool?
P|ins|Wohin? in + das|Häng den Mantel ___ Schrank!|in den|im;ins;in dem|Повесь пальто в шкаф!|Hang the coat in the wardrobe!
E|ins|Wohin? in + das|Wir gehen heute Abend im Theater.|im|ins|Сегодня вечером мы идём в театр.|We're going to the theatre tonight.
P|am|Wo? an + dem|Das Bild hängt ___ Fenster.|am|ans;an das;an den|Картина висит у окна.|The picture is by the window.
P|am|Wohin? an + das|Ich stelle den Tisch ___ Fenster.|ans|am;an dem;im|Я ставлю стол к окну.|I'm putting the table by the window.
T|am|Wo? an + dem|Wir machen Urlaub ___ Meer.|am||Мы отдыхаем на море.|We're on holiday by the sea.
E|am|Wohin? an + das|Im Sommer fahren wir am Meer.|am|ans|Летом мы едем на море.|In summer we go to the seaside.
P|am|Wo? an + dem|Er sitzt ___ Computer.|am|ans;an den;im|Он сидит за компьютером.|He's sitting at the computer.
T|am|Wohin? an + das|Komm bitte ___ Telefon!|ans||Подойди, пожалуйста, к телефону!|Come to the phone, please!
P|am|Wo? an + dem|Treffen wir uns ___ Bahnhof?|am|ans;an den;in den|Встретимся на вокзале?|Shall we meet at the station?
E|am|Wo? an + dem|Wir wohnen ans Meer.|ans|am|Мы живём у моря.|We live by the sea.
O|Dativ|Wo?|Wo ist das Buch?|Das Buch liegt auf dem Tisch.|Auf dem Tisch liegt das Buch.|Где книга? — Книга лежит на столе.|Where is the book? — The book is on the table.
O|Akkusativ|Wohin?|Wohin legst du das Buch?|Ich lege das Buch auf den Tisch.||Куда ты кладёшь книгу? — Я кладу книгу на стол.|Where are you putting the book? — I'm putting the book on the table.
O|ins|Wohin?|Wohin geht ihr heute?|Wir gehen heute ins Kino.|Heute gehen wir ins Kino.|Куда вы идёте сегодня? — Мы идём в кино.|Where are you going today? — We're going to the cinema.
O|im|Wo?|Wo wart ihr gestern?|Wir waren gestern im Kino.|Gestern waren wir im Kino.|Где вы были вчера? — Мы были в кино.|Where were you yesterday? — We were at the cinema.
"""
TAB = lambda h: table(h, [["Wo? (где?)", "<b>Dativ</b>", "Ich bin <b>im</b> Park. Das Buch liegt auf <b>dem</b> Tisch."], ["Wohin? (куда?)", "<b>Akkusativ</b>", "Ich gehe <b>in den</b> Park. Ich lege das Buch auf <b>den</b> Tisch."]])
def B(lang):
    t = {"ru": ["Вопрос", "Падеж", "Пример"], "de": ["Frage", "Kasus", "Beispiel"], "en": ["Question", "Case", "Example"]}[lang]
    if lang == "ru":
        return ("<p>Предлоги <b>in, an, auf, über, unter, vor, hinter, neben, zwischen</b> бывают с двумя падежами. "
                "<b>Wo?</b> (где? — место, движения нет) → <b>Dativ</b>. <b>Wohin?</b> (куда? — движение к цели) → <b>Akkusativ</b>. "
                "Слияния: in + dem = <b>im</b>, in + das = <b>ins</b>, an + dem = <b>am</b>, an + das = <b>ans</b>.</p>" + TAB(t),
                ["Задай вопрос: где? или куда?", "Где? (sein, liegen, stehen, wohnen, arbeiten, warten) → Dativ: dem, der, dem, den.",
                 "Куда? (gehen, fahren, legen, stellen, hängen, setzen) → Akkusativ: den, die, das, die.", "Как по-русски: «в парк<b>е</b>» — где, «в парк» — куда."],
                [("Ich bin im Park.", "Я в парке."), ("Ich gehe in den Park.", "Я иду в парк."), ("Wir gehen ins Kino.", "Мы идём в кино."), ("Das Bild hängt an der Wand.", "Картина висит на стене.")],
                ["✗ Er arbeitet in <b>die</b> Bäckerei → ✓ in <b>der</b> Bäckerei (где? → Dat)", "✗ Er geht in <b>der</b> Bäckerei → ✓ in <b>die</b> Bäckerei (куда? → Akk)",
                 "✗ Wir gehen <b>im</b> Theater → ✓ <b>ins</b> Theater", "✗ Wir wohnen <b>ans</b> Meer → ✓ <b>am</b> Meer"])
    if lang == "de":
        return ("<p>Die Präpositionen <b>in, an, auf, über, unter, vor, hinter, neben, zwischen</b> stehen mit zwei Kasus. "
                "<b>Wo?</b> (Ort, keine Bewegung) → <b>Dativ</b>. <b>Wohin?</b> (Bewegung zum Ziel) → <b>Akkusativ</b>. "
                "Kurzformen: in + dem = <b>im</b>, in + das = <b>ins</b>, an + dem = <b>am</b>, an + das = <b>ans</b>.</p>" + TAB(t),
                ["Frage: Wo? oder Wohin?", "Wo? (sein, liegen, stehen, wohnen, arbeiten, warten) → Dativ: dem, der, dem, den.",
                 "Wohin? (gehen, fahren, legen, stellen, hängen, setzen) → Akkusativ: den, die, das, die.", "Kurzformen nicht vergessen: im / ins, am / ans."],
                [("Ich bin im Park.", ""), ("Ich gehe in den Park.", ""), ("Wir gehen ins Kino.", ""), ("Das Bild hängt an der Wand.", "")],
                ["✗ Er arbeitet in <b>die</b> Bäckerei → ✓ in <b>der</b> Bäckerei (Wo? → Dat)", "✗ Er geht in <b>der</b> Bäckerei → ✓ in <b>die</b> Bäckerei (Wohin? → Akk)",
                 "✗ Wir gehen <b>im</b> Theater → ✓ <b>ins</b> Theater", "✗ Wir wohnen <b>ans</b> Meer → ✓ <b>am</b> Meer"])
    return ("<p>The prepositions <b>in, an, auf, über, unter, vor, hinter, neben, zwischen</b> take two cases. "
            "<b>Wo?</b> (where? — a place, no movement) → <b>dative</b> (Dativ). <b>Wohin?</b> (where to? — movement to a goal) → <b>accusative</b> (Akkusativ). "
            "Short forms: in + dem = <b>im</b>, in + das = <b>ins</b>, an + dem = <b>am</b>, an + das = <b>ans</b>.</p>" + TAB(t),
            ["Ask: where? or where to?", "Where? (sein, liegen, stehen, wohnen, arbeiten, warten) → dative: dem, der, dem, den.",
             "Where to? (gehen, fahren, legen, stellen, hängen, setzen) → accusative: den, die, das, die.", "Don't forget the short forms: im / ins, am / ans."],
            [("Ich bin im Park.", "I'm in the park."), ("Ich gehe in den Park.", "I'm going to the park."), ("Wir gehen ins Kino.", "We're going to the cinema."), ("Das Bild hängt an der Wand.", "The picture is on the wall.")],
            ["✗ Er arbeitet in <b>die</b> Bäckerei → ✓ in <b>der</b> Bäckerei (where? → dat.)", "✗ Er geht in <b>der</b> Bäckerei → ✓ in <b>die</b> Bäckerei (where to? → acc.)",
             "✗ Wir gehen <b>im</b> Theater → ✓ <b>ins</b> Theater", "✗ Wir wohnen <b>ans</b> Meer → ✓ <b>am</b> Meer"])

RULE = rule(ELS, T, "im Park (Dat) · in den Park (Akk)", {l: B(l) for l in ("ru", "de", "en")})
