# A2.7.1 Adjektivdeklination nach ein / kein / mein
from _lib import rule, note, table

ELS = {
 "-er": note("Nominativ, мужской род: ein schön<b>er</b> Tag (артикль ein не показывает род — показывает прилагательное).", "Nominativ maskulin: ein schön<b>er</b> Tag (ein zeigt das Genus nicht — das Adjektiv zeigt es).", "Nominative masculine: ein schön<b>er</b> Tag (ein doesn't show the gender — the adjective does)."),
 "-es": note("Средний род, Nominativ и Akkusativ: ein schön<b>es</b> Fest.", "Neutrum, Nominativ und Akkusativ: ein schön<b>es</b> Fest.", "Neuter, nominative and accusative: ein schön<b>es</b> Fest."),
 "-e": note("Женский род, Nominativ и Akkusativ: eine schön<b>e</b> Feier.", "Feminin, Nominativ und Akkusativ: eine schön<b>e</b> Feier.", "Feminine, nominative and accusative: eine schön<b>e</b> Feier."),
 "-en": note("Akkusativ мужского рода, весь Dativ и множественное после kein/mein → <b>-en</b>.", "Akkusativ maskulin, der ganze Dativ und der Plural nach kein/mein → <b>-en</b>.", "Accusative masculine, all of the dative and the plural after kein/mein → <b>-en</b>."),
}
T = """
P|-er|Nom m|Das ist ein schön___ Tag.|er|e;en;es|Это прекрасный день.|It's a lovely day.
P|-er|Nom m|Mein neu___ Kollege kommt aus Polen.|er|e;en;es|Мой новый коллега из Польши.|My new colleague is from Poland.
T|-er|Nom m|Da steht ein alt___ Schrank.|er||Там стоит старый шкаф.|There's an old cupboard there.
E|-er|Nom m|Ein großes Garten ist toll.|großes|großer|Большой сад — это здорово.|A big garden is great.
P|-er|Nom m|Ist das dein neu___ Mantel?|er|en;e;es|Это твоё новое пальто?|Is that your new coat?
T|-er|Nom m|Das ist kein gut___ Plan.|er||Это не хороший план.|That's not a good plan.
P|-er|Nom m|Ein freundlich___ Mann hat mir geholfen.|er|en;e;em|Мне помог дружелюбный мужчина.|A friendly man helped me.
E|-er|Nom m|Mein bester Freund ist ein lustigen Mensch.|lustigen|lustiger|Мой лучший друг — весёлый человек.|My best friend is a funny person.
P|-er|Nom m|Das ist ein teur___ Fernseher.|er|es;en;e|Это дорогой телевизор.|That's an expensive TV.
T|-er|Nom m|Unser klein___ Sohn ist drei.|er||Нашему маленькому сыну три года.|Our little son is three.
P|-es|n|Das ist ein schön___ Fest.|es|e;er;en|Это прекрасный праздник.|It's a lovely party.
P|-es|n|Ich suche ein klein___ Zimmer.|es|en;e;er|Я ищу маленькую комнату.|I'm looking for a small room.
T|-es|n|Wir haben ein neu___ Auto gekauft.|es||Мы купили новую машину.|We bought a new car.
E|-es|n|Sie trägt ein langer Kleid.|langer|langes|На ней длинное платье.|She's wearing a long dress.
P|-es|n|Was für ein Kleid? — Ein lang___ Kleid.|es|en;er;e|Какое платье? — Длинное.|What kind of dress? — A long one.
T|-es|n|Mein alt___ Handy ist kaputt.|es||Мой старый телефон сломался.|My old mobile is broken.
P|-es|n|Das ist kein gut___ Restaurant.|es|er;en;e|Это не хороший ресторан.|That's not a good restaurant.
E|-es|n|Ich habe ein schönen Geschenk bekommen.|schönen|schönes|Я получил красивый подарок.|I got a lovely present.
P|-es|n|Wir wünschen euch ein glücklich___ neues Jahr!|es|en;er;e|Желаем вам счастливого Нового года!|We wish you a happy new year!
T|-es|n|Das Baby hat ein rot___ Gesicht.|es||У малыша красное лицо.|The baby has a red face.
P|-e|f|Das war eine schön___ Feier.|e|er;es;en|Это был прекрасный праздник.|That was a lovely celebration.
P|-e|f|Ich brauche eine neu___ Brille.|e|en;er;es|Мне нужны новые очки.|I need new glasses.
T|-e|f|Meine klein___ Schwester wohnt in Berlin.|e||Моя младшая сестра живёт в Берлине.|My little sister lives in Berlin.
E|-e|f|Sie hat eine großen Familie.|großen|große|У неё большая семья.|She has a big family.
P|-e|f|Das ist keine gut___ Idee.|e|er;es;en|Это не хорошая идея.|That's not a good idea.
T|-e|f|Wir suchen eine billig___ Wohnung.|e||Мы ищем дешёвую квартиру.|We're looking for a cheap flat.
P|-e|f|Hast du eine weiß___ Bluse?|e|en;er;es|У тебя есть белая блузка?|Do you have a white blouse?
E|-e|f|Das ist meine neues Adresse.|neues|neue|Это мой новый адрес.|That's my new address.
P|-e|f|Eine nett___ Nachbarin hat uns Kuchen gebracht.|e|er;en;es|Милая соседка принесла нам пирог.|A nice neighbour brought us cake.
T|-e|f|Ich habe keine gut___ Nachricht.|e||У меня нет хороших новостей.|I have no good news.
P|-en|Akk m|Ich wünsche dir einen schön___ Tag!|en|er;e;es|Желаю тебе хорошего дня!|Have a nice day!
P|-en|Dat|Wir feiern mit einem groß___ Fest.|en|es;em;er|Мы отмечаем это большим праздником.|We're celebrating with a big party.
T|-en|Akk m|Ich habe einen neu___ Job.|en||У меня новая работа.|I have a new job.
E|-en|Akk m|Er trägt einen schwarzer Anzug.|schwarzer|schwarzen|На нём чёрный костюм.|He's wearing a black suit.
P|-en|Dat|Ich wohne in einer klein___ Wohnung.|en|e;er;es|Я живу в маленькой квартире.|I live in a small flat.
T|-en|Dat|Sie spricht mit ihrem neu___ Chef.|en||Она говорит со своим новым начальником.|She's talking to her new boss.
P|-en|Pl|Ich habe keine warm___ Schuhe.|en|e;er;es|У меня нет тёплой обуви.|I don't have any warm shoes.
E|-en|Dat|Wir fahren mit unserem alte Auto.|alte|alten|Мы едем на нашей старой машине.|We're driving our old car.
P|-en|Akk m|Hast du keinen warm___ Pullover?|en|er;e;es|У тебя нет тёплого свитера?|Don't you have a warm jumper?
T|-en|Pl|Meine best___ Freunde kommen zur Party.|en||Мои лучшие друзья придут на вечеринку.|My best friends are coming to the party.
P|-en|Dat|Er wohnt bei einer nett___ Familie.|en|e;er;es|Он живёт у милой семьи.|He lives with a nice family.
E|-en|Akk m|Wir haben einen großer Garten.|großer|großen|У нас большой сад.|We have a big garden.
P|-en|Dat|Ich gratuliere meinem klein___ Bruder.|en|er;em;e|Я поздравляю своего младшего брата.|I'm congratulating my little brother.
T|-en|Akk m|Sie kauft einen rot___ Rock.|en||Она покупает красную юбку.|She's buying a red skirt.
P|-en|Pl|Das sind meine neu___ Kollegen.|en|e;er;es|Это мои новые коллеги.|These are my new colleagues.
O|-er|Nom m|Wie ist der Tag?|Das ist ein schöner Tag.||Какой день? — Это прекрасный день.|What's the day like? — It's a lovely day.
O|-es|n|Was für ein Fest?|Wir feiern ein großes Fest.||Какой праздник? — Мы празднуем большой праздник.|What kind of party? — We're having a big party.
O|-e|f|Was für eine Wohnung?|Ich suche eine kleine Wohnung.||Какую квартиру? — Я ищу маленькую квартиру.|What kind of flat? — I'm looking for a small flat.
O|-en|Akk m|Was für einen Job?|Er hat einen neuen Job.||Какую работу? — У него новая работа.|What kind of job? — He has a new job.
O|-en|Dat|Mit wem sprichst du?|Ich spreche mit meinem neuen Chef.||С кем ты говоришь? — С моим новым начальником.|Who are you talking to? — My new boss.
"""
TAB = lambda: table(["", "m", "f", "n", "Pl."], [["Nom", "ein schön<b>er</b> Tag", "eine schön<b>e</b> Feier", "ein schön<b>es</b> Fest", "meine schön<b>en</b> Feste"],
                                               ["Akk", "einen schön<b>en</b> Tag", "eine schön<b>e</b> Feier", "ein schön<b>es</b> Fest", "meine schön<b>en</b> Feste"],
                                               ["Dat", "einem schön<b>en</b> Tag", "einer schön<b>en</b> Feier", "einem schön<b>en</b> Fest", "meinen schön<b>en</b> Festen"]])
