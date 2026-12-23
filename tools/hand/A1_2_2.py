# A1.2.2 Plural
from _lib import rule, note, table

ELS = {
 "Tische": note("<b>-e</b> (часто der-слова, иногда с Umlaut): der Tisch → die <b>Tische</b>, der Stuhl → die Stühle.", "<b>-e</b> (oft mit Umlaut): die <b>Tische</b>, die Stühle.", "<b>-e</b> (often der nouns, sometimes with an Umlaut): der Tisch → die <b>Tische</b>, der Stuhl → die Stühle."),
 "Lampen": note("<b>-n / -en</b> (почти все die-слова): die Lampe → die <b>Lampen</b>, die Frau → die Frauen.", "<b>-n / -en</b> (fast alle die-Wörter): die <b>Lampen</b>, die Frauen.", "<b>-n / -en</b> (almost all die nouns): die Lampe → die <b>Lampen</b>, die Frau → die Frauen."),
 "Bücher": note("<b>-er</b> (часто das-слова, с Umlaut если можно): das Buch → die <b>Bücher</b>, das Kind → die Kinder.", "<b>-er</b> (oft das-Wörter, mit Umlaut): die <b>Bücher</b>, die Kinder.", "<b>-er</b> (often das nouns, with an Umlaut where possible): das Buch → die <b>Bücher</b>, das Kind → die Kinder."),
 "Autos": note("<b>-s</b> (иностранные слова и на -a, -o, -i): das Auto → die <b>Autos</b>, das Handy → die Handys. И <b>—</b> без окончания: der Lehrer → die Lehrer.", "<b>-s</b>: die <b>Autos</b>, die Handys. Ohne Endung: die Lehrer.", "<b>-s</b> (loanwords and words ending in -a, -o, -i): das Auto → die <b>Autos</b>, das Handy → die Handys. And <b>no ending</b>: der Lehrer → die Lehrer."),
}
T = """
P|Tische|-e|der Tisch → die ___|Tische|Tischen;Tischer;Tischs|стол → столы|table → tables
P|Tische|-e + Umlaut|der Stuhl → die ___|Stühle|Stuhle;Stühlen;Stuhls|стул → стулья|chair → chairs
T|Tische|-e|der Tag → die ___|Tage||день → дни|day → days
E|Tische|-e|Wir brauchen vier Tischen.|Tischen|Tische|Нам нужно четыре стола.|We need four tables.
P|Tische|-e + Umlaut|der Sohn → die ___|Söhne|Sohne;Söhner;Sohns|сын → сыновья|son → sons
T|Tische|-e + Umlaut|die Stadt → die ___|Städte||город → города|town → towns
O|Tische|-e|die Hunde — im Park — spielen|Die Hunde spielen im Park.|Im Park spielen die Hunde.|Собаки — в парке — играть. — Собаки играют в парке.|The dogs — in the park — play. — The dogs are playing in the park.
P|Tische|-e|das Jahr → die ___|Jahre|Jahren;Jährer;Jahrs|год → годы|year → years
E|Tische|-e + Umlaut|Ich habe zwei Sohne.|Sohne|Söhne|У меня два сына.|I have two sons.
P|Tische|-e|der Freund → die ___|Freunde|Freunden;Freunder;Freunds|друг → друзья|friend → friends
T|Tische|-e|der Hund → die ___|Hunde||собака → собаки|dog → dogs
P|Tische|-e + Umlaut|der Zug → die ___|Züge|Zuge;Zügen;Zugs|поезд → поезда|train → trains
O|Tische|-e + Umlaut|die Stühle — neu — sein|Die Stühle sind neu.||Стулья — новые — быть. — Стулья новые.|The chairs — new — be. — The chairs are new.
P|Lampen|-n|die Lampe → die ___|Lampen|Lampes;Lämpen;Lampe|лампа → лампы|lamp → lamps
P|Lampen|-en|die Frau → die ___|Frauen|Fraus;Frauer;Fräue|женщина → женщины|woman → women
T|Lampen|-n|die Tasche → die ___|Taschen||сумка → сумки|bag → bags
E|Lampen|-en|Die Zeitungs liegen auf dem Tisch.|Zeitungs|Zeitungen|Газеты лежат на столе.|The newspapers are on the table.
P|Lampen|-n|die Straße → die ___|Straßen|Straßes;Sträße;Straßer|улица → улицы|street → streets
T|Lampen|-en|die Wohnung → die ___|Wohnungen||квартира → квартиры|flat → flats
O|Lampen|-n|die Blumen — schön — sein|Die Blumen sind schön.||Цветы — красивые — быть. — Цветы красивые.|The flowers — lovely — be. — The flowers are lovely.
E|Lampen|-n|Ich kaufe drei Flasche Wasser.|Flasche|Flaschen|Я покупаю три бутылки воды.|I'm buying three bottles of water.
P|Lampen|-nen|die Lehrerin → die ___|Lehrerinnen|Lehrerinen;Lehrerins;Lehrerin|учительница → учительницы|teacher (f) → teachers
T|Lampen|-en|die Uhr → die ___|Uhren||часы → часы (мн.)|clock → clocks
P|Lampen|-n|die Tomate → die ___|Tomaten|Tomates;Tomate;Tomäten|помидор → помидоры|tomato → tomatoes
O|Lampen|-en|die Frauen — im Café — sitzen|Die Frauen sitzen im Café.|Im Café sitzen die Frauen.|Женщины — в кафе — сидеть. — Женщины сидят в кафе.|The women — in the café — sit. — The women are sitting in the café.
P|Lampen|-n|die Brille → die ___|Brillen|Brilles;Brillenen;Brille|очки → очки (несколько пар)|glasses → pairs of glasses
P|Bücher|-er + Umlaut|das Buch → die ___|Bücher|Buche;Büchen;Buchs|книга → книги|book → books
P|Bücher|-er|das Kind → die ___|Kinder|Kinde;Kinden;Kinds|ребёнок → дети|child → children
T|Bücher|-er + Umlaut|das Haus → die ___|Häuser||дом → дома|house → houses
E|Bücher|-er + Umlaut|Die Buche sind teuer.|Buche|Bücher|Книги дорогие.|The books are expensive.
P|Bücher|-er + Umlaut|das Glas → die ___|Gläser|Glase;Glasen;Glass|стакан → стаканы|glass → glasses
T|Bücher|-er|das Bild → die ___|Bilder||картина → картины|picture → pictures
O|Bücher|-er|die Kinder — Hunger — haben|Die Kinder haben Hunger.||Дети — голод — иметь. — Дети голодны.|The children — hunger — have. — The children are hungry.
E|Bücher|-er + Umlaut|Unsere Kinds sind schon groß.|Kinds|Kinder|Наши дети уже большие.|Our children are already grown up.
P|Bücher|-er + Umlaut|der Mann → die ___|Männer|Manne;Mannen;Manns|мужчина → мужчины|man → men
T|Bücher|-er + Umlaut|das Dorf → die ___|Dörfer||деревня → деревни|village → villages
P|Bücher|-er|das Ei → die ___|Eier|Eie;Eien;Eis|яйцо → яйца|egg → eggs
O|Bücher|-er + Umlaut|die Häuser — alt — sein|Die Häuser sind alt.||Дома — старые — быть. — Дома старые.|The houses — old — be. — The houses are old.
P|Bücher|-er + Umlaut|das Fahrrad → die ___|Fahrräder|Fahrrade;Fahrraden;Fahrrads|велосипед → велосипеды|bike → bikes
P|Autos|-s|das Auto → die ___|Autos|Autoen;Autoe;Auten|машина → машины|car → cars
P|Autos|-s|das Handy → die ___|Handys|Handies;Handyen;Handye|мобильный → мобильные|mobile → mobiles
T|Autos|-s|das Foto → die ___|Fotos||фото → фото (мн.)|photo → photos
E|Autos|-s|Wir haben zwei Autoen.|Autoen|Autos|У нас две машины.|We have two cars.
P|Autos|—|der Lehrer → die ___|Lehrer|Lehrers;Lehreren;Lehrere|учитель → учителя|teacher → teachers
T|Autos|—|das Zimmer → die ___|Zimmer||комната → комнаты|room → rooms
O|Autos|-s|die Kinos — am Wochenende — voll — sein|Die Kinos sind am Wochenende voll.|Am Wochenende sind die Kinos voll.|Кинотеатры — на выходных — полные — быть. — На выходных кинотеатры полные.|The cinemas — at the weekend — full — be. — The cinemas are full at the weekend.
E|Autos|—|Die Messers sind in der Schublade.|Messers|Messer|Ножи в ящике.|The knives are in the drawer.
P|Autos|-s|das Hotel → die ___|Hotels|Hotele;Hotelen;Hoteler|отель → отели|hotel → hotels
T|Autos|-s|das Sofa → die ___|Sofas||диван → диваны|sofa → sofas
P|Autos|—|der Koffer → die ___|Koffer|Koffers;Kofferen;Koffere|чемодан → чемоданы|suitcase → suitcases
O|Autos|—|die Zimmer — hell — sein|Die Zimmer sind hell.||Комнаты — светлые — быть. — Комнаты светлые.|The rooms — bright — be. — The rooms are bright.
"""
TAB = lambda h: table(["Endung", "Singular → Plural"], [["-e (¨)", "der Tisch → die <b>Tische</b> · der Stuhl → die St<b>ü</b>hl<b>e</b>"], ["-n / -en / -nen", "die Lampe → die <b>Lampen</b> · die Frau → die Frau<b>en</b> · die Lehrerin → die Lehrerin<b>nen</b>"], ["-er (¨)", "das Buch → die <b>Bücher</b> · das Kind → die Kind<b>er</b>"], ["-s", "das Auto → die <b>Autos</b> · das Handy → die Handy<b>s</b>"], ["—", "der Lehrer → die Lehrer · das Zimmer → die Zimmer"]])
def B(lang):
    if lang == "ru":
        return ("<p>Во множественном числе артикль всегда <b>die</b>. А окончание бывает разным, поэтому слово учим сразу с формой мн. ч.: der Tisch, -e. "
                "Есть подсказки: die-слова почти всегда <b>-(e)n</b>; das-слова часто <b>-er</b> с Umlaut; der-слова часто <b>-e</b>; иностранные — <b>-s</b>; der- и das-слова на -er, -el, -en — часто без окончания.</p>" + TAB(None),
                ["Множественное число → всегда <b>die</b>.", "die Lampe → Lampe<b>n</b>, die Frau → Frau<b>en</b>.", "das Buch → B<b>ü</b>ch<b>er</b>, der Tisch → Tisch<b>e</b>.", "Auto → Auto<b>s</b>, Lehrer → Lehrer (без изменений)."],
                [("der Tisch → die Tische", "стол → столы"), ("die Lampe → die Lampen", "лампа → лампы"), ("das Buch → die Bücher", "книга → книги"), ("das Auto → die Autos", "машина → машины")],
                ["✗ vier <b>Tischen</b> → ✓ vier <b>Tische</b>", "✗ die <b>Buche</b> → ✓ die <b>Bücher</b>", "✗ zwei <b>Autoen</b> → ✓ zwei <b>Autos</b>", "✗ die <b>Messers</b> → ✓ die <b>Messer</b>"])
    if lang == "de":
        return ("<p>Im Plural ist der Artikel immer <b>die</b>. Die Endungen sind verschieden: -e, -(e)n, -er, -s oder keine. Nomen mit Plural lernen: der Tisch, -e. Tipps: die-Wörter meist -(e)n, das-Wörter oft -er, Fremdwörter -s.</p>" + TAB(None),
                ["Plural → <b>die</b>.", "die-Wörter → -(e)n.", "das-Wörter → oft -er (¨).", "Fremdwörter → -s; der-/das-Wörter auf -er/-el/-en → oft ohne Endung."],
                [("der Tisch → die Tische", ""), ("die Lampe → die Lampen", ""), ("das Buch → die Bücher", ""), ("das Auto → die Autos", "")],
                ["✗ vier <b>Tischen</b> → ✓ vier <b>Tische</b>", "✗ die <b>Buche</b> → ✓ die <b>Bücher</b>", "✗ zwei <b>Autoen</b> → ✓ zwei <b>Autos</b>", "✗ die <b>Messers</b> → ✓ die <b>Messer</b>"])
    return ("<p>In the plural the article is always <b>die</b>. The ending varies, so learn each noun with its plural: der Tisch, -e. "
            "Some hints: die nouns almost always take <b>-(e)n</b>; das nouns often take <b>-er</b> with an Umlaut; der nouns often <b>-e</b>; loanwords <b>-s</b>; der/das nouns ending in -er, -el, -en often take no ending.</p>" + TAB(None),
            ["Plural → always <b>die</b>.", "die Lampe → Lampe<b>n</b>, die Frau → Frau<b>en</b>.", "das Buch → B<b>ü</b>ch<b>er</b>, der Tisch → Tisch<b>e</b>.", "Auto → Auto<b>s</b>, Lehrer → Lehrer (no change)."],
            [("der Tisch → die Tische", "table → tables"), ("die Lampe → die Lampen", "lamp → lamps"), ("das Buch → die Bücher", "book → books"), ("das Auto → die Autos", "car → cars")],
            ["✗ vier <b>Tischen</b> → ✓ vier <b>Tische</b>", "✗ die <b>Buche</b> → ✓ die <b>Bücher</b>", "✗ zwei <b>Autoen</b> → ✓ zwei <b>Autos</b>", "✗ die <b>Messers</b> → ✓ die <b>Messer</b>"])

RULE = rule(ELS, T, "der Tisch → die Tische · das Buch → die Bücher", {l: B(l) for l in ("ru", "de", "en")})
