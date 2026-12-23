# A1.3.1 Akkusativ: den / einen
from _lib import rule, note, table

ELS = {
 "den": note("Мужской род в Akkusativ: der → <b>den</b>: Ich nehme <b>den</b> Tisch.", "Maskulin: der → <b>den</b>.", "Masculine in the accusative: der → <b>den</b>: Ich nehme <b>den</b> Tisch."),
 "einen": note("ein (мужской род) → <b>einen</b>: Ich brauche <b>einen</b> Stuhl.", "ein (maskulin) → <b>einen</b>.", "ein (masculine) → <b>einen</b>: Ich brauche <b>einen</b> Stuhl."),
 "eine": note("die / das / множественное — <b>без изменений</b>: Ich kaufe die Lampe, <b>eine</b> Lampe, das Sofa, ein Sofa.", "die / das / Plural bleiben: die Lampe, <b>eine</b> Lampe, ein Sofa.", "die / das / plural — <b>no change</b>: Ich kaufe die Lampe, <b>eine</b> Lampe, das Sofa, ein Sofa."),
 "Was": note("Akkusativ — дополнение: <b>Was</b>? / Wen? После haben, brauchen, kaufen, suchen, nehmen, finden …", "Akkusativ antwortet auf <b>Was</b>? / Wen? (haben, brauchen, kaufen …)", "The accusative is the object: <b>Was</b>? / Wen? After haben, brauchen, kaufen, suchen, nehmen, finden …"),
}
T = """
P|den|der → den|Ich kaufe ___ Tisch.|den|der;dem;die|Я покупаю этот стол.|I'm buying the table.
P|den|der → den|Wir nehmen ___ Schrank.|den|der;dem;das|Мы берём этот шкаф.|We'll take the wardrobe.
T|den|der → den|Siehst du ___ Hund? (der)|den||Ты видишь собаку?|Can you see the dog?
E|den|der → den|Ich finde der Stuhl sehr schön.|der|den|Мне очень нравится этот стул.|I think the chair is really nice.
P|den|der → den|Er sucht ___ Schlüssel.|den|der;dem;des|Он ищет ключ.|He's looking for the key.
O|den|der → den|ich — der Kühlschrank — brauchen|Ich brauche den Kühlschrank.|Den Kühlschrank brauche ich.|Я — холодильник — нуждаться. — Мне нужен холодильник.|I — the fridge — need. — I need the fridge.
T|den|der → den|Wie findest du ___ Teppich? (der)|den||Как тебе ковёр?|What do you think of the carpet?
E|den|der → den|Kennst du der Mann dort?|der|den|Ты знаешь того мужчину?|Do you know the man over there?
P|den|der → den|Ich trinke ___ Kaffee ohne Zucker.|den|der;dem;die|Я пью кофе без сахара.|I drink the coffee without sugar.
O|den|der → den|wir — der Fernseher — verkaufen|Wir verkaufen den Fernseher.|Den Fernseher verkaufen wir.|Мы — телевизор — продавать. — Мы продаём телевизор.|We — the TV — sell. — We're selling the TV.
P|den|der → den|Hast du ___ Brief gelesen?|den|der;dem;das|Ты прочитал письмо?|Have you read the letter?
T|den|der → den|Ich mag ___ Sommer. (der)|den||Я люблю лето.|I like summer.
P|den|Nominativ bleibt|___ Tisch ist neu.|Der|Den;Dem;Einen|Стол новый.|The table is new.
P|einen|ein → einen|Ich brauche ___ Stuhl.|einen|ein;eine;einem|Мне нужен стул.|I need a chair.
P|einen|ein → einen|Hast du ___ Balkon?|einen|ein;eine;einer|У тебя есть балкон?|Do you have a balcony?
T|einen|ein → einen|Wir suchen ___ Kühlschrank. (ein)|einen||Мы ищем холодильник.|We're looking for a fridge.
E|einen|ein → einen|Ich habe ein Bruder.|ein|einen|У меня есть брат.|I have a brother.
O|einen|ein → einen|ich — ein Kaffee — möchten|Ich möchte einen Kaffee.||Я — кофе — хотеть. — Я хочу кофе.|I — a coffee — would like. — I'd like a coffee.
P|einen|ein → einen|Er kauft ___ Computer.|einen|ein;eine;einem|Он покупает компьютер.|He's buying a computer.
T|einen|ein → einen|Ich esse ___ Apfel. (ein)|einen||Я ем яблоко.|I'm eating an apple.
E|einen|ein → einen|Wir haben ein Garten.|ein|einen|У нас есть сад.|We have a garden.
O|einen|ein → einen|sie — ein Sohn — haben|Sie hat einen Sohn.||Она — сын — иметь. — У неё есть сын.|She — a son — have. — She has a son.
P|einen|ein → einen|Ich schreibe ___ Brief.|einen|ein;eine;einem|Я пишу письмо.|I'm writing a letter.
T|einen|ein → einen|Brauchst du ___ Regenschirm? (ein)|einen||Тебе нужен зонт?|Do you need an umbrella?
P|einen|ein → einen|Die Wohnung hat ___ Keller.|einen|ein;eine;einer|В квартире есть подвал.|The flat has a cellar.
O|einen|ein → einen|wir — ein Tisch — für vier Personen — suchen|Wir suchen einen Tisch für vier Personen.|Für vier Personen suchen wir einen Tisch.|Мы — стол — на четверых — искать. — Мы ищем стол на четверых.|We — a table — for four people — look for. — We're looking for a table for four.
P|eine|die bleibt|Ich kaufe ___ Lampe.|eine|einen;ein;einer|Я покупаю лампу.|I'm buying a lamp.
P|eine|das bleibt|Wir brauchen ___ Sofa.|ein|einen;eine;einem|Нам нужен диван.|We need a sofa.
T|eine|die bleibt|Ich nehme ___ Tasche. (die)|die||Я возьму эту сумку.|I'll take the bag.
E|eine|das bleibt|Er kauft einen Fahrrad.|einen|ein|Он покупает велосипед.|He's buying a bike.
O|eine|die bleibt|ich — eine Wohnung — suchen|Ich suche eine Wohnung.||Я — квартира — искать. — Я ищу квартиру.|I — a flat — look for. — I'm looking for a flat.
P|eine|das bleibt|Siehst du ___ Haus da?|das|den;dem;der|Видишь вон тот дом?|Can you see the house over there?
T|eine|das bleibt|Ich lese ___ Buch. (ein)|ein||Я читаю книгу.|I'm reading a book.
E|eine|die bleibt|Hast du einen Katze?|einen|eine|У тебя есть кошка?|Do you have a cat?
O|eine|Plural bleibt|wir — die Stühle — nehmen|Wir nehmen die Stühle.||Мы — стулья — брать. — Мы берём стулья.|We — the chairs — take. — We'll take the chairs.
P|eine|die bleibt|Ich finde ___ Küche super.|die|den;der;dem|Мне очень нравится кухня.|I think the kitchen is great.
T|eine|das bleibt|Er hat ___ Auto. (ein)|ein||У него есть машина.|He has a car.
P|eine|Plural bleibt|Ich brauche ___ Gläser.|die|den;der;dem|Мне нужны стаканы.|I need the glasses.
O|eine|das bleibt|sie — ein Kind — haben|Sie hat ein Kind.||Она — ребёнок — иметь. — У неё есть ребёнок.|She — a child — have. — She has a child.
P|Was|Was? → Akk|Was brauchst du? — ___ Schrank.|Einen|Ein;Eine;Einem|Что тебе нужно? — Шкаф.|What do you need? — A wardrobe.
P|Was|Wen? → Akk|Wen besuchst du? — ___ Opa.|Den|Der;Dem;Die|Кого ты навещаешь? — Дедушку.|Who are you visiting? — Grandad.
T|Was|Was? → Akk|___ kaufst du? — Einen Teppich.|Was||Что ты покупаешь? — Ковёр.|What are you buying? — A carpet.
E|Was|Wen? → Akk|Wer suchst du? — Den Lehrer.|Wer|Wen|Кого ты ищешь? — Учителя.|Who are you looking for? — The teacher.
O|Was|Was? → Akk|Frage: du — suchen — was|Was suchst du?||Вопрос: ты — искать — что. — Что ты ищешь?|Question: you — look for — what. — What are you looking for?
P|Was|Wer? → Nom|___ ist das? — Das ist mein Bruder.|Wer|Wen;Was;Wem|Кто это? — Это мой брат.|Who is that? — That's my brother.
T|Was|Wen? → Akk|___ rufst du an? — Meinen Vater.|Wen||Кому ты звонишь? — Папе.|Who are you calling? — My father.
E|Was|Was? → Akk|Was brauchst du? — Ein Kugelschreiber.|Ein|Einen|Что тебе нужно? — Ручка.|What do you need? — A biro.
O|Was|Wen? → Akk|Frage: ihr — einladen — wen|Wen ladet ihr ein?||Вопрос: вы — пригласить — кого. — Кого вы приглашаете?|Question: you (all) — invite — whom. — Who are you inviting?
P|Was|Was? → Akk|Was nimmst du? — ___ Salat.|Den|Der;Dem;Die|Что ты берёшь? — Салат.|What are you having? — The salad.
T|Was|Wen? → Akk|Wen fragst du? — ___ Lehrer. (der)|Den||Кого ты спрашиваешь? — Учителя.|Who are you asking? — The teacher.
"""
TAB = lambda h: table(["", "Nominativ", "Akkusativ"], [["der", "der / ein Tisch", "<b>den</b> / <b>einen</b> Tisch"], ["die", "die / eine Lampe", "die / <b>eine</b> Lampe"], ["das", "das / ein Sofa", "das / ein Sofa"], ["Plural", "die Stühle", "die Stühle"]])
def B(lang):
    if lang == "ru":
        return ("<p>Akkusativ — это дополнение, отвечает на <b>Was?</b> / Wen? (что? кого?). Он нужен после haben, brauchen, kaufen, suchen, nehmen, finden, sehen … "
                "Меняется <b>только мужской род</b>: der → <b>den</b>, ein → <b>einen</b>. die, das и множественное число не меняются.</p>" + TAB(None),
                ["Кто/что делает? → Nominativ: <b>Der</b> Tisch ist neu.", "Что? кого? → Akkusativ: Ich kaufe <b>den</b> Tisch.", "Только der-слова: der → den, ein → einen.", "die, das, мн. ч. — как в Nominativ."],
                [("Ich brauche einen Tisch.", "Мне нужен стол."), ("Ich nehme den Stuhl.", "Я возьму стул."), ("Ich kaufe eine Lampe.", "Я покупаю лампу."), ("Wir haben ein Sofa.", "У нас есть диван.")],
                ["✗ Ich finde <b>der</b> Stuhl schön → ✓ <b>den</b> Stuhl", "✗ Ich habe <b>ein</b> Bruder → ✓ <b>einen</b> Bruder", "✗ <b>einen</b> Fahrrad (das) → ✓ <b>ein</b> Fahrrad", "✗ <b>Wer</b> suchst du? → ✓ <b>Wen</b> suchst du?"])
    if lang == "de":
        return ("<p>Der Akkusativ antwortet auf <b>Was?</b> / Wen? (nach haben, brauchen, kaufen, suchen, nehmen, finden …). Nur maskulin ändert sich: der → <b>den</b>, ein → <b>einen</b>.</p>" + TAB(None),
                ["Subjekt → Nominativ.", "Was? Wen? → Akkusativ.", "der → den, ein → einen.", "die, das, Plural bleiben."],
                [("Ich brauche einen Tisch.", ""), ("Ich nehme den Stuhl.", ""), ("Ich kaufe eine Lampe.", ""), ("Wir haben ein Sofa.", "")],
                ["✗ Ich finde <b>der</b> Stuhl schön → ✓ <b>den</b> Stuhl", "✗ Ich habe <b>ein</b> Bruder → ✓ <b>einen</b> Bruder", "✗ <b>einen</b> Fahrrad → ✓ <b>ein</b> Fahrrad", "✗ <b>Wer</b> suchst du? → ✓ <b>Wen</b> suchst du?"])
    return ("<p>The accusative is the object; it answers <b>Was?</b> / Wen? (what? whom?). You need it after haben, brauchen, kaufen, suchen, nehmen, finden, sehen … "
            "<b>Only the masculine</b> changes: der → <b>den</b>, ein → <b>einen</b>. die, das and the plural stay the same.</p>" + TAB(None),
            ["Who/what does it? → nominative: <b>Der</b> Tisch ist neu.", "What? whom? → accusative: Ich kaufe <b>den</b> Tisch.", "Only der-words: der → den, ein → einen.", "die, das, plural — same as nominative."],
            [("Ich brauche einen Tisch.", "I need a table."), ("Ich nehme den Stuhl.", "I'll take the chair."), ("Ich kaufe eine Lampe.", "I'm buying a lamp."), ("Wir haben ein Sofa.", "We have a sofa.")],
            ["✗ Ich finde <b>der</b> Stuhl schön → ✓ <b>den</b> Stuhl", "✗ Ich habe <b>ein</b> Bruder → ✓ <b>einen</b> Bruder", "✗ <b>einen</b> Fahrrad (das) → ✓ <b>ein</b> Fahrrad", "✗ <b>Wer</b> suchst du? → ✓ <b>Wen</b> suchst du?"])

RULE = rule(ELS, T, "Ich brauche einen Tisch.", {l: B(l) for l in ("ru", "de", "en")})