def B(lang):
    if lang == "ru":
        return ("<p>После <b>ein, kein, mein, dein …</b> окончание прилагательного показывает род там, где артикль его не показал. "
                "<b>-er</b> — мужской род Nominativ (ein → не видно, что m), <b>-es</b> — средний род Nom/Akk, <b>-e</b> — женский род Nom/Akk, "
                "во всех остальных случаях — <b>-en</b> (Akk m, весь Dativ, множественное).</p>" + TAB(),
                ["Определи род и падеж: einen Tag → m Akk, einer Feier → f Dat.", "Артикль «короткий» (ein, kein, mein без окончания)? → прилагательное берёт окончание: ein schön<b>er</b> Tag, ein schön<b>es</b> Fest.",
                 "Женский род Nom/Akk → <b>-e</b>: eine schön<b>e</b> Feier.", "Всё остальное → <b>-en</b>: einen schön<b>en</b> Tag, mit einem schön<b>en</b> Fest, meine schön<b>en</b> Feste."],
                [("Das ist ein schöner Tag.", "Это прекрасный день."), ("Ich suche ein kleines Zimmer.", "Я ищу маленькую комнату."),
                 ("Sie hat eine große Familie.", "У неё большая семья."), ("Ich wohne in einer kleinen Wohnung.", "Я живу в маленькой квартире.")],
                ["✗ ein groß<b>es</b> Garten → ✓ ein groß<b>er</b> Garten (der Garten)", "✗ einen schwarz<b>er</b> Anzug → ✓ einen schwarz<b>en</b> Anzug (Akk m)",
                 "✗ eine groß<b>en</b> Familie → ✓ eine groß<b>e</b> Familie", "✗ mit unserem alt<b>e</b> Auto → ✓ mit unserem alt<b>en</b> Auto (Dativ — всегда -en)"])
    if lang == "de":
        return ("<p>Nach <b>ein, kein, mein, dein …</b> zeigt die Adjektivendung das Genus, wo der Artikel es nicht zeigt. "
                "<b>-er</b> — maskulin Nominativ, <b>-es</b> — neutrum Nom/Akk, <b>-e</b> — feminin Nom/Akk, sonst immer <b>-en</b> (Akk m, ganzer Dativ, Plural).</p>" + TAB(),
                ["Bestimme Genus und Kasus: einen Tag → m Akk, einer Feier → f Dat.", "Kurzer Artikel (ein, kein, mein ohne Endung)? → das Adjektiv zeigt das Genus: ein schön<b>er</b> Tag, ein schön<b>es</b> Fest.",
                 "Feminin Nom/Akk → <b>-e</b>: eine schön<b>e</b> Feier.", "Alles andere → <b>-en</b>: einen schön<b>en</b> Tag, mit einem schön<b>en</b> Fest, meine schön<b>en</b> Feste."],
                [("Das ist ein schöner Tag.", ""), ("Ich suche ein kleines Zimmer.", ""), ("Sie hat eine große Familie.", ""), ("Ich wohne in einer kleinen Wohnung.", "")],
                ["✗ ein groß<b>es</b> Garten → ✓ ein groß<b>er</b> Garten (der Garten)", "✗ einen schwarz<b>er</b> Anzug → ✓ einen schwarz<b>en</b> Anzug (Akk m)",
                 "✗ eine groß<b>en</b> Familie → ✓ eine groß<b>e</b> Familie", "✗ mit unserem alt<b>e</b> Auto → ✓ mit unserem alt<b>en</b> Auto (Dativ immer -en)"])
    return ("<p>After <b>ein, kein, mein, dein …</b> the adjective ending shows the gender where the article doesn't. "
            "<b>-er</b> — masculine nominative, <b>-es</b> — neuter nom./acc., <b>-e</b> — feminine nom./acc., otherwise always <b>-en</b> (acc. m, all dative, plural).</p>" + TAB(),
            ["Find gender and case: einen Tag → m acc., einer Feier → f dat.", "Short article (ein, kein, mein with no ending)? → the adjective shows the gender: ein schön<b>er</b> Tag, ein schön<b>es</b> Fest.",
             "Feminine nom./acc. → <b>-e</b>: eine schön<b>e</b> Feier.", "Everything else → <b>-en</b>: einen schön<b>en</b> Tag, mit einem schön<b>en</b> Fest, meine schön<b>en</b> Feste."],
            [("Das ist ein schöner Tag.", "It's a lovely day."), ("Ich suche ein kleines Zimmer.", "I'm looking for a small room."),
             ("Sie hat eine große Familie.", "She has a big family."), ("Ich wohne in einer kleinen Wohnung.", "I live in a small flat.")],
            ["✗ ein groß<b>es</b> Garten → ✓ ein groß<b>er</b> Garten (der Garten)", "✗ einen schwarz<b>er</b> Anzug → ✓ einen schwarz<b>en</b> Anzug (acc. m)",
             "✗ eine groß<b>en</b> Familie → ✓ eine groß<b>e</b> Familie", "✗ mit unserem alt<b>e</b> Auto → ✓ mit unserem alt<b>en</b> Auto (dative is always -en)"])

RULE = rule(ELS, T, "ein schöner Tag · eine schöne Feier · ein schönes Fest", {l: B(l) for l in ("ru", "de", "en")})
