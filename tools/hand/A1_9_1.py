# A1.9.1 Wo? → Dativ: in, an, auf, über, unter …
from _lib import rule, note, table

ELS = {
 "in": note("<b>in</b> + Dativ: in dem = <b>im</b> (der/das), <b>in der</b> (die): im Park, in der Küche.", "<b>in</b> + Dativ: <b>im</b> Park, <b>in der</b> Küche.", "<b>in</b> + dative: in dem = <b>im</b> (der/das), <b>in der</b> (die): im Park, in der Küche."),
 "an": note("<b>an</b> (у, на вертикальном / у края) + Dativ: an dem = <b>am</b>, <b>an der</b>: am Fenster, an der Wand.", "<b>an</b> + Dativ: <b>am</b> Fenster, <b>an der</b> Wand.", "<b>an</b> (at, on a vertical surface / by an edge) + dative: an dem = <b>am</b>, <b>an der</b>: am Fenster, an der Wand."),
 "auf": note("<b>auf</b> (на горизонтальной поверхности) + Dativ: <b>auf dem</b> Tisch, <b>auf der</b> Straße.", "<b>auf</b> + Dativ: <b>auf dem</b> Tisch, <b>auf der</b> Straße.", "<b>auf</b> (on a horizontal surface) + dative: <b>auf dem</b> Tisch, <b>auf der</b> Straße."),
 "neben": note("<b>neben</b>, unter, über, vor, hinter, zwischen + Dativ: neben dem Bett, unter der Lampe.", "<b>neben</b>, unter, über, vor, hinter, zwischen + Dativ.", "<b>neben</b> (next to), unter, über, vor, hinter, zwischen + dative: neben dem Bett, unter der Lampe."),
}
T = """
P|in|in + Dativ|Die Kinder spielen ___ Park.|im|in der;in den;in das|Дети играют в парке.|The children are playing in the park.
P|in|in + Dativ|Mama ist ___ Küche.|in der|im;in die;in den|Мама на кухне.|Mum is in the kitchen.
T|in|in + Dativ|Ich wohne ___ Stadtzentrum. (in + das)|im||Я живу в центре города.|I live in the town centre.
E|in|in + Dativ|Das Buch liegt in die Tasche.|die|der|Книга лежит в сумке.|The book is in the bag.
P|in|in + Dativ|Wo ist die Milch? — ___ Kühlschrank.|Im|In der;In den;In die|Где молоко? — В холодильнике.|Where's the milk? — In the fridge.
T|in|in + Dativ|Wir sitzen ___ Café. (in + das)|im||Мы сидим в кафе.|We're sitting in the café.
O|in|in + Dativ|Wo? — der Garten — die Katze|Die Katze ist im Garten.|Im Garten ist die Katze.|Где? — сад — кошка. — Кошка в саду.|Where? — the garden — the cat. — The cat is in the garden.
E|in|in + Dativ|Ich arbeite in einen Supermarkt.|einen|einem|Я работаю в супермаркете.|I work in a supermarket.
P|in|in + Dativ|Er ist noch ___ Schule.|in der|im;in die;in den|Он ещё в школе.|He's still at school.
T|in|in + Dativ|Die Jacke hängt ___ Schrank. (in + der Schrank)|im||Куртка висит в шкафу.|The jacket is hanging in the wardrobe.
P|in|in + Dativ|Wir wohnen ___ Lüneburg.|in|im;in der;in den|Мы живём в Люнебурге.|We live in Lüneburg.
O|in|in + Dativ|Wo? — die Stadt — wir — sein|Wir sind in der Stadt.|In der Stadt sind wir.|Где? — город — мы — быть. — Мы в городе.|Where? — the town — we — be. — We're in town.
P|in|in + Dativ|Das Geld ist ___ Portemonnaie.|im|in der;in das;in den|Деньги в кошельке.|The money is in the purse.
P|an|an + Dativ|Das Bild hängt ___ Wand.|an der|am;an die;an den|Картина висит на стене.|The picture is hanging on the wall.
P|an|an + Dativ|Ich sitze ___ Fenster.|am|an der;an den;an das|Я сижу у окна.|I'm sitting by the window.
T|an|an + Dativ|Wir treffen uns ___ Bahnhof. (an + der Bahnhof)|am||Встретимся у вокзала.|Let's meet at the station.
E|an|an + Dativ|Der Spiegel hängt an die Tür.|die|der|Зеркало висит на двери.|The mirror is hanging on the door.
P|an|an + Dativ|Im Sommer sind wir oft ___ Meer.|am|an der;an das;in der|Летом мы часто на море.|In summer we're often at the seaside.
O|an|an + Dativ|Wo? — die Haltestelle — er — warten|Er wartet an der Haltestelle.|An der Haltestelle wartet er.|Где? — остановка — он — ждать. — Он ждёт на остановке.|Where? — the bus stop — he — wait. — He's waiting at the bus stop.
T|an|an + Dativ|Der Kalender hängt ___ Wand. (an + die Wand)|an der||Календарь висит на стене.|The calendar is hanging on the wall.
E|an|an + Dativ|Wir sitzen an den Tisch und essen.|den|dem|Мы сидим за столом и едим.|We're sitting at the table eating.
P|an|an + Dativ|Das Café ist direkt ___ Fluss.|am|an der;an den;auf dem|Кафе прямо у реки.|The café is right by the river.
T|an|an + Dativ|Wir machen Urlaub ___ Bodensee. (an + der Bodensee)|am||Мы отдыхаем на Боденском озере.|We're holidaying at Lake Constance.
O|an|an + Dativ|Wo? — der Computer — ich — sitzen|Ich sitze am Computer.|Am Computer sitze ich.|Где? — компьютер — я — сидеть. — Я сижу за компьютером.|Where? — the computer — I — sit. — I'm sitting at the computer.
P|an|an + Dativ|Ein Zettel klebt ___ Tür.|an der|am;an die;an den|На двери приклеена записка.|There's a note stuck on the door.
P|auf|auf + Dativ|Das Handy liegt ___ Tisch.|auf dem|auf den;auf der;im|Телефон лежит на столе.|The phone is on the table.
P|auf|auf + Dativ|Die Katze schläft ___ Sofa.|auf dem|auf das;auf der;auf den|Кошка спит на диване.|The cat is sleeping on the sofa.
T|auf|auf + Dativ|Die Kinder spielen ___ Straße. (die)|auf der||Дети играют на улице.|The children are playing in the street.
E|auf|auf + Dativ|Die Teller stehen auf den Tisch.|den|dem|Тарелки стоят на столе.|The plates are on the table.
P|auf|auf + Dativ|Wir kaufen Obst ___ Markt.|auf dem|auf den;auf der;im|Мы покупаем фрукты на рынке.|We buy fruit at the market.
O|auf|auf + Dativ|Wo? — der Boden — die Tasche — liegen|Die Tasche liegt auf dem Boden.|Auf dem Boden liegt die Tasche.|Где? — пол — сумка — лежать. — Сумка лежит на полу.|Where? — the floor — the bag — lie. — The bag is on the floor.
T|auf|auf + Dativ|Das Buch liegt ___ Bett. (das)|auf dem||Книга лежит на кровати.|The book is on the bed.
E|auf|auf + Dativ|Viele Leute stehen auf die Straße.|die|der|Много людей стоит на улице.|Lots of people are standing in the street.
P|auf|auf + Dativ|Die Vase steht ___ Kommode.|auf der|auf die;auf dem;an die|Ваза стоит на комоде.|The vase is on the chest of drawers.
T|auf|auf + Dativ|Ich bin ___ Post. (die)|auf der|in der|Я на почте.|I'm at the post office.
O|auf|auf + Dativ|Wo? — der Balkon — wir — frühstücken|Wir frühstücken auf dem Balkon.|Auf dem Balkon frühstücken wir.|Где? — балкон — мы — завтракать. — Мы завтракаем на балконе.|Where? — the balcony — we — have breakfast. — We have breakfast on the balcony.
P|auf|auf + Dativ|Mein Auto steht ___ Parkplatz.|auf dem|auf den;auf der;im|Моя машина стоит на парковке.|My car is in the car park.
P|neben|neben + Dativ|Das Café ist neben ___ Bank.|der|die;dem;den|Кафе рядом с банком.|The café is next to the bank.
P|neben|unter + Dativ|Der Hund liegt unter ___ Tisch.|dem|den;der;das|Собака лежит под столом.|The dog is lying under the table.
T|neben|über + Dativ|Das Regal hängt über ___ Schreibtisch. (der)|dem||Полка висит над письменным столом.|The shelf hangs above the desk.
E|neben|vor + Dativ|Das Auto steht vor das Haus.|das|dem|Машина стоит перед домом.|The car is in front of the house.
P|neben|hinter + Dativ|Der Spielplatz ist hinter ___ Rathaus.|dem|das;den;der|Детская площадка за ратушей.|The playground is behind the town hall.
T|neben|neben + Dativ|Ich wohne neben ___ Supermarkt. (der)|dem||Я живу рядом с супермаркетом.|I live next to the supermarket.
O|neben|zwischen + Dativ|Wo? — die Apotheke — die Bäckerei und die Post|Die Apotheke ist zwischen der Bäckerei und der Post.|Zwischen der Bäckerei und der Post ist die Apotheke.|Где? — аптека — пекарня и почта. — Аптека между пекарней и почтой.|Where? — the chemist — the bakery and the post office. — The chemist is between the bakery and the post office.
E|neben|unter + Dativ|Die Schuhe stehen unter die Bank.|die|der|Туфли стоят под скамейкой.|The shoes are under the bench.
P|neben|vor + Dativ|Wir warten vor ___ Kino.|dem|das;den;der|Мы ждём перед кинотеатром.|We're waiting in front of the cinema.
T|neben|hinter + Dativ|Die Bushaltestelle ist hinter ___ Kirche. (die)|der||Остановка за церковью.|The bus stop is behind the church.
O|neben|neben + Dativ|Wo? — das Bett — der Schrank — stehen|Der Schrank steht neben dem Bett.|Neben dem Bett steht der Schrank.|Где? — кровать — шкаф — стоять. — Шкаф стоит рядом с кроватью.|Where? — the bed — the wardrobe — stand. — The wardrobe is next to the bed.
P|neben|über + Dativ|Wir wohnen über ___ Bäckerei.|der|die;dem;den|Мы живём над пекарней.|We live above the bakery.
P|neben|Wo?|___ ist mein Handy? — Unter dem Kissen.|Wo|Wohin;Woher;Wann|Где мой телефон? — Под подушкой.|Where's my phone? — Under the pillow.
T|neben|zwischen + Dativ|Das Kind sitzt zwischen ___ Eltern. (die, Plural)|den||Ребёнок сидит между родителями.|The child is sitting between the parents.
"""
TAB = lambda h: table(["Wo? + Dativ", "der / das", "die"], [["in", "<b>im</b> Park", "<b>in der</b> Küche"], ["an", "<b>am</b> Fenster", "<b>an der</b> Wand"], ["auf", "<b>auf dem</b> Tisch", "<b>auf der</b> Straße"], ["neben, unter, über, vor, hinter, zwischen", "neben <b>dem</b> Bett", "unter <b>der</b> Lampe"]])
def B(lang):
    if lang == "ru":
        return ("<p>Вопрос <b>Wo?</b> (где?) — место, без движения. После in, an, auf, neben, unter, über, vor, hinter, zwischen тогда идёт <b>Dativ</b>: der/das → <b>dem</b>, die → <b>der</b>, мн. ч. → den. "
                "Слияния: in dem = <b>im</b>, an dem = <b>am</b>.</p>" + TAB(None) + "<p>in — внутри · an — у, на стене · auf — на поверхности · neben — рядом · unter — под · über — над · vor — перед · hinter — за · zwischen — между</p>",
                ["Wo? (где?) → Dativ: dem / der.", "in + dem → <b>im</b>, an + dem → <b>am</b>.", "auf — сверху на столе, an — на стене / у окна.", "Куда? (Wohin?) — это другое правило (Akkusativ, A2)."],
                [("Die Kinder spielen im Park.", "Дети играют в парке."), ("Das Bild hängt an der Wand.", "Картина висит на стене."), ("Das Handy liegt auf dem Tisch.", "Телефон лежит на столе."), ("Das Café ist neben der Bank.", "Кафе рядом с банком.")],
                ["✗ in <b>die</b> Tasche (где?) → ✓ in <b>der</b> Tasche", "✗ auf <b>den</b> Tisch (лежит) → ✓ auf <b>dem</b> Tisch", "✗ vor <b>das</b> Haus (стоит) → ✓ vor <b>dem</b> Haus", "✗ in <b>dem</b> Park → ✓ <b>im</b> Park"])
    if lang == "de":
        return ("<p>Frage <b>Wo?</b> (Ort, keine Bewegung) → in, an, auf, neben, unter, über, vor, hinter, zwischen + <b>Dativ</b>: dem / der / den. Kurzformen: <b>im</b>, <b>am</b>.</p>" + TAB(None),
                ["Wo? → Dativ.", "in dem → <b>im</b>, an dem → <b>am</b>.", "auf = oben drauf, an = an der Wand / am Fenster.", "Wohin? → Akkusativ (A2)."],
                [("Die Kinder spielen im Park.", ""), ("Das Bild hängt an der Wand.", ""), ("Das Handy liegt auf dem Tisch.", ""), ("Das Café ist neben der Bank.", "")],
                ["✗ in <b>die</b> Tasche (Wo?) → ✓ in <b>der</b> Tasche", "✗ auf <b>den</b> Tisch (liegt) → ✓ auf <b>dem</b> Tisch", "✗ vor <b>das</b> Haus (steht) → ✓ vor <b>dem</b> Haus", "✗ in <b>dem</b> Park → ✓ <b>im</b> Park"])
    return ("<p>The question <b>Wo?</b> (where?) is about a place, with no movement. Then in, an, auf, neben, unter, über, vor, hinter, zwischen take the <b>dative</b>: der/das → <b>dem</b>, die → <b>der</b>, plural → den. "
            "Contractions: in dem = <b>im</b>, an dem = <b>am</b>.</p>" + TAB(None) + "<p>in — inside · an — at, on a wall · auf — on top of · neben — next to · unter — under · über — above · vor — in front of · hinter — behind · zwischen — between</p>",
            ["Wo? (where?) → dative: dem / der.", "in + dem → <b>im</b>, an + dem → <b>am</b>.", "auf — on top of the table, an — on the wall / by the window.", "Wohin? (where to?) is a different rule (accusative, A2)."],
            [("Die Kinder spielen im Park.", "The children are playing in the park."), ("Das Bild hängt an der Wand.", "The picture is hanging on the wall."), ("Das Handy liegt auf dem Tisch.", "The phone is on the table."), ("Das Café ist neben der Bank.", "The café is next to the bank.")],
            ["✗ in <b>die</b> Tasche (where?) → ✓ in <b>der</b> Tasche", "✗ auf <b>den</b> Tisch (is lying) → ✓ auf <b>dem</b> Tisch", "✗ vor <b>das</b> Haus (is standing) → ✓ vor <b>dem</b> Haus", "✗ in <b>dem</b> Park → ✓ <b>im</b> Park"])

RULE = rule(ELS, T, "Das Café ist neben der Bank.", {l: B(l) for l in ("ru", "de", "en")})
