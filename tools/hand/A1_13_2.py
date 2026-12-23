# A1.13.2 Komparativ: größer als, so … wie
from _lib import rule, note, table

ELS = {
 "als": note("Разные → прилагательное + <b>-er</b> + <b>als</b>: billiger als, schneller als.", "Ungleich → Adjektiv + <b>-er</b> + <b>als</b>: billiger als.", "Different → adjective + <b>-er</b> + <b>als</b>: billiger als, schneller als."),
 "Umlaut": note("Короткие a, o, u часто получают <b>Umlaut</b>: alt → älter, groß → größer, jung → jünger.", "Kurze Adjektive mit a, o, u bekommen oft einen <b>Umlaut</b>: alt → älter, groß → größer.", "Short adjectives with a, o, u often get an <b>Umlaut</b>: alt → älter, groß → größer, jung → jünger."),
 "besser": note("Исключения: gut → <b>besser</b>, viel → <b>mehr</b>, gern → <b>lieber</b>.", "Unregelmäßig: gut → <b>besser</b>, viel → <b>mehr</b>, gern → <b>lieber</b>.", "Irregular: gut → <b>besser</b>, viel → <b>mehr</b>, gern → <b>lieber</b>."),
 "wie": note("Одинаковые → <b>so</b> + прилагательное (без -er) + <b>wie</b>: so groß wie.", "Gleich → <b>so</b> + Adjektiv (ohne -er) + <b>wie</b>: so groß wie.", "The same → <b>so</b> + adjective (no -er) + <b>wie</b>: so groß wie."),
}
T = """
P|als|billig|Der Bus ist ___ als das Taxi.|billiger|billig;billigste;billiges|Автобус дешевле, чем такси.|The bus is cheaper than the taxi.
P|als|als|Das Fahrrad ist langsamer ___ das Auto.|als|wie;dann;so|Велосипед медленнее, чем машина.|The bike is slower than the car.
T|als|schnell|Der Zug ist ___ als der Bus. (schnell)|schneller||Поезд быстрее автобуса.|The train is faster than the bus.
E|als|als|Mein Bruder ist kleiner wie ich.|wie|als|Мой брат ниже меня.|My brother is shorter than me.
P|als|schön|Der Rock ist ___ als die Hose.|schöner|schön;schönste;mehr schön|Юбка красивее, чем брюки.|The skirt is nicer than the trousers.
T|als|teuer|Die Wohnung in Hamburg ist ___ als in Lüneburg. (teuer)|teurer||Квартира в Гамбурге дороже, чем в Люнебурге.|The flat in Hamburg is more expensive than in Lüneburg.
O|als|-er als|Tee 2 € — Kaffee 3 €|Kaffee ist teurer als Tee.||Чай 2 € — кофе 3 €. — Кофе дороже чая.|Tea €2 — coffee €3. — Coffee is more expensive than tea.
E|als|-er als|Der Pullover ist warm als die Jacke.|warm|wärmer|Свитер теплее, чем куртка.|The jumper is warmer than the jacket.
P|als|klein|Meine Wohnung ist ___ als deine.|kleiner|klein;kleine;mehr klein|Моя квартира меньше твоей.|My flat is smaller than yours.
T|als|-er als|Heute ist es kälter ___ gestern.|als||Сегодня холоднее, чем вчера.|It's colder today than yesterday.
P|als|interessant|Das Buch ist ___ als der Film.|interessanter|interessant;mehr interessant;interessante|Книга интереснее фильма.|The book is more interesting than the film.
O|als|-er als|Anna 1,60 m — Tom 1,80 m — Anna|Anna ist kleiner als Tom.||Анна 1,60 — Том 1,80 — Анна. — Анна ниже Тома.|Anna 1.60 m — Tom 1.80 m — Anna. — Anna is shorter than Tom.
T|als|leicht|Deutsch ist ___ als Chinesisch. (leicht)|leichter||Немецкий легче китайского.|German is easier than Chinese.
P|Umlaut|alt|Mein Vater ist ___ als meine Mutter.|älter|alter;älterer;mehr alt|Мой папа старше мамы.|My father is older than my mother.
P|Umlaut|groß|Berlin ist ___ als Hamburg.|größer|großer;größter;mehr groß|Берлин больше Гамбурга.|Berlin is bigger than Hamburg.
T|Umlaut|jung|Meine Schwester ist ___ als ich. (jung)|jünger||Моя сестра младше меня.|My sister is younger than me.
E|Umlaut|warm|Im Juli ist es warmer als im Mai.|warmer|wärmer|В июле теплее, чем в мае.|It's warmer in July than in May.
P|Umlaut|kalt|Im Januar ist es ___ als im März.|kälter|kalter;kältest;mehr kalt|В январе холоднее, чем в марте.|It's colder in January than in March.
T|Umlaut|lang|Der Weg zum Bahnhof ist ___ als zum Markt. (lang)|länger||Дорога к вокзалу длиннее, чем к рынку.|The way to the station is longer than to the market.
O|Umlaut|alt|Oma 80 — Opa 83 — Opa|Opa ist älter als Oma.||Бабушка 80 — дедушка 83 — дедушка. — Дедушка старше бабушки.|Grandma 80 — Grandpa 83 — Grandpa. — Grandpa is older than Grandma.
P|Umlaut|kurz|Der Rock ist ___ als das Kleid.|kürzer|kurzer;kürzester;mehr kurz|Юбка короче платья.|The skirt is shorter than the dress.
E|Umlaut|groß|Unser Garten ist großer als eurer.|großer|größer|Наш сад больше вашего.|Our garden is bigger than yours.
T|Umlaut|alt|Wer ist ___, du oder dein Bruder? (alt)|älter||Кто старше, ты или твой брат?|Who is older, you or your brother?
P|Umlaut|arm|Das Dorf ist ___ als die Stadt.|ärmer|armer;mehr arm;arm|Деревня беднее города.|The village is poorer than the town.
O|Umlaut|groß|Küche 10 m² — Bad 5 m² — die Küche|Die Küche ist größer als das Bad.||Кухня 10 м² — ванная 5 м² — кухня. — Кухня больше ванной.|Kitchen 10 m² — bathroom 5 m² — the kitchen. — The kitchen is bigger than the bathroom.
P|besser|gut|Mein Deutsch ist jetzt ___ als vor einem Jahr.|besser|guter;güter;mehr gut|Мой немецкий сейчас лучше, чем год назад.|My German is better now than a year ago.
P|besser|viel|Er arbeitet ___ als ich.|mehr|vieler;mehrer;viel mehr als|Он работает больше, чем я.|He works more than I do.
T|besser|gern|Ich trinke Tee, aber Kaffee trinke ich ___. (gern)|lieber||Я пью чай, но кофе пью охотнее.|I drink tea, but I prefer coffee.
E|besser|gut|Das Wetter ist heute guter als gestern.|guter|besser|Погода сегодня лучше, чем вчера.|The weather is better today than yesterday.
P|besser|gern|Ich fahre ___ mit dem Rad als mit dem Bus.|lieber|gerner;mehr gern;besser gern|Я охотнее езжу на велосипеде, чем на автобусе.|I'd rather go by bike than by bus.
T|besser|viel|Im Sommer haben wir ___ Zeit als im Winter. (viel)|mehr||Летом у нас больше времени, чем зимой.|We have more time in summer than in winter.
O|besser|gut|Pizza: gut — Pasta: noch besser|Pasta ist besser als Pizza.||Пицца — хорошо, паста — ещё лучше. — Паста лучше пиццы.|Pizza: good — pasta: even better. — Pasta is better than pizza.
E|besser|viel|Anna liest vieler als ich.|vieler|mehr|Анна читает больше меня.|Anna reads more than me.
P|besser|gut|Welcher Laptop ist ___, der alte oder der neue?|besser|guter;gutter;mehr gut|Какой ноутбук лучше, старый или новый?|Which laptop is better, the old one or the new one?
T|besser|gut|Geht es dir heute ___? (gut)|besser||Тебе сегодня лучше?|Are you feeling better today?
O|besser|gern|Tee: gern — Saft: noch lieber|Ich trinke lieber Saft.|Saft trinke ich lieber.|Чай — люблю, сок — ещё больше. — Я лучше выпью сок.|Tea: like — juice: like more. — I prefer juice.
P|besser|viel|Kinder schlafen ___ als Erwachsene.|mehr|vieler;viel;am meisten als|Дети спят больше, чем взрослые.|Children sleep more than adults.
P|wie|so … wie|Tom ist so groß ___ sein Vater.|wie|als;so;dann|Том такой же высокий, как его отец.|Tom is as tall as his father.
P|wie|so … wie|Die Jacke ist so ___ wie der Mantel.|teuer|teurer;teure;am teuersten|Куртка такая же дорогая, как пальто.|The jacket is as expensive as the coat.
T|wie|so … wie|Mein Zimmer ist ___ groß wie dein Zimmer.|so|genauso;ebenso|Моя комната такая же большая, как твоя.|My room is as big as yours.
E|wie|so … wie|Hamburg ist nicht so groß als Berlin.|als|wie|Гамбург не такой большой, как Берлин.|Hamburg isn't as big as Berlin.
O|wie|so … wie|Anna 30 — Ben 30|Anna ist so alt wie Ben.|Ben ist so alt wie Anna.|Анне 30 — Бену 30. — Анна такого же возраста, как Бен.|Anna 30 — Ben 30. — Anna is as old as Ben.
P|wie|nicht so … wie|Der Bus ist nicht so schnell ___ der Zug.|wie|als;so;dass|Автобус не такой быстрый, как поезд.|The bus isn't as fast as the train.
E|wie|so … wie|Das Brot ist so frischer wie gestern.|frischer|frisch|Хлеб такой же свежий, как вчера.|The bread is as fresh as yesterday.
T|wie|so … wie|Er spricht so gut ___ ein Deutscher.|wie||Он говорит так же хорошо, как немец.|He speaks as well as a German.
O|wie|nicht so … wie|Lüneburg klein — Hamburg groß — Lüneburg|Lüneburg ist nicht so groß wie Hamburg.||Люнебург маленький — Гамбург большой — Люнебург. — Люнебург не такой большой, как Гамбург.|Lüneburg small — Hamburg big — Lüneburg. — Lüneburg isn't as big as Hamburg.
P|wie|so … wie|Mein Bruder ist ___ alt wie ich, wir sind Zwillinge.|so|als;wie;mehr|Мой брат того же возраста, что и я, мы близнецы.|My brother is as old as me, we're twins.
T|wie|so … wie|Heute ist es so ___ wie gestern. (kalt)|kalt||Сегодня так же холодно, как вчера.|It's as cold today as yesterday.
T|als|billig|Im Supermarkt ist das Obst ___ als auf dem Markt. (billig)|billiger||В супермаркете фрукты дешевле, чем на рынке.|Fruit is cheaper in the supermarket than at the market.
P|Umlaut|warm|Der Mantel ist ___ als die Jacke.|wärmer|warmer;wärmste;mehr warm|Пальто теплее куртки.|The coat is warmer than the jacket.
E|wie|so … wie|Mein Sohn ist schon so groß als ich.|als|wie|Мой сын уже такой же высокий, как я.|My son is already as tall as me.
P|wie|so … wie|Kochst du so gut ___ deine Mutter?|wie|als;so;dass|Ты готовишь так же хорошо, как твоя мама?|Do you cook as well as your mother?
"""
TAB = lambda h: table(h[:2], [["-er + als", "billig → <b>billiger als</b>"], ["Umlaut", "alt → <b>älter</b> · groß → <b>größer</b> · jung → <b>jünger</b>"], ["gut / viel / gern", "<b>besser</b> · <b>mehr</b> · <b>lieber</b>"], ["so … wie", "Tom ist <b>so groß wie</b> sein Vater."]])
def B(lang):
    t = {"ru": ["Что", "Пример"], "de": ["Was", "Beispiel"], "en": ["What", "Example"]}[lang]
    if lang == "ru":
        return ("<p>Чтобы сказать «больше, дешевле, быстрее, <i>чем</i>», к прилагательному добавляем <b>-er</b>, а «чем» = <b>als</b>: billig → <b>billiger als</b>. "
                "Короткие слова с a, o, u часто получают <b>Umlaut</b> (alt → älter). Исключения: gut → <b>besser</b>, viel → <b>mehr</b>, gern → <b>lieber</b>. "
                "Если одинаково — <b>so</b> + прилагательное без изменений + <b>wie</b>.</p>" + TAB(t),
                ["Разные → <b>-er als</b>: Der Bus ist billig<b>er als</b> das Taxi.", "Одинаковые → <b>so … wie</b>: so groß <b>wie</b>.",
                 "Никаких «mehr schön»: просто schön<b>er</b>.", "alt/groß/jung/kalt/warm/lang/kurz → ä, ö, ü."],
                [("Berlin ist größer als Hamburg.", "Берлин больше Гамбурга."), ("Mein Deutsch ist besser als letztes Jahr.", "Мой немецкий лучше, чем в прошлом году."), ("Ich trinke lieber Tee.", "Я лучше выпью чаю."), ("Tom ist so groß wie sein Vater.", "Том такой же высокий, как его отец.")],
                ["✗ kleiner <b>wie</b> ich → ✓ kleiner <b>als</b> ich", "✗ so groß <b>als</b> → ✓ so groß <b>wie</b>", "✗ <b>guter</b> → ✓ <b>besser</b>", "✗ <b>großer</b> als → ✓ <b>größer</b> als"])
    if lang == "de":
        return ("<p>Ungleich: Adjektiv + <b>-er</b> + <b>als</b>: billig → <b>billiger als</b>. "
                "Kurze Adjektive mit a, o, u bekommen oft einen <b>Umlaut</b> (alt → älter). Unregelmäßig: gut → <b>besser</b>, viel → <b>mehr</b>, gern → <b>lieber</b>. "
                "Gleich: <b>so</b> + Adjektiv + <b>wie</b>.</p>" + TAB(t),
                ["Ungleich → <b>-er als</b>.", "Gleich → <b>so … wie</b>.", "Nicht „mehr schön“, sondern schön<b>er</b>.", "alt/groß/jung/kalt/warm/lang/kurz → ä, ö, ü."],
                [("Berlin ist größer als Hamburg.", ""), ("Mein Deutsch ist besser als letztes Jahr.", ""), ("Ich trinke lieber Tee.", ""), ("Tom ist so groß wie sein Vater.", "")],
                ["✗ kleiner <b>wie</b> ich → ✓ kleiner <b>als</b> ich", "✗ so groß <b>als</b> → ✓ so groß <b>wie</b>", "✗ <b>guter</b> → ✓ <b>besser</b>", "✗ <b>großer</b> als → ✓ <b>größer</b> als"])
    return ("<p>To say \"bigger, cheaper, faster <i>than</i>\", add <b>-er</b> to the adjective; \"than\" = <b>als</b>: billig → <b>billiger als</b>. "
            "Short words with a, o, u often get an <b>Umlaut</b> (alt → älter). Irregular: gut → <b>besser</b>, viel → <b>mehr</b>, gern → <b>lieber</b>. "
            "If they're equal — <b>so</b> + plain adjective + <b>wie</b>.</p>" + TAB(t),
            ["Different → <b>-er als</b>: Der Bus ist billig<b>er als</b> das Taxi.", "The same → <b>so … wie</b>: so groß <b>wie</b>.",
             "No \"mehr schön\" — just schön<b>er</b>.", "alt/groß/jung/kalt/warm/lang/kurz → ä, ö, ü."],
            [("Berlin ist größer als Hamburg.", "Berlin is bigger than Hamburg."), ("Mein Deutsch ist besser als letztes Jahr.", "My German is better than last year."), ("Ich trinke lieber Tee.", "I prefer tea."), ("Tom ist so groß wie sein Vater.", "Tom is as tall as his father.")],
            ["✗ kleiner <b>wie</b> ich → ✓ kleiner <b>als</b> ich", "✗ so groß <b>als</b> → ✓ so groß <b>wie</b>", "✗ <b>guter</b> → ✓ <b>besser</b>", "✗ <b>großer</b> als → ✓ <b>größer</b> als"])

RULE = rule(ELS, T, "Berlin ist größer als Hamburg.", {l: B(l) for l in ("ru", "de", "en")})
