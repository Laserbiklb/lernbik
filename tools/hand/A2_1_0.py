# A2.1.0 Perfekt (Wiederholung)
from _lib import rule, note, table

ELS = {
 "haben": note("Большинство глаголов → <b>haben</b> + Partizip II.", "Die meisten Verben → <b>haben</b> + Partizip II.", "Most verbs → <b>haben</b> + Partizip II."),
 "sein": note("Движение (gehen, fahren, kommen) и изменение состояния (aufstehen, werden), а также sein, bleiben → <b>sein</b>.", "Bewegung (gehen, fahren, kommen), Zustandswechsel (aufstehen, werden), sein, bleiben → <b>sein</b>.", "Movement (gehen, fahren, kommen), change of state (aufstehen, werden), sein, bleiben → <b>sein</b>."),
 "-t": note("Правильные глаголы: ge- … <b>-t</b>: gemacht, gelernt, gekauft.", "Regelmäßige Verben: ge- … <b>-t</b>: gemacht, gelernt, gekauft.", "Regular verbs: ge- … <b>-t</b>: gemacht, gelernt, gekauft."),
 "-en": note("Неправильные глаголы: ge- … <b>-en</b>, часто другая гласная: gegessen, getrunken, geschrieben.", "Unregelmäßige Verben: ge- … <b>-en</b>, oft mit Vokalwechsel: gegessen, getrunken, geschrieben.", "Irregular verbs: ge- … <b>-en</b>, often with a vowel change: gegessen, getrunken, geschrieben."),
 "Ende": note("haben / sein — на 2-м месте, <b>Partizip II — в конце</b>.", "haben / sein auf Platz 2, <b>Partizip II am Ende</b>.", "haben / sein in position 2, <b>Partizip II at the end</b>."),
}
T = """
P|haben|studieren|Ich ___ in Kiew studiert.|habe|bin;hat;habt|Я учился в Киеве.|I studied in Kyiv.
P|haben|essen|Wir ___ schon gegessen.|haben|sind;hat;habt|Мы уже поели.|We've already eaten.
T|haben|machen|Was ___ du am Wochenende gemacht?|hast||Что ты делал на выходных?|What did you do at the weekend?
E|haben|arbeiten|Er ist zehn Jahre als Koch gearbeitet.|ist|hat|Он десять лет работал поваром.|He worked as a cook for ten years.
P|haben|kaufen|Sie ___ ein neues Handy gekauft.|hat|ist;haben;hast|Она купила новый телефон.|She bought a new mobile.
T|haben|schlafen|Ich ___ heute gut geschlafen.|habe||Сегодня я хорошо спал.|I slept well last night.
P|haben|sehen|___ ihr den Film schon gesehen?|Habt|Seid;Hat;Haben|Вы уже видели этот фильм?|Have you seen the film yet?
E|haben|treffen|Gestern bin ich meine Freundin getroffen.|bin|habe|Вчера я встретил подругу.|I met my friend yesterday.
P|haben|lesen|Die Kinder ___ ein Buch gelesen.|haben|sind;hat;habt|Дети прочитали книгу.|The children read a book.
T|haben|spielen|Wir ___ den ganzen Tag Fußball gespielt.|haben||Мы весь день играли в футбол.|We played football all day.
P|sein|kommen|Ich ___ 2022 nach Deutschland gekommen.|bin|habe;ist;bist|Я приехал в Германию в 2022 году.|I came to Germany in 2022.
P|sein|fahren|Wir ___ mit dem Zug nach Hamburg gefahren.|sind|haben;ist;seid|Мы поехали в Гамбург на поезде.|We went to Hamburg by train.
T|sein|aufstehen|Heute ___ ich um sechs aufgestanden.|bin||Сегодня я встал в шесть.|Today I got up at six.
E|sein|gehen|Am Sonntag haben wir spazieren gegangen.|haben|sind|В воскресенье мы ходили гулять.|On Sunday we went for a walk.
P|sein|bleiben|Gestern ___ sie zu Hause geblieben.|ist|hat;sind;bist|Вчера она осталась дома.|Yesterday she stayed at home.
T|sein|fliegen|___ du schon mal nach Spanien geflogen?|Bist||Ты когда-нибудь летал в Испанию?|Have you ever flown to Spain?
P|sein|werden|Mein Sohn ___ Arzt geworden.|ist|hat;wird;sind|Мой сын стал врачом.|My son became a doctor.
E|sein|umziehen|Wir haben letztes Jahr umgezogen.|haben|sind|Мы переехали в прошлом году.|We moved last year.
P|sein|sein|Ich ___ noch nie in Berlin gewesen.|bin|habe;bist;ist|Я ещё ни разу не был в Берлине.|I've never been to Berlin.
T|sein|laufen|Er ___ zum Bahnhof gelaufen.|ist||Он побежал на вокзал.|He ran to the station.
P|-t|machen|Was hast du gestern ___?|gemacht|gemachen;machte;macht|Что ты делал вчера?|What did you do yesterday?
P|-t|kaufen|Ich habe Brot ___.|gekauft|gekaufen;kaufte;kauft|Я купил хлеба.|I bought some bread.
T|-t|lernen|Wir haben viel ___. (lernen)|gelernt||Мы многому научились.|We learned a lot.
E|-t|arbeiten|Sie hat gestern lange gearbeiten.|gearbeiten|gearbeitet|Она вчера долго работала.|She worked late yesterday.
P|-t|wohnen|Ich habe drei Jahre in Polen ___.|gewohnt|gewohnen;wohnte;wohnt|Я три года жил в Польше.|I lived in Poland for three years.
T|-t|spielen|Die Kinder haben im Garten ___. (spielen)|gespielt||Дети играли в саду.|The children played in the garden.
P|-t|kochen|Wer hat heute ___?|gekocht|gekochen;kochte;kocht|Кто сегодня готовил?|Who cooked today?
E|-t|fragen|Ich habe den Lehrer gefragen.|gefragen|gefragt|Я спросил учителя.|I asked the teacher.
P|-t|warten|Wir haben lange ___.|gewartet|gewarten;gewart;wartet|Мы долго ждали.|We waited a long time.
T|-t|hören|Hast du das ___? (hören)|gehört||Ты это слышал?|Did you hear that?
P|-en|essen|Was hast du zum Frühstück ___?|gegessen|geesst;gegesst;essen|Что ты ел на завтрак?|What did you have for breakfast?
P|-en|trinken|Ich habe zu viel Kaffee ___.|getrunken|getrinkt;getrinken;getrankt|Я выпил слишком много кофе.|I've drunk too much coffee.
T|-en|schreiben|Er hat mir eine E-Mail ___. (schreiben)|geschrieben||Он написал мне письмо.|He wrote me an email.
E|-en|sehen|Ich habe den Film schon gesieht.|gesieht|gesehen|Я уже видел этот фильм.|I've already seen the film.
P|-en|lesen|Hast du die Zeitung ___?|gelesen|gelest;geliest;lesen|Ты прочитал газету?|Have you read the paper?
T|-en|finden|Ich habe meinen Schlüssel ___. (finden)|gefunden||Я нашёл свой ключ.|I've found my key.
P|-en|sprechen|Wir haben am Telefon lange ___.|gesprochen|gesprecht;gesprechen;gesprach|Мы долго разговаривали.|We talked for a long time.
E|-en|nehmen|Sie hat ein Taxi genehmt.|genehmt|genommen|Она взяла такси.|She took a taxi.
P|-en|helfen|Er hat mir sehr ___.|geholfen|gehelft;gehilft;geholft|Он мне очень помог.|He helped me a lot.
T|-en|treffen|Wir haben uns im Café ___. (treffen)|getroffen||Мы встретились в кафе.|We met at the café.
O|Ende|Perfekt|Gestern: Pizza essen|Gestern habe ich Pizza gegessen.|Ich habe gestern Pizza gegessen.|Вчера: есть пиццу. — Вчера я ел пиццу.|Yesterday: eat pizza. — Yesterday I ate pizza.
O|Ende|Perfekt|2022: nach Deutschland kommen|Ich bin 2022 nach Deutschland gekommen.|2022 bin ich nach Deutschland gekommen.|2022: приехать в Германию. — Я приехал в Германию в 2022 году.|2022: come to Germany. — I came to Germany in 2022.
O|Ende|Perfekt|Am Wochenende: Freunde treffen|Am Wochenende habe ich Freunde getroffen.|Ich habe am Wochenende Freunde getroffen.|На выходных: встреча с друзьями. — На выходных я встретился с друзьями.|At the weekend: meet friends. — At the weekend I met friends.
O|Ende|Perfekt|Heute Morgen: früh aufstehen|Heute Morgen bin ich früh aufgestanden.|Ich bin heute Morgen früh aufgestanden.|Сегодня утром: рано встать. — Сегодня утром я рано встал.|This morning: get up early. — This morning I got up early.
O|Ende|Perfekt|Frage: Was machen? (gestern)|Was hast du gestern gemacht?||Вопрос: что делать? (вчера) — Что ты делал вчера?|Question: what did you do? (yesterday) — What did you do yesterday?
O|Ende|Perfekt|Im Urlaub: viel schwimmen|Im Urlaub sind wir viel geschwommen.|Wir sind im Urlaub viel geschwommen.|В отпуске: много плавать. — В отпуске мы много плавали.|On holiday: swim a lot. — On holiday we swam a lot.
O|Ende|Perfekt|Frage: Schon mal in Wien sein?|Bist du schon mal in Wien gewesen?||Вопрос: бывал в Вене? — Ты когда-нибудь был в Вене?|Question: ever been to Vienna? — Have you ever been to Vienna?
O|Ende|Perfekt|In Kiew: Deutsch lernen|Ich habe in Kiew Deutsch gelernt.|In Kiew habe ich Deutsch gelernt.;Ich habe Deutsch in Kiew gelernt.|В Киеве: учить немецкий. — Я учил немецкий в Киеве.|In Kyiv: learn German. — I learned German in Kyiv.
P|Ende|Perfekt|Ich habe gestern einen Brief ___.|geschrieben|schreiben;schrieb;geschreibt|Вчера я написал письмо.|I wrote a letter yesterday.
T|Ende|Perfekt|Wir sind am Samstag ins Kino ___. (gehen)|gegangen||В субботу мы ходили в кино.|We went to the cinema on Saturday.
"""
TAB = lambda h: table(h[:3], [["Ich", "<b>habe</b> in Kiew", "<b>studiert</b>."], ["Ich", "<b>bin</b> nach Deutschland", "<b>gekommen</b>."], ["Wir", "<b>haben</b> Pizza", "<b>gegessen</b>."]])
def B(lang):
    t = {"ru": ["Кто", "haben / sein …", "Partizip II в конце"], "de": ["Wer", "haben / sein …", "Partizip II am Ende"], "en": ["Who", "haben / sein …", "Partizip II at the end"]}[lang]
    if lang == "ru":
        return ("<p>О прошлом в разговоре говорят в <b>Perfekt</b>: <b>haben</b> или <b>sein</b> на 2-м месте + <b>Partizip II</b> в конце (Ende). "
                "<b>sein</b> — с глаголами движения (gehen, fahren, kommen, fliegen) и изменения состояния (aufstehen, werden), а также sein и bleiben; остальные — с <b>haben</b>. "
                "Partizip II: правильные ge- … <b>-t</b> (gemacht), неправильные ge- … <b>-en</b> (gegessen), их надо учить.</p>" + TAB(t),
                ["Движение из точки А в точку Б или изменение состояния? → <b>sein</b>. Иначе → <b>haben</b>.", "haben / sein — в нужной форме на 2-е место: ich habe, du hast, er hat …",
                 "Partizip II — в самый конец: Ich habe Pizza <b>gegessen</b>.", "Правильный глагол → ge…<b>t</b>; неправильный → ge…<b>en</b>."],
                [("Ich habe in Kiew studiert.", "Я учился в Киеве."), ("Ich bin 2022 nach Deutschland gekommen.", "Я приехал в Германию в 2022 году."),
                 ("Wir haben schon gegessen.", "Мы уже поели."), ("Heute bin ich früh aufgestanden.", "Сегодня я рано встал.")],
                ["✗ Wir <b>haben</b> spazieren gegangen → ✓ Wir <b>sind</b> … gegangen", "✗ Er <b>ist</b> gearbeitet → ✓ Er <b>hat</b> gearbeitet",
                 "✗ ge<b>sieht</b> → ✓ ge<b>sehen</b>", "✗ Ich habe gegessen Pizza → ✓ Ich habe Pizza <b>gegessen</b>"])
    if lang == "de":
        return ("<p>Über die Vergangenheit spricht man meist im <b>Perfekt</b>: <b>haben</b> oder <b>sein</b> auf Platz 2 + <b>Partizip II</b> am Ende. "
                "<b>sein</b> bei Bewegung (gehen, fahren, kommen, fliegen), Zustandswechsel (aufstehen, werden) sowie sein und bleiben; sonst <b>haben</b>. "
                "Partizip II: regelmäßig ge- … <b>-t</b> (gemacht), unregelmäßig ge- … <b>-en</b> (gegessen).</p>" + TAB(t),
                ["Bewegung von A nach B oder Zustandswechsel? → <b>sein</b>. Sonst → <b>haben</b>.", "haben / sein konjugiert auf Platz 2: ich habe, du hast, er hat …",
                 "Partizip II ganz ans Ende: Ich habe Pizza <b>gegessen</b>.", "Regelmäßig → ge…<b>t</b>; unregelmäßig → ge…<b>en</b>."],
                [("Ich habe in Kiew studiert.", ""), ("Ich bin 2022 nach Deutschland gekommen.", ""), ("Wir haben schon gegessen.", ""), ("Heute bin ich früh aufgestanden.", "")],
                ["✗ Wir <b>haben</b> spazieren gegangen → ✓ Wir <b>sind</b> … gegangen", "✗ Er <b>ist</b> gearbeitet → ✓ Er <b>hat</b> gearbeitet",
                 "✗ ge<b>sieht</b> → ✓ ge<b>sehen</b>", "✗ Ich habe gegessen Pizza → ✓ Ich habe Pizza <b>gegessen</b>"])
    return ("<p>In speech the past is usually the <b>Perfekt</b>: <b>haben</b> or <b>sein</b> in position 2 + <b>Partizip II</b> at the end (Ende). "
            "<b>sein</b> with verbs of movement (gehen, fahren, kommen, fliegen), change of state (aufstehen, werden), plus sein and bleiben; everything else takes <b>haben</b>. "
            "Partizip II: regular ge- … <b>-t</b> (gemacht), irregular ge- … <b>-en</b> (gegessen) — learn those.</p>" + TAB(t),
            ["Movement from A to B or a change of state? → <b>sein</b>. Otherwise → <b>haben</b>.", "haben / sein, conjugated, in position 2: ich habe, du hast, er hat …",
             "Partizip II right at the end: Ich habe Pizza <b>gegessen</b>.", "Regular verb → ge…<b>t</b>; irregular → ge…<b>en</b>."],
            [("Ich habe in Kiew studiert.", "I studied in Kyiv."), ("Ich bin 2022 nach Deutschland gekommen.", "I came to Germany in 2022."),
             ("Wir haben schon gegessen.", "We've already eaten."), ("Heute bin ich früh aufgestanden.", "Today I got up early.")],
            ["✗ Wir <b>haben</b> spazieren gegangen → ✓ Wir <b>sind</b> … gegangen", "✗ Er <b>ist</b> gearbeitet → ✓ Er <b>hat</b> gearbeitet",
             "✗ ge<b>sieht</b> → ✓ ge<b>sehen</b>", "✗ Ich habe gegessen Pizza → ✓ Ich habe Pizza <b>gegessen</b>"])

RULE = rule(ELS, T, "Ich bin 2022 nach Deutschland gekommen.", {l: B(l) for l in ("ru", "de", "en")})
