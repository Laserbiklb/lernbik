# A1.13.1 für, um, durch (+ ohne, gegen)
from _lib import rule, note, table

ELS = {
 "für": note("«Для кого/чего» → <b>für</b> + Akkusativ: für den Sohn, für dich.", "Für wen? → <b>für</b> + Akkusativ: für den Sohn, für dich.", "\"For\" someone/something → <b>für</b> + accusative: für den Sohn, für dich."),
 "um": note("«Вокруг» → <b>um</b> + Akkusativ: um den See, um die Ecke.", "Rundherum → <b>um</b> + Akkusativ: um den See, um die Ecke.", "\"Around\" → <b>um</b> + accusative: um den See, um die Ecke."),
 "durch": note("«Через, сквозь» → <b>durch</b> + Akkusativ: durch den Park, durch die Stadt.", "Von einer Seite zur anderen → <b>durch</b> + Akkusativ: durch den Park.", "\"Through\" → <b>durch</b> + accusative: durch den Park, durch die Stadt."),
 "ohne": note("«Без» → <b>ohne</b> + Akkusativ, часто без артикля: ohne Zucker, ohne meinen Mann.", "<b>ohne</b> + Akkusativ, oft ohne Artikel: ohne Zucker, ohne meinen Mann.", "\"Without\" → <b>ohne</b> + accusative, often no article: ohne Zucker, ohne meinen Mann."),
 "gegen": note("«Против» или «около» (о времени) → <b>gegen</b> + Akkusativ: gegen den Baum, gegen 8 Uhr.", "<b>gegen</b> + Akkusativ: gegen den Baum, gegen 8 Uhr (ungefähr).", "\"Against\" or \"around\" (time) → <b>gegen</b> + accusative: gegen den Baum, gegen 8 Uhr."),
}
T = """
P|für|für + Akk|Das Geschenk ist für ___ Vater.|meinen|meinem;mein;meiner|Подарок для моего папы.|The present is for my father.
P|für|für + Akk|Ich kaufe Blumen für ___ Mutter.|meine|meiner;meinen;meinem|Я покупаю цветы для мамы.|I'm buying flowers for my mother.
T|für|für + Akk|Ist der Kaffee für ___? (du)|dich||Кофе для тебя?|Is the coffee for you?
E|für|für + Akk|Das Buch ist für dem Lehrer.|dem|den|Книга для учителя.|The book is for the teacher.
P|für|für + Akk|Hast du Zeit für ___?|mich|mir;ich;mein|У тебя есть время для меня?|Do you have time for me?
T|für|für + Akk|Wir suchen eine Wohnung für ___ Familie. (unser)|unsere||Мы ищем квартиру для нашей семьи.|We're looking for a flat for our family.
P|für|für + Akk|Danke für ___ Hilfe!|die|der;dem;den|Спасибо за помощь!|Thanks for the help!
O|für|für + Akk|Ein Brief — der Chef|Der Brief ist für den Chef.||Письмо — шеф. — Письмо для шефа.|A letter — the boss. — The letter is for the boss.
P|für|für + Akk|Der Saft ist für ___ Kind.|das|dem;den;der|Сок для ребёнка.|The juice is for the child.
E|für|für + Akk|Ich habe ein Geschenk für dir.|dir|dich|У меня есть подарок для тебя.|I have a present for you.
T|für|für + Akk|Für ___ ist die Torte? — Für Anna. (wer)|wen||Для кого торт? — Для Анны.|Who is the cake for? — For Anna.
P|für|für + Akk|Die Karten sind für ___.|uns|wir;unser;unsere|Билеты для нас.|The tickets are for us.
P|um|um + Akk|Wir laufen um ___ See.|den|dem;der;die|Мы бегаем вокруг озера.|We run around the lake.
P|um|um + Akk|Die Bäckerei ist gleich um ___ Ecke.|die|der;den;dem|Пекарня сразу за углом.|The bakery is just around the corner.
T|um|um + Akk|Die Kinder sitzen um ___ Tisch. (der)|den||Дети сидят вокруг стола.|The children sit around the table.
E|um|um + Akk|Wir gehen um dem Marktplatz.|dem|den|Мы обходим вокруг рыночной площади.|We walk around the market square.
P|um|um + Akk|Der Hund läuft um ___ Haus.|das|dem;den;der|Собака бегает вокруг дома.|The dog runs around the house.
O|um|um + Akk|Spaziergang — die Kirche — rundherum|Wir gehen um die Kirche.||Прогулка — церковь — вокруг. — Мы идём вокруг церкви.|A walk — the church — all the way round. — We walk around the church.
P|um|um + Akk|Fahren Sie einmal um ___ Kreisel und dann rechts.|den|dem;der;das|Объедьте круг и потом направо.|Drive round the roundabout and then turn right.
P|um|um + Akk|Biegen Sie ___ die Ecke.|um|durch;für;ohne|Сверните за угол.|Turn round the corner.
P|um|um + Akk|Um ___ Stadt gibt es viel Wald.|die|der;den;dem|Вокруг города много леса.|There's a lot of forest around the town.
E|um|um + Akk|Die Gäste stehen um der Grill.|der|den|Гости стоят вокруг гриля.|The guests stand around the barbecue.
O|um|um + Akk|Joggen — der Park — rundherum|Ich jogge um den Park.||Бег — парк — вокруг. — Я бегаю вокруг парка.|Jogging — the park — all the way round. — I jog around the park.
P|um|um|Wir fahren mit dem Rad ___ den Teich.|um|für;ohne;mit|Мы едем на велосипеде вокруг пруда.|We cycle around the pond.
P|durch|durch + Akk|Wir gehen durch ___ Park.|den|dem;der;das|Мы идём через парк.|We walk through the park.
P|durch|durch + Akk|Der Bus fährt durch ___ Stadt.|die|der;den;dem|Автобус едет через город.|The bus goes through the town.
T|durch|durch + Akk|Er kommt durch ___ Tür. (die)|die||Он входит через дверь.|He comes through the door.
E|durch|durch + Akk|Wir fahren durch dem Tunnel.|dem|den|Мы едем через туннель.|We drive through the tunnel.
P|durch|durch + Akk|Die Katze springt durch ___ Fenster.|das|dem;den;der|Кошка прыгает через окно.|The cat jumps through the window.
O|durch|durch + Akk|Weg — der Wald — von einer Seite zur anderen|Wir gehen durch den Wald.||Путь — лес — с одной стороны на другую. — Мы идём через лес.|The way — the forest — from one side to the other. — We walk through the forest.
P|durch|durch|Der Fluss fließt ___ die Stadt.|durch|mit;für;ohne|Река течёт через город.|The river flows through the town.
T|durch|durch + Akk|Ich gehe schnell durch ___ Regen. (der)|den||Я быстро иду сквозь дождь.|I walk quickly through the rain.
E|durch|durch + Akk|Der Zug fährt durch der Bahnhof.|der|den|Поезд проезжает через вокзал.|The train goes through the station.
P|durch|durch + Akk|Wir machen eine Tour durch ___ Altstadt.|die|der;den;dem|Мы устраиваем экскурсию по старому городу.|We're doing a tour through the old town.
O|durch|durch + Akk|Der Weg zum Bahnhof — die Fußgängerzone|Geh durch die Fußgängerzone.||Дорога к вокзалу — пешеходная зона. — Иди через пешеходную зону.|The way to the station — the pedestrian zone. — Go through the pedestrian zone.
P|durch|durch|Die Sonne scheint ___ das Fenster.|durch|für;ohne;mit|Солнце светит сквозь окно.|The sun shines through the window.
T|ohne|ohne + Akk|Ohne ___ Kaffee bin ich morgens müde. (mein, der Kaffee)|meinen||Без моего кофе я по утрам сонный.|Without my coffee I'm tired in the mornings.
P|ohne|ohne + Akk|Er fährt ohne ___ Frau in den Urlaub.|seine|seiner;seinen;seinem|Он едет в отпуск без жены.|He's going on holiday without his wife.
T|ohne|ohne + Akk|Ich gehe nicht ohne ___. (du)|dich||Я не пойду без тебя.|I'm not going without you.
E|ohne|ohne + Akk|Wir fahren ohne unserem Sohn.|unserem|unseren|Мы едем без нашего сына.|We're going without our son.
O|ohne|ohne|Pizza — keine Zwiebeln|Eine Pizza ohne Zwiebeln, bitte.|Bitte eine Pizza ohne Zwiebeln.|Пицца — без лука. — Пиццу без лука, пожалуйста.|Pizza — no onions. — A pizza without onions, please.
P|ohne|ohne|Geh nicht ___ Jacke raus, es ist kalt!|ohne|für;um;durch|Не выходи без куртки, холодно!|Don't go out without a jacket, it's cold!
T|ohne|ohne + Akk|Ohne ___ Brille sehe ich nichts. (mein)|meine||Без очков я ничего не вижу.|I can't see anything without my glasses.
P|gegen|gegen + Akk|Das Auto fährt gegen ___ Baum.|einen|einem;ein;einer|Машина врезается в дерево.|The car crashes into a tree.
P|gegen|gegen + Akk|Der Regen klopft ___ das Fenster.|gegen|für;ohne;durch|Дождь стучит в окно.|The rain beats against the window.
T|gegen|gegen + Akk|Hast du etwas gegen ___? (ich)|mich||Ты имеешь что-то против меня?|Have you got something against me?
E|gegen|gegen + Akk|Unser Team spielt heute gegen dem Sportverein Lüneburg.|dem|den|Наша команда сегодня играет против спортклуба Люнебурга.|Our team is playing against the Lüneburg sports club today.
O|gegen|gegen + Akk|Medikament — der Husten|Das ist ein Mittel gegen den Husten.||Лекарство — кашель. — Это средство от кашля.|Medicine — cough. — This is a remedy for coughs.
P|gegen|gegen + Akk|Ich bin nicht gegen ___ Plan.|deinen|deinem;dein;deiner|Я не против твоего плана.|I'm not against your plan.
P|gegen|gegen (Zeit)|Wir treffen uns ___ 18 Uhr, so ungefähr.|gegen|für;durch;ohne|Встретимся около 18 часов.|Let's meet at around 6 pm.
"""
TAB = lambda h: table(h[:2], [["für", "Das ist <b>für den</b> Chef. · <b>für dich</b>"], ["um", "Wir laufen <b>um den</b> See."], ["durch", "Wir gehen <b>durch den</b> Park."], ["ohne", "Kaffee <b>ohne</b> Zucker · <b>ohne meinen</b> Mann"], ["gegen", "<b>gegen den</b> Baum · <b>gegen</b> 8 Uhr"]])
AKK = '<p style="margin-top:6px">der → <b>den</b>/<b>einen</b>/<b>meinen</b> · die → die · das → das · ich → <b>mich</b>, du → <b>dich</b>, wir → <b>uns</b></p>'
def B(lang):
    t = {"ru": ["Предлог", "Пример"], "de": ["Präposition", "Beispiel"], "en": ["Preposition", "Example"]}[lang]
    if lang == "ru":
        return ("<p>После <b>für</b> (для), <b>um</b> (вокруг), <b>durch</b> (через), <b>ohne</b> (без), <b>gegen</b> (против, около) всегда идёт <b>Akkusativ</b>. "
                "На практике меняется только мужской род: der → <b>den</b>. Местоимения: mich, dich, uns …</p>" + TAB(t) + AKK,
                ["Видишь für / um / durch / ohne / gegen → ставь Akkusativ.", "der-слово → <b>den</b> (einen, meinen, keinen). die и das не меняются.",
                 "für <b>dich</b>, а не für dir. ohne <b>mich</b>, а не ohne mir.", "Не путай: <b>um</b> 8 Uhr = ровно в 8, <b>gegen</b> 8 Uhr = около 8."],
                [("Das Geschenk ist für dich.", "Подарок для тебя."), ("Wir gehen durch den Park.", "Мы идём через парк."), ("Wir laufen um den See.", "Мы бегаем вокруг озера."), ("Kaffee ohne Zucker, bitte.", "Кофе без сахара, пожалуйста.")],
                ["✗ durch <b>dem</b> Park → ✓ durch <b>den</b> Park", "✗ für <b>dir</b> → ✓ für <b>dich</b>", "✗ ohne <b>meinem</b> Mann → ✓ ohne <b>meinen</b> Mann", "✗ um <b>der</b> Tisch → ✓ um <b>den</b> Tisch"])
    if lang == "de":
        return ("<p>Nach <b>für</b>, <b>um</b>, <b>durch</b>, <b>ohne</b>, <b>gegen</b> steht immer der <b>Akkusativ</b>. "
                "Sichtbar ist das vor allem bei maskulinen Nomen: der → <b>den</b>. Pronomen: mich, dich, uns …</p>" + TAB(t) + AKK,
                ["für / um / durch / ohne / gegen → Akkusativ.", "der-Wort → <b>den</b> (einen, meinen, keinen). die und das bleiben.",
                 "für <b>dich</b>, nicht für dir.", "<b>um</b> 8 Uhr = genau, <b>gegen</b> 8 Uhr = ungefähr."],
                [("Das Geschenk ist für dich.", ""), ("Wir gehen durch den Park.", ""), ("Wir laufen um den See.", ""), ("Kaffee ohne Zucker, bitte.", "")],
                ["✗ durch <b>dem</b> Park → ✓ durch <b>den</b> Park", "✗ für <b>dir</b> → ✓ für <b>dich</b>", "✗ ohne <b>meinem</b> Mann → ✓ ohne <b>meinen</b> Mann", "✗ um <b>der</b> Tisch → ✓ um <b>den</b> Tisch"])
    return ("<p><b>für</b> (for), <b>um</b> (around), <b>durch</b> (through), <b>ohne</b> (without), <b>gegen</b> (against, around + time) are always followed by the <b>accusative</b>. "
            "You mainly see it with masculine nouns: der → <b>den</b>. Pronouns: mich, dich, uns …</p>" + TAB(t) + AKK,
            ["See für / um / durch / ohne / gegen → use the accusative.", "der-word → <b>den</b> (einen, meinen, keinen). die and das stay the same.",
             "für <b>dich</b>, not für dir.", "<b>um</b> 8 Uhr = at exactly 8, <b>gegen</b> 8 Uhr = around 8."],
            [("Das Geschenk ist für dich.", "The present is for you."), ("Wir gehen durch den Park.", "We walk through the park."), ("Wir laufen um den See.", "We run around the lake."), ("Kaffee ohne Zucker, bitte.", "Coffee without sugar, please.")],
            ["✗ durch <b>dem</b> Park → ✓ durch <b>den</b> Park", "✗ für <b>dir</b> → ✓ für <b>dich</b>", "✗ ohne <b>meinem</b> Mann → ✓ ohne <b>meinen</b> Mann", "✗ um <b>der</b> Tisch → ✓ um <b>den</b> Tisch"])

RULE = rule(ELS, T, "durch den Park · um den See", {l: B(l) for l in ("ru", "de", "en")})
