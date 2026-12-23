# A1.14.0 aber, denn, und, oder
from _lib import rule, note, table

ELS = {
 "und": note("Добавляем («и») → <b>und</b>.", "Etwas dazu sagen → <b>und</b>.", "Adding something (\"and\") → <b>und</b>."),
 "oder": note("Выбор («или») → <b>oder</b>.", "Eine Wahl → <b>oder</b>.", "A choice (\"or\") → <b>oder</b>."),
 "aber": note("Противопоставление («но») → <b>aber</b>.", "Ein Gegensatz → <b>aber</b>.", "A contrast (\"but\") → <b>aber</b>."),
 "denn": note("Причина («потому что»), порядок слов обычный → <b>denn</b>.", "Ein Grund, normale Wortstellung → <b>denn</b>.", "A reason (\"because\"), normal word order → <b>denn</b>."),
}
o = lambda a: ";".join(x for x in ["und", "oder", "aber", "denn"] if x != a)
T = f"""
P|und|und|Ich trinke Kaffee ___ esse dazu ein Brötchen.|und|{o('und')}|Я пью кофе и ем к нему булочку.|I drink coffee and eat a roll with it.
P|und|und|Wir gehen einkaufen ___ dann kochen wir.|und|{o('und')}|Мы идём за покупками, а потом готовим.|We go shopping and then we cook.
T|und|und|Ich heiße Anna ___ ich komme aus Polen.|und||Меня зовут Анна, и я из Польши.|My name is Anna and I'm from Poland.
E|und|und|Er spielt Fußball oder sie spielt Tennis. (beide spielen)|oder|und|Он играет в футбол, а она — в теннис.|He plays football and she plays tennis.
P|und|und|Ich stehe um sieben auf ___ frühstücke.|und|{o('und')}|Я встаю в семь и завтракаю.|I get up at seven and have breakfast.
T|und|und|Mein Bruder wohnt in Berlin ___ meine Schwester wohnt in Hamburg.|und|aber|Брат живёт в Берлине, а сестра — в Гамбурге.|My brother lives in Berlin and my sister lives in Hamburg.
P|und|und|Sie hat zwei Kinder ___ einen Hund.|und|{o('und')}|У неё двое детей и собака.|She has two children and a dog.
O|und|und|Wir essen. Dann gehen wir spazieren.|Wir essen und dann gehen wir spazieren.||Мы едим. Потом гуляем. — Мы едим, а потом идём гулять.|We eat. Then we go for a walk. — We eat and then we go for a walk.
P|und|und|Es ist warm ___ wir gehen schwimmen.|und|{o('und')}|Тепло, и мы идём купаться.|It's warm and we're going swimming.
T|und|und|Ich lerne Deutsch ___ mein Mann lernt Englisch.|und|aber|Я учу немецкий, а мой муж — английский.|I'm learning German and my husband is learning English.
E|und|und|Ich kaufe Brot aber Milch.|aber|und|Я покупаю хлеб и молоко.|I'm buying bread and milk.
P|und|und|Er kocht ___ ich helfe ihm dabei.|und|{o('und')}|Он готовит, и я ему помогаю.|He cooks and I help him.
P|oder|oder|Möchtest du Kaffee ___ Tee?|oder|{o('oder')}|Ты хочешь кофе или чай?|Would you like coffee or tea?
P|oder|oder|Wir fahren mit dem Bus ___ wir gehen zu Fuß.|oder|{o('oder')}|Мы поедем на автобусе или пойдём пешком.|We'll take the bus or we'll walk.
T|oder|oder|Kommst du heute ___ morgen?|oder||Ты придёшь сегодня или завтра?|Are you coming today or tomorrow?
E|oder|oder|Möchten Sie bar und mit Karte bezahlen?|und|oder|Вы хотите заплатить наличными или картой?|Would you like to pay in cash or by card?
P|oder|oder|Ist das dein Handy ___ ist das meins?|oder|{o('oder')}|Это твой телефон или мой?|Is that your phone or mine?
T|oder|oder|Wir gehen ins Kino ___ wir bleiben zu Hause.|oder||Мы пойдём в кино или останемся дома.|We'll go to the cinema or we'll stay at home.
P|oder|oder|Trinkst du Wasser ___ Saft?|oder|{o('oder')}|Ты пьёшь воду или сок?|Do you drink water or juice?
O|oder|oder|Kino? Theater? — Was möchtest du?|Gehen wir ins Kino oder ins Theater?|Gehen wir ins Theater oder ins Kino?|Кино? Театр? — Пойдём в кино или в театр?|Cinema? Theatre? — Shall we go to the cinema or the theatre?
P|oder|oder|Du kannst mich anrufen ___ eine Nachricht schreiben.|oder|{o('oder')}|Ты можешь мне позвонить или написать сообщение.|You can call me or write me a message.
T|oder|oder|Sprechen Sie Englisch ___ Französisch?|oder||Вы говорите по-английски или по-французски?|Do you speak English or French?
E|oder|oder|Ist der Kuchen für mich denn für dich?|denn|oder|Пирог для меня или для тебя?|Is the cake for me or for you?
P|oder|oder|Nimmst du den Zug ___ das Auto?|oder|{o('oder')}|Ты поедешь на поезде или на машине?|Are you taking the train or the car?
P|aber|aber|Ich komme, ___ ich habe wenig Zeit.|aber|{o('aber')}|Я приду, но у меня мало времени.|I'll come, but I don't have much time.
P|aber|aber|Die Wohnung ist schön, ___ sie ist teuer.|aber|{o('aber')}|Квартира красивая, но дорогая.|The flat is nice but it's expensive.
T|aber|aber|Ich möchte kommen, ___ ich muss arbeiten.|aber||Я хотел бы прийти, но мне надо работать.|I'd like to come but I have to work.
E|aber|aber|Er ist nett, und er spricht sehr wenig.|und|aber|Он милый, но говорит очень мало.|He's nice but he speaks very little.
P|aber|aber|Das Wetter ist kalt, ___ die Sonne scheint.|aber|{o('aber')}|Холодно, но светит солнце.|It's cold but the sun is shining.
T|aber|aber|Ich spreche Englisch, ___ nicht so gut.|aber||Я говорю по-английски, но не очень хорошо.|I speak English, but not very well.
P|aber|aber|Der Kurs ist anstrengend, ___ interessant.|aber|{o('aber')}|Курс тяжёлый, но интересный.|The course is hard work but interesting.
O|aber|aber|Das Hotel ist billig. Es ist laut.|Das Hotel ist billig, aber es ist laut.|Das Hotel ist laut, aber es ist billig.|Отель дешёвый. Он шумный. — Отель дешёвый, но шумный.|The hotel is cheap. It's noisy. — The hotel is cheap but it's noisy.
P|aber|aber|Ich habe Hunger, ___ der Kühlschrank ist leer.|aber|{o('aber')}|Я голоден, но холодильник пуст.|I'm hungry but the fridge is empty.
E|aber|aber|Ich mag Fisch, oder Fleisch mag ich nicht.|oder|aber|Я люблю рыбу, а мясо не люблю.|I like fish, but I don't like meat.
T|aber|aber|Das Auto ist alt, ___ es fährt gut.|aber||Машина старая, но ездит хорошо.|The car is old but it runs well.
P|aber|aber|Sie wohnt in Hamburg, ___ sie arbeitet in Lüneburg.|aber|{o('aber')}|Она живёт в Гамбурге, но работает в Люнебурге.|She lives in Hamburg but works in Lüneburg.
P|denn|denn|Ich komme nicht, ___ ich bin krank.|denn|{o('denn')}|Я не приду, потому что болею.|I'm not coming because I'm ill.
P|denn|denn|Ich bleibe zu Hause, ___ es regnet.|denn|{o('denn')}|Я остаюсь дома, потому что идёт дождь.|I'm staying at home because it's raining.
T|denn|denn|Wir lernen Deutsch, ___ wir wohnen in Deutschland.|denn||Мы учим немецкий, потому что живём в Германии.|We're learning German because we live in Germany.
E|denn|denn|Ich esse etwas, aber ich habe Hunger.|aber|denn|Я что-нибудь поем, потому что голоден.|I'm going to eat something because I'm hungry.
P|denn|denn|Er nimmt ein Taxi, ___ der Bus kommt nicht.|denn|{o('denn')}|Он берёт такси, потому что автобус не идёт.|He's taking a taxi because the bus isn't coming.
T|denn|denn|Sie ist müde, ___ sie hat viel gearbeitet.|denn||Она устала, потому что много работала.|She's tired because she's worked a lot.
P|denn|denn|Ich trinke Wasser, ___ ich habe Durst.|denn|{o('denn')}|Я пью воду, потому что хочу пить.|I'm drinking water because I'm thirsty.
O|denn|denn|Warum gehst du schlafen? Ich bin müde.|Ich gehe schlafen, denn ich bin müde.||Почему ты идёшь спать? Я устал. — Я иду спать, потому что устал.|Why are you going to bed? I'm tired. — I'm going to bed because I'm tired.
P|denn|denn|Wir gehen nicht raus, ___ es ist zu kalt.|denn|{o('denn')}|Мы не выходим, потому что слишком холодно.|We're not going out because it's too cold.
E|denn|denn|Ich rufe dich an, und ich habe eine Frage.|und|denn|Я звоню тебе, потому что у меня вопрос.|I'm calling you because I have a question.
T|denn|denn|Er lacht, ___ der Film ist lustig.|denn||Он смеётся, потому что фильм смешной.|He's laughing because the film is funny.
P|denn|Wortstellung|Ich komme nicht, denn ich ___ keine Zeit.|habe|haben;hat;gehabt|Я не приду, потому что у меня нет времени.|I'm not coming because I have no time.
P|aber|Wortstellung|Ich möchte kommen, aber ich ___ arbeiten.|muss|müssen;musst;gemusst|Я хочу прийти, но мне нужно работать.|I want to come but I have to work.
O|denn|Wortstellung|Ich bleibe hier. Mein Auto ist kaputt.|Ich bleibe hier, denn mein Auto ist kaputt.||Я остаюсь здесь. Моя машина сломана. — Я остаюсь, потому что машина сломана.|I'm staying here. My car is broken. — I'm staying here because my car is broken.
O|und|Wortstellung|Ich koche. Du deckst den Tisch.|Ich koche und du deckst den Tisch.|Du deckst den Tisch und ich koche.|Я готовлю. Ты накрываешь на стол. — Я готовлю, а ты накрываешь на стол.|I'll cook. You lay the table. — I'll cook and you lay the table.
"""
TAB = lambda h: table(h[:2], [["und", "Ich koche <b>und</b> du <b>deckst</b> den Tisch."], ["oder", "Wir fahren mit dem Bus <b>oder</b> wir <b>gehen</b> zu Fuß."], ["aber", "Ich komme, <b>aber</b> ich <b>habe</b> wenig Zeit."], ["denn", "Ich komme nicht, <b>denn</b> ich <b>bin</b> krank."]])
def B(lang):
    t = {"ru": ["Союз", "Пример (глагол на обычном месте)"], "de": ["Konjunktion", "Beispiel (Verb auf Platz 2)"], "en": ["Conjunction", "Example (verb in position 2)"]}[lang]
    if lang == "ru":
        return ("<p><b>und</b> (и), <b>oder</b> (или), <b>aber</b> (но), <b>denn</b> (потому что) соединяют два предложения и <b>не меняют порядок слов</b>: "
                "после них подлежащее и глагол стоят как обычно. Сами союзы ни на какое «место» не считаются. Перед aber и denn ставится запятая.</p>" + TAB(t),
                ["Добавляем → <b>und</b>. Выбор → <b>oder</b>. Противоположность → <b>aber</b>. Причина → <b>denn</b>.", "После союза — обычное предложение: denn ich <b>bin</b> krank.",
                 "Не путай denn и weil: после weil глагол уходит в конец (A2).", "Перед aber и denn — запятая."],
                [("Ich komme, aber ich habe wenig Zeit.", "Я приду, но у меня мало времени."), ("Ich bleibe zu Hause, denn es regnet.", "Я остаюсь дома, потому что идёт дождь."),
                 ("Möchtest du Kaffee oder Tee?", "Ты хочешь кофе или чай?"), ("Ich koche und du deckst den Tisch.", "Я готовлю, а ты накрываешь на стол.")],
                ["✗ denn ich krank <b>bin</b> → ✓ denn ich <b>bin</b> krank", "✗ Er ist nett, <b>und</b> er spricht wenig (противопоставление) → ✓ <b>aber</b>",
                 "✗ bar <b>und</b> mit Karte? (выбор) → ✓ <b>oder</b>", "✗ aber <b>habe ich</b> wenig Zeit → ✓ aber <b>ich habe</b> …"])
    if lang == "de":
        return ("<p><b>und</b>, <b>oder</b>, <b>aber</b>, <b>denn</b> verbinden zwei Hauptsätze und <b>ändern die Wortstellung nicht</b>: "
                "Danach kommen Subjekt und Verb wie immer. Die Konjunktion zählt nicht als Position. Vor aber und denn steht ein Komma.</p>" + TAB(t),
                ["Dazu → <b>und</b>. Wahl → <b>oder</b>. Gegensatz → <b>aber</b>. Grund → <b>denn</b>.", "Danach ein normaler Satz: denn ich <b>bin</b> krank.",
                 "Nicht verwechseln: nach weil geht das Verb ans Ende (A2).", "Vor aber und denn — Komma."],
                [("Ich komme, aber ich habe wenig Zeit.", ""), ("Ich bleibe zu Hause, denn es regnet.", ""), ("Möchtest du Kaffee oder Tee?", ""), ("Ich koche und du deckst den Tisch.", "")],
                ["✗ denn ich krank <b>bin</b> → ✓ denn ich <b>bin</b> krank", "✗ Er ist nett, <b>und</b> er spricht wenig (Gegensatz) → ✓ <b>aber</b>",
                 "✗ bar <b>und</b> mit Karte? (Wahl) → ✓ <b>oder</b>", "✗ aber <b>habe ich</b> wenig Zeit → ✓ aber <b>ich habe</b> …"])
    return ("<p><b>und</b> (and), <b>oder</b> (or), <b>aber</b> (but), <b>denn</b> (because) join two sentences and <b>don't change the word order</b>: "
            "after them come the subject and verb as usual. The conjunction itself doesn't count as a position. A comma goes before aber and denn.</p>" + TAB(t),
            ["Adding → <b>und</b>. A choice → <b>oder</b>. A contrast → <b>aber</b>. A reason → <b>denn</b>.", "After it, a normal sentence: denn ich <b>bin</b> krank.",
             "Don't mix up denn and weil: after weil the verb goes to the end (A2).", "Comma before aber and denn."],
            [("Ich komme, aber ich habe wenig Zeit.", "I'll come, but I don't have much time."), ("Ich bleibe zu Hause, denn es regnet.", "I'm staying at home because it's raining."),
             ("Möchtest du Kaffee oder Tee?", "Would you like coffee or tea?"), ("Ich koche und du deckst den Tisch.", "I'll cook and you lay the table.")],
            ["✗ denn ich krank <b>bin</b> → ✓ denn ich <b>bin</b> krank", "✗ Er ist nett, <b>und</b> er spricht wenig (a contrast) → ✓ <b>aber</b>",
             "✗ bar <b>und</b> mit Karte? (a choice) → ✓ <b>oder</b>", "✗ aber <b>habe ich</b> wenig Zeit → ✓ aber <b>ich habe</b> …"])

RULE = rule(ELS, T, "Ich komme nicht, denn ich bin krank.", {l: B(l) for l in ("ru", "de", "en")})
