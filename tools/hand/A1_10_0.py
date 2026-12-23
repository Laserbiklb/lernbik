# A1.10.0 Perfekt: haben oder sein
from _lib import rule, note, table

ELS = {
 "haben": note("Большинство глаголов → <b>haben</b>: Ich <b>habe</b> gearbeitet / gegessen / gekauft.", "Die meisten Verben → <b>haben</b>: Ich habe gearbeitet.", "Most verbs → <b>haben</b>: Ich <b>habe</b> gearbeitet / gegessen / gekauft."),
 "sein": note("Движение из А в Б → <b>sein</b>: gehen, fahren, fliegen, kommen, laufen: Ich <b>bin</b> gefahren.", "Bewegung von A nach B → <b>sein</b>: Ich bin gefahren.", "Movement from A to B → <b>sein</b>: gehen, fahren, fliegen, kommen, laufen: Ich <b>bin</b> gefahren."),
 "aufstehen": note("Изменение состояния и bleiben / sein / passieren → тоже <b>sein</b>: Ich bin <b>aufgestanden</b>, eingeschlafen, geblieben.", "Zustandsänderung + bleiben, sein, passieren → <b>sein</b>: Ich bin <b>aufgestanden</b>.", "Change of state, plus bleiben / sein / passieren → also <b>sein</b>: Ich bin <b>aufgestanden</b>, geblieben."),
 "Ende": note("haben / sein на 2-м месте, Partizip II — в самом <b>конце</b> (Ende).", "haben / sein auf Position 2, Partizip II am <b>Ende</b>.", "haben / sein in position 2, the participle at the very <b>end</b> (Ende)."),
}
T = """
P|haben|haben|Ich ___ gestern lange gearbeitet.|habe|bin;hat;ist|Я вчера долго работал.|I worked for a long time yesterday.
P|haben|haben|Wir ___ eine Pizza gegessen.|haben|sind;hat;ist|Мы съели пиццу.|We ate a pizza.
T|haben|haben|___ du den Film gesehen? (haben)|Hast||Ты видел этот фильм?|Have you seen the film?
E|haben|haben|Ich bin Kaffee getrunken.|bin|habe|Я выпил кофе.|I drank coffee.
P|haben|haben|Er ___ seine Mutter angerufen.|hat|ist;habe;hast|Он позвонил маме.|He rang his mother.
T|haben|haben|Am Wochenende ___ wir Fußball gespielt. (haben)|haben||На выходных мы играли в футбол.|We played football at the weekend.
O|haben|haben|gestern — ich — Deutsch lernen|Ich habe gestern Deutsch gelernt.|Gestern habe ich Deutsch gelernt.|Вчера — я — учить немецкий. — Я вчера учил немецкий.|Yesterday — I — learn German. — I learned German yesterday.
E|haben|haben|Sie ist das Buch gelesen.|ist|hat|Она прочитала книгу.|She read the book.
P|haben|haben|___ ihr schon eingekauft?|Habt|Seid;Hat;Haben|Вы уже сходили за покупками?|Have you (all) done the shopping yet?
T|haben|haben|Was ___ du am Sonntag gemacht? (haben)|hast||Что ты делал в воскресенье?|What did you do on Sunday?
P|haben|haben|Ich ___ gut geschlafen.|habe|bin;hat;ist|Я хорошо спал.|I slept well.
O|haben|haben|letzte Woche — wir — eine Wohnung finden|Wir haben letzte Woche eine Wohnung gefunden.|Letzte Woche haben wir eine Wohnung gefunden.|На прошлой неделе — мы — найти квартиру. — На прошлой неделе мы нашли квартиру.|Last week — we — find a flat. — We found a flat last week.
P|haben|haben|Anna ___ mir eine Mail geschrieben.|hat|ist;habe;hast|Анна написала мне письмо.|Anna wrote me an email.
P|sein|sein|Ich ___ mit dem Bus gefahren.|bin|habe;ist;hat|Я поехал на автобусе.|I went by bus.
P|sein|sein|Wir ___ nach Spanien geflogen.|sind|haben;seid;hat|Мы полетели в Испанию.|We flew to Spain.
T|sein|sein|Wann ___ du nach Hause gekommen? (sein)|bist||Когда ты пришёл домой?|When did you come home?
E|sein|sein|Er hat in die Stadt gegangen.|hat|ist|Он пошёл в город.|He went into town.
P|sein|sein|Die Kinder ___ in den Park gelaufen.|sind|haben;ist;hat|Дети побежали в парк.|The children ran to the park.
T|sein|sein|Gestern ___ ich ins Kino gegangen. (sein)|bin||Вчера я ходил в кино.|I went to the cinema yesterday.
O|sein|sein|am Montag — er — nach Berlin fahren|Er ist am Montag nach Berlin gefahren.|Am Montag ist er nach Berlin gefahren.|В понедельник — он — ехать в Берлин. — В понедельник он поехал в Берлин.|On Monday — he — go to Berlin. — He went to Berlin on Monday.
E|sein|sein|Wir haben zu Fuß gegangen.|haben|sind|Мы пошли пешком.|We walked.
P|sein|sein|___ ihr mit dem Zug gekommen?|Seid|Habt;Sind;Ist|Вы приехали на поезде?|Did you (all) come by train?
T|sein|sein|Meine Eltern ___ nach Hamburg umgezogen. (sein)|sind||Мои родители переехали в Гамбург.|My parents moved to Hamburg.
P|sein|sein|Sie ___ schnell nach Hause gelaufen.|ist|hat;bin;habe|Она быстро побежала домой.|She ran home quickly.
O|sein|sein|letztes Jahr — wir — nach Italien reisen|Wir sind letztes Jahr nach Italien gereist.|Letztes Jahr sind wir nach Italien gereist.|В прошлом году — мы — ехать в Италию. — В прошлом году мы ездили в Италию.|Last year — we — travel to Italy. — We travelled to Italy last year.
P|sein|sein|Mein Opa ___ jeden Tag spazieren gegangen.|ist|hat;sind;haben|Мой дедушка каждый день ходил гулять.|My grandad went for a walk every day.
T|haben|haben|Wir ___ gestern Abend Musik gehört. (haben)|haben||Вчера вечером мы слушали музыку.|We listened to music last night.
P|sein|sein|Der Zug ___ pünktlich angekommen.|ist|hat;sind;haben|Поезд прибыл вовремя.|The train arrived on time.
P|aufstehen|sein|Ich ___ heute um sechs aufgestanden.|bin|habe;ist;hat|Я сегодня встал в шесть.|I got up at six today.
P|aufstehen|bleiben|Wir ___ zu Hause geblieben.|sind|haben;seid;hat|Мы остались дома.|We stayed at home.
T|aufstehen|einschlafen|Das Baby ___ endlich eingeschlafen. (sein)|ist||Малыш наконец уснул.|The baby has finally fallen asleep.
E|aufstehen|bleiben|Ich habe zwei Wochen in Polen geblieben.|habe|bin|Я пробыл две недели в Польше.|I stayed in Poland for two weeks.
P|aufstehen|passieren|Was ___ passiert?|ist|hat;bist;habe|Что случилось?|What happened?
T|aufstehen|sein|Ich ___ letztes Jahr in Paris gewesen. (sein)|bin||В прошлом году я был в Париже.|I was in Paris last year.
O|aufstehen|aufwachen|heute — ich — früh aufwachen|Ich bin heute früh aufgewacht.|Heute bin ich früh aufgewacht.|Сегодня — я — рано проснуться. — Сегодня я рано проснулся.|Today — I — wake up early. — I woke up early today.
E|aufstehen|aufstehen|Er hat um sieben aufgestanden.|hat|ist|Он встал в семь.|He got up at seven.
P|aufstehen|bleiben|Wie lange ___ ihr in Wien geblieben?|seid|habt;sind;hat|Как долго вы пробыли в Вене?|How long did you (all) stay in Vienna?
T|aufstehen|einschlafen|Ich ___ vor dem Fernseher eingeschlafen. (sein)|bin||Я уснул перед телевизором.|I fell asleep in front of the TV.
P|aufstehen|sein|___ du schon mal in Hamburg gewesen?|Bist|Hast;Ist;Hat|Ты уже бывал в Гамбурге?|Have you ever been to Hamburg?
O|aufstehen|bleiben|gestern — sie — im Bett bleiben|Sie ist gestern im Bett geblieben.|Gestern ist sie im Bett geblieben.|Вчера — она — остаться в постели. — Вчера она осталась в постели.|Yesterday — she — stay in bed. — She stayed in bed yesterday.
P|aufstehen|aufwachen|Um wie viel Uhr ___ du aufgewacht?|bist|hast;ist;hat|Во сколько ты проснулся?|What time did you wake up?
P|Ende|Partizip am Ende|Ich habe gestern ___.|gekocht|koche;kochen;gekochen|Вчера я готовил.|I cooked yesterday.
O|Ende|Partizip am Ende|haben — ich — am Abend — fernsehen|Ich habe am Abend ferngesehen.|Am Abend habe ich ferngesehen.|Иметь — я — вечером — смотреть ТВ. — Вечером я смотрел телевизор.|Have — I — in the evening — watch TV. — I watched TV in the evening.
E|Ende|Partizip am Ende|Wir haben gestern gearbeiten.|gearbeiten|gearbeitet|Мы вчера работали.|We worked yesterday.
T|Ende|Partizip am Ende|Er ist mit dem Rad zur Arbeit ___. (fahren)|gefahren||Он поехал на работу на велосипеде.|He cycled to work.
O|Ende|Partizip am Ende|sein — wir — am Samstag — in die Stadt — gehen|Wir sind am Samstag in die Stadt gegangen.|Am Samstag sind wir in die Stadt gegangen.|Быть — мы — в субботу — в город — идти. — В субботу мы ходили в город.|Be — we — on Saturday — into town — go. — We went into town on Saturday.
P|Ende|Partizip am Ende|Hast du die Hausaufgaben ___?|gemacht|machst;machen;gemachen|Ты сделал домашнее задание?|Have you done your homework?
T|Ende|Partizip am Ende|Ich habe meine Freundin ___. (besuchen)|besucht||Я навестил подругу.|I visited my friend.
O|Ende|Partizip am Ende|haben — du — den Schlüssel — finden?|Hast du den Schlüssel gefunden?||Иметь — ты — ключ — найти? — Ты нашёл ключ?|Have — you — the key — find? — Did you find the key?
P|Ende|Partizip am Ende|Sie ist um acht ___.|gekommen|kommt;kommen;gekommt|Она пришла в восемь.|She came at eight.
T|Ende|Partizip am Ende|Wir haben im Restaurant ___. (essen)|gegessen||Мы поели в ресторане.|We ate at the restaurant.
"""
TAB = lambda h: table(h[:2], [["haben", "Ich <b>habe</b> gearbeitet. · Wir <b>haben</b> gegessen."], ["sein: A → B", "Ich <b>bin</b> gefahren / gegangen / geflogen / gekommen."], ["sein: aufstehen, einschlafen, bleiben, sein", "Ich <b>bin</b> aufgestanden / geblieben / gewesen."], ["Satz", "Ich <b>habe</b> gestern lange <b>gearbeitet</b>. (Partizip am Ende)"]])
def B(lang):
    t = {"ru": ["Когда", "Пример"], "de": ["Wann", "Beispiel"], "en": ["When", "Example"]}[lang]
    if lang == "ru":
        return ("<p>Perfekt — разговорное прошедшее время: <b>haben</b> или <b>sein</b> (на 2-м месте) + Partizip II (в конце). "
                "Почти все глаголы берут <b>haben</b>. <b>sein</b> берут глаголы движения из точки А в точку Б (gehen, fahren, fliegen, kommen) и изменения состояния (aufstehen, einschlafen, aufwachen), а также bleiben, sein, passieren.</p>" + TAB(t),
                ["По умолчанию → <b>haben</b>.", "Куда-то пошёл / поехал / прилетел → <b>sein</b>.", "Встал, уснул, проснулся, остался, был, случилось → <b>sein</b>.", "Partizip II — в самом конце предложения."],
                [("Ich habe gestern lange gearbeitet.", "Я вчера долго работал."), ("Wir sind nach Spanien geflogen.", "Мы полетели в Испанию."), ("Ich bin um sechs aufgestanden.", "Я встал в шесть."), ("Wir sind zu Hause geblieben.", "Мы остались дома.")],
                ["✗ Ich <b>bin</b> Kaffee getrunken → ✓ Ich <b>habe</b> …", "✗ Er <b>hat</b> in die Stadt gegangen → ✓ Er <b>ist</b> …", "✗ Ich <b>habe</b> zwei Wochen geblieben → ✓ Ich <b>bin</b> …", "✗ Ich habe <b>gearbeitet gestern</b> → ✓ Ich habe gestern <b>gearbeitet</b>"])
    if lang == "de":
        return ("<p>Perfekt = <b>haben</b> oder <b>sein</b> (Position 2) + Partizip II (am Ende). Die meisten Verben → <b>haben</b>. "
                "<b>sein</b>: Bewegung von A nach B (gehen, fahren, fliegen, kommen), Zustandsänderung (aufstehen, einschlafen, aufwachen) und bleiben, sein, passieren.</p>" + TAB(t),
                ["Normalfall → <b>haben</b>.", "A → B → <b>sein</b>.", "aufstehen, einschlafen, bleiben, sein, passieren → <b>sein</b>.", "Partizip II am Ende."],
                [("Ich habe gestern lange gearbeitet.", ""), ("Wir sind nach Spanien geflogen.", ""), ("Ich bin um sechs aufgestanden.", ""), ("Wir sind zu Hause geblieben.", "")],
                ["✗ Ich <b>bin</b> Kaffee getrunken → ✓ Ich <b>habe</b> …", "✗ Er <b>hat</b> in die Stadt gegangen → ✓ Er <b>ist</b> …", "✗ Ich <b>habe</b> zwei Wochen geblieben → ✓ Ich <b>bin</b> …", "✗ Ich habe <b>gearbeitet gestern</b> → ✓ Ich habe gestern <b>gearbeitet</b>"])
    return ("<p>The Perfekt is the spoken past tense: <b>haben</b> or <b>sein</b> (in position 2) + the past participle (at the end). "
            "Almost all verbs take <b>haben</b>. <b>sein</b> is used for movement from A to B (gehen, fahren, fliegen, kommen), changes of state (aufstehen, einschlafen, aufwachen), and bleiben, sein, passieren.</p>" + TAB(t),
            ["Default → <b>haben</b>.", "Went / drove / flew somewhere → <b>sein</b>.", "Got up, fell asleep, woke up, stayed, was, happened → <b>sein</b>.", "The participle goes at the very end."],
            [("Ich habe gestern lange gearbeitet.", "I worked for a long time yesterday."), ("Wir sind nach Spanien geflogen.", "We flew to Spain."), ("Ich bin um sechs aufgestanden.", "I got up at six."), ("Wir sind zu Hause geblieben.", "We stayed at home.")],
            ["✗ Ich <b>bin</b> Kaffee getrunken → ✓ Ich <b>habe</b> …", "✗ Er <b>hat</b> in die Stadt gegangen → ✓ Er <b>ist</b> …", "✗ Ich <b>habe</b> zwei Wochen geblieben → ✓ Ich <b>bin</b> …", "✗ Ich habe <b>gearbeitet gestern</b> → ✓ Ich habe gestern <b>gearbeitet</b>"])

RULE = rule(ELS, T, "Ich habe gearbeitet. · Ich bin gefahren.", {l: B(l) for l in ("ru", "de", "en")})
