# A1.12.0 Adjektiv: nach dem Verb und vor dem Nomen
from _lib import rule, note, table

ELS = {
 "ist": note("После глагола (sein, finden, aussehen) прилагательное <b>без окончания</b>: Der Mantel <b>ist</b> blau.", "Nach dem Verb (sein, finden …) <b>ohne Endung</b>: Der Mantel <b>ist</b> blau.", "After the verb (sein, finden …) the adjective has <b>no ending</b>: Der Mantel <b>ist</b> blau."),
 "-e": note("После der / die / das (кто? что?) и die / das (кого? что?) → <b>-e</b>: der blau<b>e</b> Mantel, die rot<b>e</b> Jacke.", "Nach der / die / das (Nom.) und die / das (Akk.) → <b>-e</b>: der blau<b>e</b> Mantel.", "After der / die / das (nominative) and die / das (accusative) → <b>-e</b>: der blau<b>e</b> Mantel."),
 "-en": note("После <b>den</b> (Akkusativ, муж. род) и во множественном числе → <b>-en</b>: den blau<b>en</b> Mantel, die schwarz<b>en</b> Schuhe.", "Nach <b>den</b> (Akk. mask.) und im Plural → <b>-en</b>: den blau<b>en</b> Mantel, die schwarz<b>en</b> Schuhe.", "After <b>den</b> (masc. accusative) and in the plural → <b>-en</b>: den blau<b>en</b> Mantel, die schwarz<b>en</b> Schuhe."),
}
T = """
P|ist|ohne Endung|Der Mantel ist ___.|blau|blaue;blauen;blauer|Пальто синее.|The coat is blue.
P|ist|ohne Endung|Die Jacke ist sehr ___.|schön|schöne;schönen;schöner|Куртка очень красивая.|The jacket is very nice.
T|ist|ohne Endung|Das Kleid ist zu ___. (kurz)|kurz||Платье слишком короткое.|The dress is too short.
E|ist|ohne Endung|Die Schuhe sind bequeme.|bequeme|bequem|Туфли удобные.|The shoes are comfortable.
P|ist|ohne Endung|Ich finde die Hose ___.|toll|tolle;tollen;toller|Я считаю, брюки классные.|I think the trousers are great.
T|ist|ohne Endung|Der Pullover sieht ___ aus. (warm)|warm||Свитер выглядит тёплым.|The jumper looks warm.
O|ist|ohne Endung|die Bluse — weiß|Die Bluse ist weiß.||Блузка — белая. — Блузка белая.|The blouse — white. — The blouse is white.
E|ist|ohne Endung|Das Hemd ist zu großes.|großes|groß|Рубашка слишком большая.|The shirt is too big.
P|ist|ohne Endung|Die Stiefel sind ___.|neu|neue;neuen;neuer|Сапоги новые.|The boots are new.
T|ist|ohne Endung|Wie findest du den Rock? — ___. (hübsch)|Hübsch||Как тебе юбка? — Симпатичная.|What do you think of the skirt? — Pretty.
O|ist|ohne Endung|der Schal — grün|Der Schal ist grün.||Шарф — зелёный. — Шарф зелёный.|The scarf — green. — The scarf is green.
P|ist|ohne Endung|Das T-Shirt ist mir zu ___.|eng|enge;engen;enger|Футболка мне слишком тесная.|The T-shirt is too tight for me.
P|ist|ohne Endung|Die Farbe ist ___, oder?|super|supere;superen;superer|Цвет супер, правда?|The colour is great, isn't it?
P|-e|der + -e|Der ___ Mantel kostet 90 Euro.|blaue|blau;blauen;blauer|Синее пальто стоит 90 евро.|The blue coat costs 90 euros.
P|-e|die + -e|Die ___ Jacke gefällt mir.|rote|rot;roten;roter|Красная куртка мне нравится.|I like the red jacket.
T|-e|das + -e|Das ___ Kleid ist teuer. (grün)|grüne||Зелёное платье дорогое.|The green dress is expensive.
E|-e|der + -e|Der schwarzen Pullover ist warm.|schwarzen|schwarze|Чёрный свитер тёплый.|The black jumper is warm.
P|-e|die + -e (Akk)|Ich nehme die ___ Bluse.|weiße|weiß;weißen;weißer|Я возьму белую блузку.|I'll take the white blouse.
T|-e|das + -e (Akk)|Kaufst du das ___ Hemd? (blau)|blaue||Ты покупаешь синюю рубашку?|Are you buying the blue shirt?
O|-e|der + -e|Mantel — grau — kostet 120 €|Der graue Mantel kostet 120 Euro.||Пальто — серое — стоит 120 €. — Серое пальто стоит 120 евро.|Coat — grey — costs €120. — The grey coat costs 120 euros.
P|-e|das + -e|Wie findest du das ___ Auto?|neue|neu;neuen;neuer|Как тебе новая машина?|What do you think of the new car?
E|-e|die + -e|Die kurz Hose ist im Angebot.|kurz|kurze|Короткие брюки (шорты) по акции.|The short trousers are on offer.
T|-e|die + -e|Die ___ Tasche ist von Oma. (alt)|alte||Старая сумка — от бабушки.|The old bag is from Grandma.
P|-e|der + -e|Wo ist der ___ Schal?|gelbe|gelb;gelben;gelber|Где жёлтый шарф?|Where's the yellow scarf?
O|-e|das + -e|T-Shirt — weiß — ist schmutzig|Das weiße T-Shirt ist schmutzig.||Футболка — белая — грязная. — Белая футболка грязная.|T-shirt — white — is dirty. — The white T-shirt is dirty.
P|-e|die + -e (Akk)|Ich mag die ___ Farbe.|helle|hell;hellen;heller|Мне нравится светлый цвет.|I like the light colour.
T|-e|der + -e|Der ___ Rock passt gut. (lang)|lange||Длинная юбка хорошо сидит.|The long skirt fits well.
P|-en|den + -en|Ich kaufe den ___ Mantel.|blauen|blaue;blau;blauer|Я покупаю синее пальто.|I'm buying the blue coat.
P|-en|Plural + -en|Die ___ Schuhe sind bequem.|schwarzen|schwarze;schwarz;schwarzer|Чёрные туфли удобные.|The black shoes are comfortable.
T|-en|den + -en|Nimmst du den ___ Pullover? (rot)|roten||Ты берёшь красный свитер?|Are you taking the red jumper?
E|-en|den + -en|Ich finde den grüne Schal schön.|grüne|grünen|Мне нравится зелёный шарф.|I like the green scarf.
P|-en|Plural + -en|Ich mag die ___ Stiefel.|braunen|braune;braun;brauner|Мне нравятся коричневые сапоги.|I like the brown boots.
T|-en|Plural + -en|Die ___ Socken sind im Schrank. (warm)|warmen||Тёплые носки в шкафу.|The warm socks are in the wardrobe.
O|-en|den + -en|kaufen — der Rucksack — klein|Ich kaufe den kleinen Rucksack.||Купить — рюкзак — маленький. — Я покупаю маленький рюкзак.|Buy — the rucksack — small. — I'm buying the small rucksack.
E|-en|Plural + -en|Die neue Schuhe sind zu klein.|neue|neuen|Новые туфли слишком малы.|The new shoes are too small.
P|-en|den + -en|Siehst du den ___ Hut da?|grauen|graue;grau;grauer|Видишь вон ту серую шляпу?|Can you see the grey hat over there?
T|-en|den + -en|Ich suche den ___ Gürtel. (braun)|braunen||Я ищу коричневый ремень.|I'm looking for the brown belt.
O|-en|Plural + -en|die Handschuhe — dick — sind warm|Die dicken Handschuhe sind warm.||Перчатки — толстые — тёплые. — Толстые перчатки тёплые.|Gloves — thick — are warm. — The thick gloves are warm.
P|-en|Plural + -en|Wie findest du die ___ Jeans?|neuen|neue;neu;neuer|Как тебе новые джинсы?|What do you think of the new jeans?
T|-en|den + -en|Er trägt heute den ___ Anzug. (dunkel → dunkl-)|dunklen||Он сегодня в тёмном костюме.|He's wearing the dark suit today.
E|-en|den + -en|Wir nehmen den große Tisch.|große|großen|Мы берём большой стол.|We'll take the big table.
P|-en|Plural + -en|Die ___ Kinder spielen draußen.|kleinen|kleine;klein;kleiner|Маленькие дети играют на улице.|The little children are playing outside.
T|-en|Plural + -en|Wo sind die ___ Hosen? (kurz)|kurzen||Где короткие брюки?|Where are the short trousers?
P|ist|ohne Endung|Der Kaffee ist heute sehr ___.|heiß|heiße;heißen;heißer|Кофе сегодня очень горячий.|The coffee is very hot today.
P|-e|das + -e|Das ___ Brot ist lecker.|frische|frisch;frischen;frischer|Свежий хлеб вкусный.|The fresh bread is tasty.
O|-en|den + -en|suchen — der Schlüssel — klein|Ich suche den kleinen Schlüssel.||Искать — ключ — маленький. — Я ищу маленький ключ.|Look for — the key — small. — I'm looking for the small key.
P|-e|der + -e|Der ___ Film war langweilig.|neue|neu;neuen;neuer|Новый фильм был скучным.|The new film was boring.
P|-en|den + -en|Hast du den ___ Kuchen probiert?|leckeren|leckere;lecker;leckerer|Ты попробовал вкусный пирог?|Have you tried the tasty cake?
T|ist|ohne Endung|Das Wetter ist heute ___. (schön)|schön||Погода сегодня хорошая.|The weather is nice today.
E|-e|das + -e|Das alten Haus ist sehr schön.|alten|alte|Старый дом очень красивый.|The old house is very beautiful.
"""
TAB = lambda h: table(h[:2], [["sein / finden + Adj.", "Der Mantel <b>ist blau</b>. (без окончания / ohne Endung / no ending)"], ["der / die / das + Adj.", "<b>der</b> blau<b>e</b> Mantel · <b>die</b> rot<b>e</b> Jacke · <b>das</b> grün<b>e</b> Kleid"], ["den + Adj. (Akk)", "Ich kaufe <b>den</b> blau<b>en</b> Mantel."], ["Plural die + Adj.", "<b>die</b> schwarz<b>en</b> Schuhe"]])
def B(lang):
    t = {"ru": ["Где", "Пример"], "de": ["Wo", "Beispiel"], "en": ["Where", "Example"]}[lang]
    if lang == "ru":
        return ("<p>Прилагательное <b>после глагола</b> (ist, sind, finden, aussehen) не меняется: Der Mantel ist blau. "
                "Прилагательное <b>перед существительным</b> после der / die / das получает окончание: <b>-e</b> в единственном числе (der/die/das, а также die/das в Akkusativ), "
                "<b>-en</b> после <b>den</b> (Akkusativ мужского рода) и во множественном числе.</p>" + TAB(t),
                ["После ist / sind / finden → без окончания: Die Jacke <b>ist</b> rot.", "der / die / das + прилагательное → <b>-e</b>: die rot<b>e</b> Jacke.",
                 "<b>den</b> или множественное число → <b>-en</b>: den rot<b>en</b> Rock, die rot<b>en</b> Schuhe.", "Подсказка: если артикль den или речь о многих — почти всегда -en."],
                [("Der Mantel ist blau.", "Пальто синее."), ("Der blaue Mantel kostet 90 Euro.", "Синее пальто стоит 90 евро."), ("Ich kaufe den blauen Mantel.", "Я покупаю синее пальто."), ("Die schwarzen Schuhe sind bequem.", "Чёрные туфли удобные.")],
                ["✗ Die Schuhe sind <b>bequeme</b> → ✓ sind <b>bequem</b>", "✗ der <b>schwarzen</b> Pullover (кто?) → ✓ der <b>schwarze</b> Pullover", "✗ den <b>grüne</b> Schal → ✓ den <b>grünen</b> Schal", "✗ die <b>neue</b> Schuhe → ✓ die <b>neuen</b> Schuhe"])
    if lang == "de":
        return ("<p>Ein Adjektiv <b>nach dem Verb</b> (ist, sind, finden, aussehen) hat keine Endung: Der Mantel ist blau. "
                "<b>Vor dem Nomen</b> nach der / die / das: <b>-e</b> im Singular (Nominativ; die/das auch im Akkusativ), <b>-en</b> nach <b>den</b> (Akkusativ maskulin) und im Plural.</p>" + TAB(t),
                ["Nach ist / sind / finden → keine Endung.", "der / die / das + Adjektiv → <b>-e</b>.", "<b>den</b> oder Plural → <b>-en</b>.", "Tipp: Bei den oder im Plural fast immer -en."],
                [("Der Mantel ist blau.", ""), ("Der blaue Mantel kostet 90 Euro.", ""), ("Ich kaufe den blauen Mantel.", ""), ("Die schwarzen Schuhe sind bequem.", "")],
                ["✗ Die Schuhe sind <b>bequeme</b> → ✓ sind <b>bequem</b>", "✗ der <b>schwarzen</b> Pullover (Nom.) → ✓ der <b>schwarze</b> Pullover", "✗ den <b>grüne</b> Schal → ✓ den <b>grünen</b> Schal", "✗ die <b>neue</b> Schuhe → ✓ die <b>neuen</b> Schuhe"])
    return ("<p>An adjective <b>after the verb</b> (ist, sind, finden, aussehen) has no ending: Der Mantel ist blau. "
            "<b>Before a noun</b> after der / die / das it takes an ending: <b>-e</b> in the singular (nominative; die/das in the accusative too), "
            "<b>-en</b> after <b>den</b> (masculine accusative) and in the plural.</p>" + TAB(t),
            ["After ist / sind / finden → no ending: Die Jacke <b>ist</b> rot.", "der / die / das + adjective → <b>-e</b>: die rot<b>e</b> Jacke.",
             "<b>den</b> or plural → <b>-en</b>: den rot<b>en</b> Rock, die rot<b>en</b> Schuhe.", "Tip: with den or a plural it's almost always -en."],
            [("Der Mantel ist blau.", "The coat is blue."), ("Der blaue Mantel kostet 90 Euro.", "The blue coat costs 90 euros."), ("Ich kaufe den blauen Mantel.", "I'm buying the blue coat."), ("Die schwarzen Schuhe sind bequem.", "The black shoes are comfortable.")],
            ["✗ Die Schuhe sind <b>bequeme</b> → ✓ sind <b>bequem</b>", "✗ der <b>schwarzen</b> Pullover (subject) → ✓ der <b>schwarze</b> Pullover", "✗ den <b>grüne</b> Schal → ✓ den <b>grünen</b> Schal", "✗ die <b>neue</b> Schuhe → ✓ die <b>neuen</b> Schuhe"])

RULE = rule(ELS, T, "Der Mantel ist blau. · der blaue Mantel", {l: B(l) for l in ("ru", "de", "en")})
