# A1.3.3 der → er, die → sie, das → es
from _lib import rule, note, table

ELS = {
 "er": note("der-слово → <b>er</b> (и для вещей!): Der Tisch ist neu. <b>Er</b> ist schön.", "der → <b>er</b>: Der Tisch ist neu. Er ist schön.", "der noun → <b>er</b> (for things too!): Der Tisch ist neu. <b>Er</b> ist schön."),
 "sie": note("die-слово → <b>sie</b>: Die Lampe ist alt. <b>Sie</b> ist hässlich.", "die → <b>sie</b>: Die Lampe ist alt. Sie ist hässlich.", "die noun → <b>sie</b>: Die Lampe ist alt. <b>Sie</b> ist hässlich."),
 "es": note("das-слово → <b>es</b>: Das Sofa ist bequem. <b>Es</b> ist neu.", "das → <b>es</b>: Das Sofa ist bequem. Es ist neu.", "das noun → <b>es</b>: Das Sofa ist bequem. <b>Es</b> ist neu."),
 "Plural": note("Множественное число (<b>Plural</b>) → <b>sie</b> + глагол во мн. ч.: Die Stühle sind neu. <b>Sie</b> sind bequem.", "<b>Plural</b> → sie + Verb im Plural: Sie sind bequem.", "Plural → <b>sie</b> + plural verb: Die Stühle sind neu. <b>Sie</b> sind bequem."),
}
T = """
P|er|der → er|Der Tisch ist neu. ___ ist schön.|Er|Sie;Es;Der|Стол новый. Он красивый.|The table is new. It's nice.
P|er|der → er|Wo ist der Schlüssel? — ___ liegt auf dem Tisch.|Er|Sie;Es;Ihn|Где ключ? — Он лежит на столе.|Where's the key? — It's on the table.
T|er|der → er|Der Kühlschrank ist alt. ___ ist kaputt.|Er||Холодильник старый. Он сломан.|The fridge is old. It's broken.
E|er|der → er|Der Schrank ist groß. Es ist aus Holz.|Es|Er|Шкаф большой. Он из дерева.|The wardrobe is big. It's made of wood.
O|er|der → er|der Stuhl — bequem — er|Er ist bequem.||Стул — удобный — он. — Он удобный.|The chair — comfortable — it. — It's comfortable.
P|er|der → er|Wie ist der Teppich? — ___ ist sehr weich.|Er|Sie;Es;Den|Какой ковёр? — Очень мягкий.|What's the carpet like? — It's very soft.
T|er|der → er|Mein Bruder ist 20. ___ studiert in Kiel.|Er||Моему брату 20. Он учится в Киле.|My brother is 20. He studies in Kiel.
E|er|der → er|Der Computer ist neu, aber sie ist langsam.|sie|er|Компьютер новый, но он медленный.|The computer is new, but it's slow.
P|er|der → er|Der Balkon ist klein, aber ___ ist sonnig.|er|sie;es;der ist|Балкон маленький, но солнечный.|The balcony is small, but it's sunny.
O|er|der → er|der Kaffee — kalt — er|Er ist kalt.||Кофе — холодный — он. — Он холодный.|The coffee — cold — it. — It's cold.
P|er|der → er|Was kostet der Fernseher? — ___ kostet 300 Euro.|Er|Sie;Es;Das|Сколько стоит телевизор? — 300 евро.|How much is the TV? — It costs 300 euros.
T|er|der → er|Wo ist der Bahnhof? — ___ ist dort drüben.|Er||Где вокзал? — Вон там.|Where's the station? — It's over there.
P|er|der → er|Der Garten ist schön. ___ ist sehr groß.|Er|Sie;Es;Ihn|Сад красивый. Он очень большой.|The garden is lovely. It's very big.
P|sie|die → sie|Die Lampe ist alt. ___ ist hässlich.|Sie|Er;Es;Die ist|Лампа старая. Она некрасивая.|The lamp is old. It's ugly.
P|sie|die → sie|Wo ist die Küche? — ___ ist links.|Sie|Er;Es;Ihr|Где кухня? — Слева.|Where's the kitchen? — It's on the left.
T|sie|die → sie|Die Wohnung ist teuer. ___ kostet 900 Euro.|Sie||Квартира дорогая. Она стоит 900 евро.|The flat is expensive. It costs 900 euros.
E|sie|die → sie|Die Tasche ist schön. Er ist aus Leder.|Er|Sie|Сумка красивая. Она из кожи.|The bag is nice. It's made of leather.
O|sie|die → sie|die Uhr — kaputt — sie|Sie ist kaputt.||Часы — сломаны — они. — Они сломаны.|The clock — broken — it. — It's broken.
P|sie|die → sie|Wie ist die Pizza? — ___ ist lecker.|Sie|Er;Es;Ihr|Какая пицца? — Вкусная.|How's the pizza? — It's tasty.
T|sie|die → sie|Meine Schwester wohnt in Wien. ___ arbeitet dort.|Sie||Моя сестра живёт в Вене. Она там работает.|My sister lives in Vienna. She works there.
E|sie|die → sie|Die Jacke ist warm, aber es ist zu klein.|es|sie|Куртка тёплая, но слишком маленькая.|The jacket is warm, but it's too small.
O|sie|die → sie|die Milch — frisch — sie|Sie ist frisch.||Молоко — свежее — оно. — Оно свежее.|The milk — fresh — it. — It's fresh.
P|sie|die → sie|Die Tür ist offen. Mach ___ bitte zu!|sie|er;es;ihr|Дверь открыта. Закрой её, пожалуйста!|The door is open. Please close it!
T|sie|die → sie|Wo ist die Brille? — ___ liegt im Bad.|Sie||Где очки? — В ванной.|Where are the glasses? — They're in the bathroom.
P|sie|die → sie|Die Straße ist laut. ___ ist sehr lang.|Sie|Er;Es;Die|Улица шумная. Она очень длинная.|The street is noisy. It's very long.
P|es|das → es|Das Sofa ist bequem. ___ ist neu.|Es|Er;Sie;Das ist|Диван удобный. Он новый.|The sofa is comfortable. It's new.
P|es|das → es|Wo ist das Bad? — ___ ist rechts.|Es|Er;Sie;Ihm|Где ванная? — Справа.|Where's the bathroom? — It's on the right.
T|es|das → es|Das Zimmer ist hell. ___ hat zwei Fenster.|Es||Комната светлая. В ней два окна.|The room is bright. It has two windows.
E|es|das → es|Das Bett ist groß. Er ist sehr bequem.|Er|Es|Кровать большая. Она очень удобная.|The bed is big. It's very comfortable.
O|es|das → es|das Haus — alt — es|Es ist alt.||Дом — старый — он. — Он старый.|The house — old — it. — It's old.
P|es|das → es|Was kostet das Regal? — ___ kostet 50 Euro.|Es|Er;Sie;Das kostet|Сколько стоит полка? — 50 евро.|How much is the shelf? — It costs 50 euros.
T|es|das → es|Das Kind ist drei. ___ geht in den Kindergarten.|Es||Ребёнку три года. Он ходит в детский сад.|The child is three. He/she goes to nursery.
E|es|das → es|Das Auto ist schnell, aber sie ist teuer.|sie|es|Машина быстрая, но дорогая.|The car is fast, but it's expensive.
O|es|das → es|das Fenster — schmutzig — es|Es ist schmutzig.||Окно — грязное — оно. — Оно грязное.|The window — dirty — it. — It's dirty.
P|es|das → es|Wie ist das Wetter? — ___ ist schön.|Es|Er;Sie;Das ist|Какая погода? — Хорошая.|What's the weather like? — It's nice.
T|es|das → es|Das Handy ist neu. ___ war teuer.|Es||Телефон новый. Он был дорогой.|The phone is new. It was expensive.
P|es|das → es|Das Buch ist spannend. Ich lese ___ jeden Abend.|es|er;sie;ihn|Книга интересная. Я читаю её каждый вечер.|The book is exciting. I read it every evening.
P|Plural|Plural → sie|Die Stühle sind neu. ___ sind bequem.|Sie|Er;Es;Die sind|Стулья новые. Они удобные.|The chairs are new. They're comfortable.
P|Plural|Plural → sie sind|Die Kinder sind im Garten. Sie ___ Fußball.|spielen|spielt;spielst;spiele|Дети в саду. Они играют в футбол.|The children are in the garden. They're playing football.
T|Plural|Plural → sie|Die Schuhe sind teuer. ___ kosten 120 Euro.|Sie||Туфли дорогие. Они стоят 120 евро.|The shoes are expensive. They cost 120 euros.
E|Plural|Plural → sie sind|Die Äpfel sind frisch. Sie ist aus Polen.|ist|sind|Яблоки свежие. Они из Польши.|The apples are fresh. They're from Poland.
O|Plural|Plural → sie|die Zimmer — klein — sie|Sie sind klein.||Комнаты — маленькие — они. — Они маленькие.|The rooms — small — they. — They're small.
P|Plural|Plural → sie|Wo sind die Schlüssel? — ___ liegen im Flur.|Sie|Er;Es;Ihr|Где ключи? — В прихожей.|Where are the keys? — They're in the hall.
T|Plural|Plural → sie sind|Die Nachbarn sind nett. Sie ___ aus Italien. (sein)|sind||Соседи милые. Они из Италии.|The neighbours are nice. They're from Italy.
E|Plural|Plural → sie|Die Blumen sind schön. Es sind rot.|Es|Sie|Цветы красивые. Они красные.|The flowers are lovely. They're red.
O|Plural|Plural → sie|die Möbel — modern — sie|Sie sind modern.||Мебель — современная — она. — Она современная.|The furniture — modern — it. — It's modern.
P|Plural|Plural → sie sind|Meine Eltern wohnen in Kiew. Sie ___ Rentner.|sind|ist;seid;bist|Мои родители живут в Киеве. Они пенсионеры.|My parents live in Kyiv. They're retired.
T|Plural|Plural → sie|Die Fenster sind groß. ___ sind sehr hell.|Sie||Окна большие. Они очень светлые.|The windows are big. They're very bright.
P|Plural|Plural → sie|Die Tomaten sind reif. ___ schmecken gut.|Sie|Er;Es;Die schmecken|Помидоры спелые. Они вкусные.|The tomatoes are ripe. They taste good.
P|Plural|Plural → sie sind|Die Bücher ___ alt.|sind|ist;seid;bin|Книги старые.|The books are old.
"""
TAB = lambda h: table(["Nomen", "Pronomen"], [["<b>der</b> Tisch", "<b>er</b>"], ["<b>die</b> Lampe", "<b>sie</b>"], ["<b>das</b> Sofa", "<b>es</b>"], ["<b>die</b> Stühle (Plural)", "<b>sie</b> + sind"]])
def B(lang):
    if lang == "ru":
        return ("<p>Чтобы не повторять существительное, заменяем его местоимением по <b>артиклю</b>: der → <b>er</b>, die → <b>sie</b>, das → <b>es</b>, множественное число → <b>sie</b>. "
                "Это работает и для вещей: der Tisch → er (по-русски «стол — он», а вот das Sofa → es, die Uhr → sie).</p>" + TAB(None),
                ["Смотри на артикль, а не на русский перевод!", "der → er, die → sie, das → es.", "Много (Plural) → sie + глагол во мн. ч.: Sie <b>sind</b> …", "die Brille → sie (одна вещь, ед. ч.), die Möbel → sie (мн. ч.)."],
                [("Der Tisch ist neu. Er ist schön.", "Стол новый. Он красивый."), ("Die Lampe ist alt. Sie ist hässlich.", "Лампа старая. Она некрасивая."), ("Das Sofa ist bequem. Es ist neu.", "Диван удобный. Он новый."), ("Die Stühle sind neu. Sie sind bequem.", "Стулья новые. Они удобные.")],
                ["✗ Der Schrank … <b>Es</b> ist … → ✓ <b>Er</b> ist …", "✗ Das Bett … <b>Er</b> ist … → ✓ <b>Es</b> ist …", "✗ Die Äpfel … Sie <b>ist</b> … → ✓ Sie <b>sind</b> …", "✗ Die Blumen … <b>Es</b> sind → ✓ <b>Sie</b> sind"])
    if lang == "de":
        return ("<p>Pronomen nach dem <b>Artikel</b>: der → <b>er</b>, die → <b>sie</b>, das → <b>es</b>, Plural → <b>sie</b>. Auch für Sachen: der Tisch → er.</p>" + TAB(None),
                ["Auf den Artikel achten.", "der → er, die → sie, das → es.", "Plural → sie + Verb im Plural.", "die Brille → sie, die Möbel → sie (Plural)."],
                [("Der Tisch ist neu. Er ist schön.", ""), ("Die Lampe ist alt. Sie ist hässlich.", ""), ("Das Sofa ist bequem. Es ist neu.", ""), ("Die Stühle sind neu. Sie sind bequem.", "")],
                ["✗ Der Schrank … <b>Es</b> ist … → ✓ <b>Er</b> ist …", "✗ Das Bett … <b>Er</b> ist … → ✓ <b>Es</b> ist …", "✗ Die Äpfel … Sie <b>ist</b> … → ✓ Sie <b>sind</b> …", "✗ Die Blumen … <b>Es</b> sind → ✓ <b>Sie</b> sind"])
    return ("<p>To avoid repeating a noun, replace it with a pronoun that matches its <b>article</b>: der → <b>er</b>, die → <b>sie</b>, das → <b>es</b>, plural → <b>sie</b>. "
            "This works for things too: in English it's \"it\", in German der Tisch → er, die Lampe → sie, das Sofa → es.</p>" + TAB(None),
            ["Look at the article, not the English!", "der → er, die → sie, das → es.", "Plural → sie + plural verb: Sie <b>sind</b> …", "die Brille → sie (one thing, singular), die Möbel → sie (plural)."],
            [("Der Tisch ist neu. Er ist schön.", "The table is new. It's nice."), ("Die Lampe ist alt. Sie ist hässlich.", "The lamp is old. It's ugly."), ("Das Sofa ist bequem. Es ist neu.", "The sofa is comfortable. It's new."), ("Die Stühle sind neu. Sie sind bequem.", "The chairs are new. They're comfortable.")],
            ["✗ Der Schrank … <b>Es</b> ist … → ✓ <b>Er</b> ist …", "✗ Das Bett … <b>Er</b> ist … → ✓ <b>Es</b> ist …", "✗ Die Äpfel … Sie <b>ist</b> … → ✓ Sie <b>sind</b> …", "✗ Die Blumen … <b>Es</b> sind → ✓ <b>Sie</b> sind"])

RULE = rule(ELS, T, "Der Tisch ist neu. Er ist schön.", {l: B(l) for l in ("ru", "de", "en")})
