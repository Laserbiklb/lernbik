# A1.7.1 Dativ: Artikel
from _lib import rule, note, table

ELS = {
 "dem": note("der / das → <b>dem</b>, ein → <b>einem</b>, mein → <b>meinem</b>: mit dem Bus, mit einem Freund.", "der / das → <b>dem</b>, einem, meinem.", "der / das → <b>dem</b>, ein → <b>einem</b>, mein → <b>meinem</b>: mit dem Bus, mit einem Freund."),
 "einer": note("die → <b>der</b>, eine → <b>einer</b>, meine → <b>meiner</b>: mit der Kollegin, mit einer Freundin.", "die → der, eine → <b>einer</b>, meine → meiner.", "die → <b>der</b>, eine → <b>einer</b>, meine → <b>meiner</b>: mit der Kollegin, mit einer Freundin."),
 "Kindern": note("Множественное число → <b>den</b> + слово на <b>-n</b>: mit den <b>Kindern</b>, mit meinen Freunden.", "Plural → <b>den</b> + Nomen auf <b>-n</b>: mit den <b>Kindern</b>.", "Plural → <b>den</b> + noun ending in <b>-n</b>: mit den <b>Kindern</b>, mit meinen Freunden."),
 "Wem": note("Вопрос к Dativ — <b>Wem?</b> (кому?) / Mit wem? (с кем?).", "Frage: <b>Wem?</b> / Mit wem?", "The dative question is <b>Wem?</b> (to whom?) / Mit wem? (with whom?)."),
}
T = """
P|dem|der → dem|Ich spreche mit ___ Chef.|dem|der;den;des|Я говорю с шефом.|I'm talking to the boss.
P|dem|das → dem|Wir spielen mit ___ Kind.|dem|das;den;der|Мы играем с ребёнком.|We're playing with the child.
T|dem|ein → einem|Sie wohnt mit ___ Freund zusammen. (ein)|einem||Она живёт с другом.|She lives with a friend.
E|dem|der → dem|Ich gehe mit den Hund spazieren.|den|dem|Я гуляю с собакой.|I'm taking the dog for a walk.
P|dem|mein → meinem|Ich fahre mit ___ Bruder in den Urlaub.|meinem|meinen;mein;meiner|Я еду в отпуск с братом.|I'm going on holiday with my brother.
T|dem|der → dem|Er telefoniert mit ___ Arzt. (der)|dem||Он говорит по телефону с врачом.|He's on the phone to the doctor.
O|dem|ein → einem|Kaffee — ein Kollege — trinken|Ich trinke Kaffee mit einem Kollegen.|Ich trinke mit einem Kollegen Kaffee.;Mit einem Kollegen trinke ich Kaffee.|Кофе — коллега — пить. — Я пью кофе с коллегой.|Coffee — a colleague — drink. — I'm having coffee with a colleague.
E|dem|das → dem|Das Kind spielt mit das Auto.|das|dem|Ребёнок играет с машинкой.|The child is playing with the toy car.
P|dem|dein → deinem|Gehst du mit ___ Vater ins Kino?|deinem|deinen;dein;deiner|Ты идёшь в кино с папой?|Are you going to the cinema with your dad?
T|dem|mein → meinem|Ich helfe ___ Opa im Garten. (mein)|meinem||Я помогаю дедушке в саду.|I help my grandad in the garden.
P|dem|ein → einem|Ich schreibe mit ___ Kuli.|einem|einen;ein;einer|Я пишу ручкой.|I'm writing with a biro.
O|dem|der → dem|der Nachbar — ich — sprechen|Ich spreche mit dem Nachbarn.||Сосед — я — говорить. — Я говорю с соседом.|The neighbour — I — talk. — I'm talking to the neighbour.
P|dem|unser → unserem|Wir fahren mit ___ Auto.|unserem|unseren;unser;unserer|Мы едем на нашей машине.|We're going in our car.
P|einer|die → der|Ich arbeite mit ___ Kollegin.|der|die;dem;den|Я работаю с коллегой.|I work with the colleague.
P|einer|eine → einer|Er wohnt mit ___ Katze zusammen.|einer|eine;einem;einen|Он живёт с кошкой.|He lives with a cat.
T|einer|meine → meiner|Ich telefoniere mit ___ Mutter. (mein)|meiner||Я говорю по телефону с мамой.|I'm on the phone to my mother.
E|einer|die → der|Sie spricht mit die Lehrerin.|die|der|Она говорит с учительницей.|She's talking to the teacher.
P|einer|meine → meiner|Ich gehe mit ___ Schwester einkaufen.|meiner|meine;meinem;meinen|Я хожу за покупками с сестрой.|I'm going shopping with my sister.
T|einer|eine → einer|Wir essen mit ___ Freundin. (eine)|einer||Мы едим с подругой.|We're eating with a friend.
O|einer|die → der|die Ärztin — er — sprechen|Er spricht mit der Ärztin.||Врач (она) — он — говорить. — Он говорит с врачом.|The doctor — he — talk. — He's talking to the doctor.
E|einer|eine → einer|Ich trinke Tee mit eine Freundin.|eine|einer|Я пью чай с подругой.|I'm having tea with a friend.
P|einer|deine → deiner|Fährst du mit ___ Frau nach Polen?|deiner|deine;deinem;deinen|Ты едешь с женой в Польшу?|Are you going to Poland with your wife?
T|einer|die → der|Ich bezahle mit ___ Karte. (die)|der||Я плачу картой.|I'm paying by card.
O|einer|meine → meiner|meine Tochter — ich — spielen|Ich spiele mit meiner Tochter.||Дочь — я — играть. — Я играю с дочерью.|My daughter — I — play. — I'm playing with my daughter.
P|einer|unsere → unserer|Wir wohnen bei ___ Oma.|unserer|unsere;unserem;unseren|Мы живём у бабушки.|We're living with our grandma.
P|einer|die → der|Das Buch gehört ___ Lehrerin.|der|die;dem;den|Книга принадлежит учительнице.|The book belongs to the teacher.
P|Kindern|den + -n|Ich spiele mit den ___.|Kindern|Kinder;Kind;Kinds|Я играю с детьми.|I'm playing with the children.
P|Kindern|den + -n|Er geht mit ___ Freunden ins Kino.|seinen|seine;seinem;seiner|Он идёт в кино с друзьями.|He's going to the cinema with his friends.
T|Kindern|den + -n|Wir sprechen mit den ___. (die Nachbarn)|Nachbarn||Мы говорим с соседями.|We're talking to the neighbours.
E|Kindern|den + -n|Ich fahre mit den Freunde nach Hamburg.|Freunde|Freunden|Я еду с друзьями в Гамбург.|I'm going to Hamburg with my friends.
P|Kindern|den + -n|Die Lehrerin hilft ___ Schülern.|den|die;dem;der|Учительница помогает ученикам.|The teacher helps the pupils.
T|Kindern|den + -n|Er telefoniert mit seinen ___. (die Eltern)|Eltern||Он говорит по телефону с родителями.|He's on the phone to his parents.
O|Kindern|den + -n|die Kollegen — wir — essen|Wir essen mit den Kollegen.||Коллеги — мы — есть. — Мы обедаем с коллегами.|The colleagues — we — eat. — We're eating with the colleagues.
E|Kindern|den + -n|Ich gehe mit die Kindern in den Park.|die|den|Я иду с детьми в парк.|I'm going to the park with the children.
P|Kindern|den + -n|Wir sitzen mit unseren ___ am Tisch.|Gästen|Gäste;Gast;Gästes|Мы сидим за столом с гостями.|We're sitting at the table with our guests.
T|Kindern|den + -n|Sie spielt mit ihren ___. (die Freundinnen)|Freundinnen||Она играет с подругами.|She's playing with her friends.
O|Kindern|den + -n|meine Kinder — ich — kochen|Ich koche mit meinen Kindern.||Мои дети — я — готовить. — Я готовлю с детьми.|My children — I — cook. — I'm cooking with my children.
P|Kindern|den + -n|Das Spielzeug gehört den ___.|Kindern|Kinder;Kind;Kinds|Игрушки принадлежат детям.|The toys belong to the children.
P|Wem|Mit wem?|Mit ___ gehst du ins Kino?|wem|wen;wer;was|С кем ты идёшь в кино?|Who are you going to the cinema with?
P|Wem|Wem?|___ gehört das Handy?|Wem|Wen;Wer;Was|Чей это телефон?|Whose phone is this?
T|Wem|Mit wem?|Mit ___ sprichst du? — Mit meiner Lehrerin.|wem||С кем ты говоришь? — С учительницей.|Who are you talking to? — My teacher.
E|Wem|Mit wem?|Mit wen fährst du in den Urlaub?|wen|wem|С кем ты едешь в отпуск?|Who are you going on holiday with?
O|Wem|Mit wem?|Frage: wohnen — du — mit wem|Mit wem wohnst du?||Вопрос: жить — ты — с кем. — С кем ты живёшь?|Question: live — you — with whom. — Who do you live with?
P|Wem|Wem?|___ hilfst du? — Meinem Bruder.|Wem|Wen;Wer;Was|Кому ты помогаешь? — Брату.|Who are you helping? — My brother.
T|Wem|Wem?|___ gehört der Hund? — Dem Nachbarn.|Wem||Чья это собака? — Соседа.|Whose dog is it? — The neighbour's.
E|Wem|Wem?|Wer hilfst du? — Meiner Mutter.|Wer|Wem|Кому ты помогаешь? — Маме.|Who are you helping? — My mother.
O|Wem|Wem?|Frage: gehören — die Tasche — wem|Wem gehört die Tasche?||Вопрос: принадлежать — сумка — кому. — Чья это сумка?|Question: belong — the bag — to whom. — Whose bag is it?
P|Wem|Antwort|Mit wem spielst du? — Mit ___ Hund.|dem|den;der;das|С кем ты играешь? — С собакой.|Who are you playing with? — With the dog.
T|Wem|Mit wem?|Mit ___ arbeitest du zusammen? — Mit Frau Schulz.|wem||С кем ты работаешь? — С госпожой Шульц.|Who do you work with? — With Ms Schulz.
P|Wem|Antwort|Wem schenkst du die Blumen? — ___ Mutter.|Meiner|Meine;Meinem;Meinen|Кому ты даришь цветы? — Маме.|Who are you giving the flowers to? — My mother.
"""
TAB = lambda h: table(["", "Nominativ", "Dativ"], [["der", "der / ein / mein", "<b>dem</b> / <b>einem</b> / <b>meinem</b>"], ["das", "das / ein / mein", "<b>dem</b> / <b>einem</b> / <b>meinem</b>"], ["die", "die / eine / meine", "<b>der</b> / <b>einer</b> / <b>meiner</b>"], ["Plural", "die / meine Kinder", "<b>den</b> / <b>meinen</b> Kinder<b>n</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p>Dativ отвечает на вопрос <b>Wem?</b> (кому?) и стоит после mit, bei, zu, von и др. Артикли меняются: der/das → <b>dem</b>, die → <b>der</b>, множественное → <b>den</b> + <b>-n</b> у слова (кроме мн. ч. на -s: mit den Autos). Некоторые слова мужского рода получают -n и в единственном числе: mit dem Kollegen, mit dem Nachbarn. "
                "То же с ein / mein / dein: einem, einer, meinem, meiner.</p>" + TAB(None),
                ["Мужской и средний → <b>-m</b>: dem, einem, meinem.", "Женский → <b>-r</b>: der, einer, meiner.", "Много → <b>den</b> … <b>-n</b>: mit den Kinder<b>n</b>.", "Вопрос: <b>Wem?</b> / <b>Mit wem?</b>"],
                [("mit dem Bus", "на автобусе"), ("mit der Kollegin", "с коллегой"), ("mit einem Freund", "с другом"), ("mit den Kindern", "с детьми")],
                ["✗ mit <b>den</b> Hund → ✓ mit <b>dem</b> Hund", "✗ mit <b>die</b> Lehrerin → ✓ mit <b>der</b> Lehrerin", "✗ mit den <b>Freunde</b> → ✓ mit den <b>Freunden</b>", "✗ Mit <b>wen</b>? → ✓ Mit <b>wem</b>?"])
    if lang == "de":
        return ("<p>Der Dativ antwortet auf <b>Wem?</b> und steht nach mit, bei, zu, von … der/das → <b>dem</b>, die → <b>der</b>, Plural → <b>den</b> + <b>-n</b> (außer Plural auf -s: mit den Autos). Einige maskuline Nomen bekommen auch im Singular -n: mit dem Kollegen. Genauso: einem, einer, meinem, meiner.</p>" + TAB(None),
                ["Maskulin / Neutrum → <b>-m</b>.", "Feminin → <b>-r</b>.", "Plural → <b>den</b> … <b>-n</b>.", "<b>Wem?</b> / <b>Mit wem?</b>"],
                [("mit dem Bus", ""), ("mit der Kollegin", ""), ("mit einem Freund", ""), ("mit den Kindern", "")],
                ["✗ mit <b>den</b> Hund → ✓ mit <b>dem</b> Hund", "✗ mit <b>die</b> Lehrerin → ✓ mit <b>der</b> Lehrerin", "✗ mit den <b>Freunde</b> → ✓ mit den <b>Freunden</b>", "✗ Mit <b>wen</b>? → ✓ Mit <b>wem</b>?"])
    return ("<p>The dative answers <b>Wem?</b> (to whom?) and comes after mit, bei, zu, von and others. The articles change: der/das → <b>dem</b>, die → <b>der</b>, plural → <b>den</b> + <b>-n</b> on the noun (except plurals in -s: mit den Autos). Some masculine nouns add -n in the singular too: mit dem Kollegen, mit dem Nachbarn. "
            "Same with ein / mein / dein: einem, einer, meinem, meiner.</p>" + TAB(None),
            ["Masculine and neuter → <b>-m</b>: dem, einem, meinem.", "Feminine → <b>-r</b>: der, einer, meiner.", "Plural → <b>den</b> … <b>-n</b>: mit den Kinder<b>n</b>.", "The question: <b>Wem?</b> / <b>Mit wem?</b>"],
            [("mit dem Bus", "by bus"), ("mit der Kollegin", "with the colleague"), ("mit einem Freund", "with a friend"), ("mit den Kindern", "with the children")],
            ["✗ mit <b>den</b> Hund → ✓ mit <b>dem</b> Hund", "✗ mit <b>die</b> Lehrerin → ✓ mit <b>der</b> Lehrerin", "✗ mit den <b>Freunde</b> → ✓ mit den <b>Freunden</b>", "✗ Mit <b>wen</b>? → ✓ Mit <b>wem</b>?"])

RULE = rule(ELS, T, "mit dem Bus · mit der Kollegin", {l: B(l) for l in ("ru", "de", "en")})
