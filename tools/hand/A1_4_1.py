# A1.4.1 Reihenfolge: zuerst, dann, danach
from _lib import rule, note, table

ELS = {
 "zuerst": note("Сначала → <b>zuerst</b> + глагол + подлежащее: <b>Zuerst</b> frühstücke ich.", "Am Anfang → <b>zuerst</b> + Verb + Subjekt.", "First → <b>zuerst</b> + verb + subject: <b>Zuerst</b> frühstücke ich."),
 "dann": note("Потом → <b>dann</b> + глагол + подлежащее: <b>Dann</b> gehe ich zur Arbeit.", "Als Nächstes → <b>dann</b> + Verb + Subjekt.", "Then → <b>dann</b> + verb + subject: <b>Dann</b> gehe ich zur Arbeit."),
 "danach": note("После этого → <b>danach</b> + глагол + подлежащее: <b>Danach</b> kaufe ich ein.", "Später → <b>danach</b> + Verb + Subjekt.", "After that → <b>danach</b> + verb + subject: <b>Danach</b> kaufe ich ein."),
 "Schluss": note("В конце → <b>zum Schluss</b> / am Ende + глагол + подлежащее: Zum <b>Schluss</b> sehe ich fern.", "Am Ende → zum <b>Schluss</b> + Verb + Subjekt.", "Finally → <b>zum Schluss</b> / am Ende + verb + subject: Zum <b>Schluss</b> sehe ich fern."),
}
T = """
P|zuerst|zuerst + Verb|Zuerst ___ ich.|frühstücke|ich frühstücke;frühstückt;frühstücken|Сначала я завтракаю.|First I have breakfast.
P|zuerst|zuerst + Verb|___ dusche ich, dann ziehe ich mich an.|Zuerst|Zuerst ich;Zuerste;Erste|Сначала я принимаю душ, потом одеваюсь.|First I shower, then I get dressed.
O|zuerst|zuerst + Verb|zuerst — wir — Kaffee — trinken|Zuerst trinken wir Kaffee.|Wir trinken zuerst Kaffee.|Сначала — мы — кофе — пить. — Сначала мы пьём кофе.|First — we — coffee — drink. — First we have a coffee.
T|zuerst|zuerst + Verb|Zuerst ___ er die Zähne. (putzen)|putzt||Сначала он чистит зубы.|First he brushes his teeth.
E|zuerst|zuerst + Verb|Zuerst machst ich die Hausaufgaben.|machst|mache|Сначала я делаю домашнее задание.|First I do my homework.
P|zuerst|zuerst + Verb|Zuerst ___ wir die Wohnung.|putzen|wir putzen;putzt;putze|Сначала мы убираем квартиру.|First we clean the flat.
O|zuerst|zuerst + Verb|zuerst — die Kinder — Hände — waschen|Zuerst waschen die Kinder die Hände.|Die Kinder waschen zuerst die Hände.|Сначала — дети — руки — мыть. — Сначала дети моют руки.|First — the children — hands — wash. — First the children wash their hands.
T|zuerst|zuerst + Verb|Zuerst ___ ich um sieben auf. (stehen)|stehe||Сначала я встаю в семь.|First I get up at seven.
P|zuerst|zuerst + Verb|Zuerst ___ du die Zwiebeln.|schneidest|du schneidest;schneidet;schneide|Сначала ты режешь лук.|First you chop the onions.
E|zuerst|zuerst + Verb|Zuerst lesen er die Zeitung.|lesen|liest|Сначала он читает газету.|First he reads the newspaper.
O|zuerst|zuerst + Verb|zuerst — ich — meine Mutter — anrufen|Zuerst rufe ich meine Mutter an.|Ich rufe zuerst meine Mutter an.|Сначала — я — маме — позвонить. — Сначала я звоню маме.|First — I — my mother — call. — First I call my mother.
P|zuerst|zuerst + Verb|Zuerst ___ Sie das Formular aus.|füllen|Sie füllen;füllt;fülle|Сначала заполните анкету.|First you fill in the form.
T|zuerst|zuerst + Verb|___ koche ich das Wasser, dann mache ich Tee.|Zuerst|Erst;Zunächst|Сначала я кипячу воду, потом завариваю чай.|First I boil the water, then I make tea.
P|dann|dann + Verb|Dann ___ ich zur Arbeit.|fahre|ich fahre;fährt;fahren|Потом я еду на работу.|Then I go to work.
P|dann|dann + Verb|Zuerst esse ich, ___ trinke ich Kaffee.|dann|denn;nach;dann ich|Сначала я ем, потом пью кофе.|First I eat, then I drink coffee.
T|dann|dann + Verb|Dann ___ wir in den Park. (gehen)|gehen||Потом мы идём в парк.|Then we go to the park.
E|dann|dann + Verb|Dann geht ich nach Hause.|geht|gehe|Потом я иду домой.|Then I go home.
O|dann|dann + Verb|dann — ich — die E-Mails — lesen|Dann lese ich die E-Mails.|Ich lese dann die E-Mails.|Потом — я — письма — читать. — Потом я читаю письма.|Then — I — the emails — read. — Then I read my emails.
P|dann|dann + Verb|Dann ___ Anna die Kinder ab.|holt|Anna holt;abholt;holen|Потом Анна забирает детей.|Then Anna picks up the children.
T|dann|dann + Verb|Dann ___ ihr die Tür zu. (machen)|macht||Потом вы закрываете дверь.|Then you (all) close the door.
O|dann|dann + Verb|dann — wir — zu Mittag — essen|Dann essen wir zu Mittag.|Wir essen dann zu Mittag.|Потом — мы — обед — есть. — Потом мы обедаем.|Then — we — lunch — eat. — Then we have lunch.
E|dann|dann + Verb|Dann fährst er mit dem Bus.|fährst|fährt|Потом он едет на автобусе.|Then he takes the bus.
P|dann|dann + Verb|Dann ___ ihr links ab.|biegt|ihr biegt;biegst;biegen ihr|Потом вы поворачиваете налево.|Then you (all) turn left.
T|dann|dann + Verb|Dann ___ ich die Kartoffeln. (kochen)|koche||Потом я варю картошку.|Then I boil the potatoes.
O|dann|dann + Verb|dann — der Bus — kommen|Dann kommt der Bus.|Der Bus kommt dann.|Потом — автобус — приходить. — Потом приходит автобус.|Then — the bus — come. — Then the bus comes.
P|dann|dann + Verb|Dann ___ du die Butter in die Pfanne.|gibst|du gibst;gibt;geben|Потом кладёшь масло на сковородку.|Then you put the butter in the pan.
P|danach|danach + Verb|Danach ___ ich ein.|kaufe|ich kaufe;kauft;kaufen|После этого я иду за покупками.|After that I go shopping.
P|danach|danach + Verb|Ich arbeite bis vier. ___ gehe ich ins Fitnessstudio.|Danach|Zuerst;Nach;Danach ich|Я работаю до четырёх. После этого иду в спортзал.|I work until four. After that I go to the gym.
T|danach|danach + Verb|Danach ___ wir einen Film. (sehen)|sehen||После этого мы смотрим фильм.|After that we watch a film.
E|danach|danach + Verb|Danach trinkst wir Tee.|trinkst|trinken|После этого мы пьём чай.|After that we drink tea.
O|danach|danach + Verb|danach — ich — spazieren — gehen|Danach gehe ich spazieren.|Ich gehe danach spazieren.|После этого — я — гулять — идти. — После этого я иду гулять.|After that — I — for a walk — go. — After that I go for a walk.
P|danach|danach + Verb|Danach ___ Lena ihre Freundin.|besucht|Lena besucht;besuchen;besuchst|После этого Лена навещает подругу.|After that Lena visits her friend.
T|danach|danach + Verb|Danach ___ du ins Bett. (gehen)|gehst||После этого ты ложишься спать.|After that you go to bed.
O|danach|danach + Verb|danach — die Familie — zusammen — essen|Danach isst die Familie zusammen.|Die Familie isst danach zusammen.|После этого — семья — вместе — есть. — После этого семья ест вместе.|After that — the family — together — eat. — After that the family eats together.
E|danach|danach + Verb|Danach räumen er die Küche auf.|räumen|räumt|После этого он убирает кухню.|After that he tidies the kitchen.
P|danach|danach + Verb|Danach ___ wir Hausaufgaben.|machen|wir machen;macht;machst|После этого мы делаем уроки.|After that we do homework.
T|danach|danach + Verb|Wir essen. ___ spielen wir Karten.|Danach|Dann;Anschließend;Später|Мы едим. После этого играем в карты.|We eat. After that we play cards.
O|danach|danach + Verb|danach — ich — die Wäsche — waschen|Danach wasche ich die Wäsche.|Ich wasche danach die Wäsche.|После этого — я — бельё — стирать. — После этого я стираю бельё.|After that — I — the laundry — wash. — After that I do the laundry.
P|danach|danach + Verb|Danach ___ er mit dem Hund raus.|geht|er geht;gehen;gehst|После этого он выходит с собакой.|After that he takes the dog out.
P|Schluss|zum Schluss + Verb|Zum Schluss ___ ich fern.|sehe|ich sehe;sieht;sehen|В конце я смотрю телевизор.|Finally I watch TV.
P|Schluss|zum Schluss + Verb|Zuerst koche ich, dann esse ich, und zum ___ spüle ich.|Schluss|Ende;Schlusse;Letzt|Сначала готовлю, потом ем, а в конце мою посуду.|First I cook, then I eat, and finally I wash up.
T|Schluss|zum Schluss + Verb|Zum Schluss ___ wir die Rechnung. (bezahlen)|bezahlen||В конце мы оплачиваем счёт.|Finally we pay the bill.
E|Schluss|zum Schluss + Verb|Zum Schluss gehst ich schlafen.|gehst|gehe|В конце я ложусь спать.|Finally I go to bed.
O|Schluss|zum Schluss + Verb|zum Schluss — wir — Tschüss — sagen|Zum Schluss sagen wir Tschüss.|Wir sagen zum Schluss Tschüss.|В конце — мы — «пока» — говорить. — В конце мы прощаемся.|Finally — we — bye — say. — Finally we say goodbye.
P|Schluss|am Ende + Verb|Am Ende ___ alle zusammen.|singen|alle singen;singt;singst|В конце все поют вместе.|At the end everyone sings together.
T|Schluss|zum Schluss|___ Schluss machen wir ein Foto.|Zum||В конце мы делаем фото.|Finally we take a photo.
O|Schluss|zum Schluss + Verb|zum Schluss — er — das Licht — ausmachen|Zum Schluss macht er das Licht aus.|Er macht zum Schluss das Licht aus.|В конце — он — свет — выключить. — В конце он выключает свет.|Finally — he — the light — turn off. — Finally he turns off the light.
E|Schluss|zum Schluss + Verb|Zum Schluss kommen der Nachtisch.|kommen|kommt|В конце подают десерт.|Finally the dessert comes.
P|Schluss|zum Schluss + Verb|Zum Schluss ___ ihr die Tische auf.|räumt|ihr räumt;räumen;räumst|В конце вы убираете со столов.|Finally you (all) clear the tables.
T|Schluss|zum Schluss + Verb|Zum Schluss ___ sie die Tür ab. (schließen, sie Sg.)|schließt||В конце она запирает дверь.|Finally she locks the door.
"""
TAB = lambda h: table(["1", "2", "3"], [["<b>Zuerst</b>", "frühstücke", "ich."], ["<b>Dann</b>", "gehe", "ich zur Arbeit."], ["<b>Danach</b>", "kaufe", "ich ein."], ["<b>Zum Schluss</b>", "sehe", "ich fern."]])
def B(lang):
    if lang == "ru":
        return ("<p>Чтобы рассказать по порядку: <b>zuerst</b> (сначала), <b>dann</b> (потом), <b>danach</b> (после этого), <b>zum Schluss</b> (в конце). "
                "Эти слова стоят на 1-м месте, поэтому глагол идёт сразу за ними, а подлежащее — после глагола.</p>" + TAB(None),
                ["zuerst → dann → danach → zum Schluss.", "Слово порядка + <b>глагол</b> + подлежащее: Dann <b>gehe ich</b> …", "Глагол спрягается как обычно: Dann <b>geht</b> er, Dann <b>gehen</b> wir.", "Эти слова можно поставить и после глагола: Ich frühstücke zuerst."],
                [("Zuerst frühstücke ich.", "Сначала я завтракаю."), ("Dann gehe ich zur Arbeit.", "Потом я иду на работу."), ("Danach kaufe ich ein.", "После этого я делаю покупки."), ("Zum Schluss sehe ich fern.", "В конце я смотрю телевизор.")],
                ["✗ Dann <b>ich gehe</b> → ✓ Dann <b>gehe ich</b>", "✗ Danach <b>wir trinken</b> → ✓ Danach <b>trinken wir</b>", "✗ Zuerst <b>machst</b> ich → ✓ Zuerst <b>mache</b> ich", "✗ zum <b>Ende</b> → ✓ zum <b>Schluss</b> / am Ende"])
    if lang == "de":
        return ("<p>Reihenfolge: <b>zuerst</b>, <b>dann</b>, <b>danach</b>, zum <b>Schluss</b>. Sie stehen auf Position 1, dann kommt das Verb, dann das Subjekt.</p>" + TAB(None),
                ["zuerst → dann → danach → zum Schluss.", "Wort + <b>Verb</b> + Subjekt.", "Verb normal konjugieren.", "Auch: Ich frühstücke zuerst."],
                [("Zuerst frühstücke ich.", ""), ("Dann gehe ich zur Arbeit.", ""), ("Danach kaufe ich ein.", ""), ("Zum Schluss sehe ich fern.", "")],
                ["✗ Dann <b>ich gehe</b> → ✓ Dann <b>gehe ich</b>", "✗ Danach <b>wir trinken</b> → ✓ Danach <b>trinken wir</b>", "✗ Zuerst <b>machst</b> ich → ✓ Zuerst <b>mache</b> ich", "✗ zum <b>Ende</b> → ✓ zum <b>Schluss</b> / am Ende"])
    return ("<p>To tell things in order: <b>zuerst</b> (first), <b>dann</b> (then), <b>danach</b> (after that), <b>zum Schluss</b> (finally). "
            "These words take position 1, so the verb comes straight after them and the subject after the verb.</p>" + TAB(None),
            ["zuerst → dann → danach → zum Schluss.", "Sequence word + <b>verb</b> + subject: Dann <b>gehe ich</b> …", "Conjugate the verb as usual: Dann <b>geht</b> er, Dann <b>gehen</b> wir.", "They can also go later: Ich frühstücke zuerst."],
            [("Zuerst frühstücke ich.", "First I have breakfast."), ("Dann gehe ich zur Arbeit.", "Then I go to work."), ("Danach kaufe ich ein.", "After that I go shopping."), ("Zum Schluss sehe ich fern.", "Finally I watch TV.")],
            ["✗ Dann <b>ich gehe</b> → ✓ Dann <b>gehe ich</b>", "✗ Danach <b>wir trinken</b> → ✓ Danach <b>trinken wir</b>", "✗ Zuerst <b>machst</b> ich → ✓ Zuerst <b>mache</b> ich", "✗ zum <b>Ende</b> → ✓ zum <b>Schluss</b> / am Ende"])

RULE = rule(ELS, T, "Zuerst frühstücken wir, dann …", {l: B(l) for l in ("ru", "de", "en")})
