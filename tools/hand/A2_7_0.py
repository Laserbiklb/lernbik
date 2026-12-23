# A2.7.0 Datum (Wiederholung)
from _lib import rule, note, table

ELS = {
 "am": note("Когда? → <b>am</b> + число на <b>-ten</b> (1–19): am zweiten Mai.", "Wann? → <b>am</b> + Zahl auf <b>-ten</b> (1–19): am zweiten Mai.", "When? → <b>am</b> + number in <b>-ten</b> (1–19): am zweiten Mai."),
 "-sten": note("С 20 и дальше — <b>-sten</b>: am zwanzig<b>sten</b>, am einunddreißig<b>sten</b>.", "Ab 20 — <b>-sten</b>: am zwanzig<b>sten</b>, am einunddreißig<b>sten</b>.", "From 20 on — <b>-sten</b>: am zwanzig<b>sten</b>, am einunddreißig<b>sten</b>."),
 "der": note("Какое сегодня число? → Heute ist <b>der</b> … <b>-te</b>: der dritte Mai.", "Welches Datum ist heute? → Heute ist <b>der</b> … <b>-te</b>: der dritte Mai.", "What's the date? → Heute ist <b>der</b> … <b>-te</b>: der dritte Mai."),
 "erste": note("Особые формы: <b>erste</b>, dritte, siebte, achte (не einte, dreite; siebente тоже правильно, но реже).", "Besondere Formen: <b>erste</b>, dritte, siebte, achte.", "Special forms: <b>erste</b>, dritte, siebte, achte (not einte, dreite)."),
 "vom": note("С … по … → <b>vom</b> … <b>bis zum</b> … -ten.", "Von … bis … → <b>vom</b> … <b>bis zum</b> … -ten.", "From … to … → <b>vom</b> … <b>bis zum</b> … -ten."),
}
T = """
P|am|2.|Mein Geburtstag ist am ___ Mai. (2.)|zweiten|zweite;zweiter;zweitsten|Мой день рождения второго мая.|My birthday is on the second of May.
P|am|4.|Der Termin ist am ___ Juni. (4.)|vierten|vierte;viersten;vier|Встреча четвёртого июня.|The appointment is on the fourth of June.
T|am|5.|Wir fliegen am ___ August. (5.)|fünften||Мы летим пятого августа.|We're flying on the fifth of August.
E|am|10.|Der Kurs beginnt am zehnte Oktober.|zehnte|zehnten|Курс начинается десятого октября.|The course starts on the tenth of October.
P|am|12.|Die Party ist am ___ Juli. (12.)|zwölften|zwölfte;zwölfsten;zwölfen|Вечеринка двенадцатого июля.|The party is on the twelfth of July.
T|am|6.|Am ___ Januar haben wir frei. (6.)|sechsten||Шестого января у нас выходной.|We have the sixth of January off.
P|am|9.|Ich habe am ___ September Urlaub. (9.)|neunten|neunte;neunsten;neuntem|Девятого сентября у меня отпуск.|I'm on holiday on the ninth of September.
E|am|15.|Wir ziehen am fünfzehnsten März um.|fünfzehnsten|fünfzehnten|Мы переезжаем пятнадцатого марта.|We're moving on the fifteenth of March.
T|am|11.|Das Fest ist am ___ November. (11.)|elften||Праздник одиннадцатого ноября.|The festival is on the eleventh of November.
P|am|Wann?|___ wievielten ist das Konzert? — Am vierten.|Am|Der;Den;Im|Какого числа концерт? — Четвёртого.|What date is the concert? — On the fourth.
P|-sten|20.|Mein Bruder kommt am ___ April. (20.)|zwanzigsten|zwanzigten;zwanzigste;zwanzigen|Брат приезжает двадцатого апреля.|My brother is coming on the twentieth of April.
P|-sten|24.|Weihnachten feiern wir am ___ Dezember. (24.)|vierundzwanzigsten|vierundzwanzigten;vierundzwanzigste;vierundzwanzig|Рождество мы празднуем двадцать четвёртого декабря.|We celebrate Christmas on the twenty-fourth of December.
T|-sten|31.|Silvester ist am ___ Dezember. (31.)|einunddreißigsten||Новый год (Сильвестр) — тридцать первого декабря.|New Year's Eve is on the thirty-first of December.
E|-sten|25.|Sie hat am fünfundzwanzigten Juni Geburtstag.|fünfundzwanzigten|fünfundzwanzigsten|У неё день рождения двадцать пятого июня.|Her birthday is on the twenty-fifth of June.
P|-sten|30.|Die Miete muss bis zum ___ bezahlt sein. (30.)|dreißigsten|dreißigten;dreißigste;dreißig|Аренду нужно оплатить до тридцатого.|The rent has to be paid by the thirtieth.
T|-sten|21.|Der Sommer beginnt am ___ Juni. (21.)|einundzwanzigsten||Лето начинается двадцать первого июня.|Summer starts on the twenty-first of June.
P|-sten|28.|Wir heiraten am ___ Mai. (28.)|achtundzwanzigsten|achtundzwanzigten;achtundzwanzigste;achtundzwanzig|Мы женимся двадцать восьмого мая.|We're getting married on the twenty-eighth of May.
E|-sten|23.|Das Praktikum endet am dreiundzwanzigten Juli.|dreiundzwanzigten|dreiundzwanzigsten|Практика заканчивается двадцать третьего июля.|The internship ends on the twenty-third of July.
T|-sten|26.|Am ___ Dezember besuchen wir Oma. (26.)|sechsundzwanzigsten||Двадцать шестого декабря мы навещаем бабушку.|On the twenty-sixth of December we visit grandma.
P|-sten|22.|Die Prüfung ist am ___ Februar. (22.)|zweiundzwanzigsten|zweiundzwanzigten;zweiundzwanzigste;zweiundzwanzig|Экзамен двадцать второго февраля.|The exam is on the twenty-second of February.
P|der|3.|Heute ist der ___ Mai. (3.)|dritte|dritten;dreite;dritter|Сегодня третье мая.|Today is the third of May.
P|der|14.|Welches Datum ist heute? — Der ___ Februar. (14.)|vierzehnte|vierzehnten;vierzehnste;vierzehn|Какое сегодня число? — Четырнадцатое февраля.|What's the date today? — The fourteenth of February.
T|der|1.|Heute ist der ___ Januar. (1.)|erste||Сегодня первое января.|Today is the first of January.
E|der|20.|Morgen ist der zwanzigsten März.|zwanzigsten|zwanzigste|Завтра двадцатое марта.|Tomorrow is the twentieth of March.
P|der|10.|Heute ist ___ zehnte Oktober.|der|am;den;dem|Сегодня десятое октября.|Today is the tenth of October.
T|der|25.|Heute ist der ___ Dezember — Weihnachten! (25.)|fünfundzwanzigste||Сегодня двадцать пятое декабря — Рождество!|Today is the twenty-fifth of December — Christmas!
P|der|8.|Gestern war der ___ März. (8.)|achte|achtte;achten;achtste|Вчера было восьмое марта.|Yesterday was the eighth of March.
E|der|5.|Heute ist am fünfte Juni.|am|der|Сегодня пятое июня.|Today is the fifth of June.
T|der|Datum|Welches Datum ist heute? — Heute ist ___ zwölfte April.|der||Какое сегодня число? — Двенадцатое апреля.|What's the date today? — The twelfth of April.
P|der|30.|Heute ist der ___ September. (30.)|dreißigste|dreißigsten;dreißigte;dreißig|Сегодня тридцатое сентября.|Today is the thirtieth of September.
P|erste|1.|Der Kurs beginnt am ___ März. (1.)|ersten|einten;erste;einsten|Курс начинается первого марта.|The course starts on the first of March.
P|erste|3.|Wir treffen uns am ___ Juli. (3.)|dritten|dreiten;dritte;dreisten|Мы встречаемся третьего июля.|We're meeting on the third of July.
T|erste|7.|Am ___ August fliegen wir nach Hause. (7.)|siebten|siebenten|Седьмого августа мы летим домой.|On the seventh of August we're flying home.
E|erste|1.|Am einten Mai ist ein Feiertag.|einten|ersten|Первое мая — праздник.|The first of May is a public holiday.
P|erste|8.|Der Arzttermin ist am ___ November. (8.)|achten|achtten;achte;achtsten|Приём у врача восьмого ноября.|The doctor's appointment is on the eighth of November.
T|erste|3.|Heute ist der ___ Oktober — Tag der Deutschen Einheit. (3.)|dritte||Сегодня третье октября — День германского единства.|Today is the third of October — German Unity Day.
E|erste|3.|Mein Sohn hat am dreiten April Geburtstag.|dreiten|dritten|У сына день рождения третьего апреля.|My son's birthday is on the third of April.
P|erste|7.|Heute ist der ___ Mai. (7.)|siebte|siebten;siebtste;siebenste|Сегодня седьмое мая.|Today is the seventh of May.
T|erste|1.|Am ___ jedes Monats bekomme ich mein Gehalt. (1.)|ersten||Первого числа каждого месяца я получаю зарплату.|I get my salary on the first of every month.
P|erste|1.|Der ___ April ist ein Sonntag. (1.)|erste|ersten;einte;einste|Первое апреля — воскресенье.|The first of April is a Sunday.
P|vom|1.–5.|Ich habe ___ ersten bis zum fünften Mai Urlaub.|vom|am;von;im|У меня отпуск с первого по пятое мая.|I'm on holiday from the first to the fifth of May.
P|vom|10.–20.|Der Kurs dauert vom zehnten bis ___ zwanzigsten Juni.|zum|am;bis;zu|Курс длится с десятого по двадцатое июня.|The course runs from the tenth to the twentieth of June.
T|vom|3.–8.|Die Praxis ist ___ dritten bis zum achten Juli geschlossen.|vom||Практика закрыта с третьего по восьмое июля.|The practice is closed from the third to the eighth of July.
E|vom|2.–9.|Wir sind von zweiten bis zum neunten in Italien.|von|vom|Мы в Италии со второго по девятое.|We're in Italy from the second to the ninth.
P|vom|15.–30.|Vom fünfzehnten bis zum ___ arbeite ich nachts. (30.)|dreißigsten|dreißigste;dreißigten;dreißig|С пятнадцатого по тридцатое я работаю ночью.|From the fifteenth to the thirtieth I work nights.
T|vom|1.–14.|Die Ferien sind vom ersten bis ___ vierzehnten August.|zum||Каникулы с первого по четырнадцатое августа.|The holidays are from the first to the fourteenth of August.
O|vom|vom … bis zum|Urlaub: 1. bis 10. Mai|Ich habe vom ersten bis zum zehnten Mai Urlaub.|Vom ersten bis zum zehnten Mai habe ich Urlaub.;Ich habe Urlaub vom ersten bis zum zehnten Mai.|Отпуск: с 1 по 10 мая. — У меня отпуск с первого по десятое мая.|Holiday: 1st to 10th May. — I'm on holiday from the first to the tenth of May.
O|am|am … -ten|Geburtstag: 6. Juli|Mein Geburtstag ist am sechsten Juli.|Am sechsten Juli ist mein Geburtstag.|День рождения: 6 июля. — Мой день рождения шестого июля.|Birthday: 6th July. — My birthday is on the sixth of July.
O|der|der … -te|Heute: 2. März|Heute ist der zweite März.||Сегодня 2 марта. — Сегодня второе марта.|Today: 2nd March. — Today is the second of March.
O|-sten|am … -sten|Hochzeit: 27. August|Wir heiraten am siebenundzwanzigsten August.|Am siebenundzwanzigsten August heiraten wir.|Свадьба: 27 августа. — Мы женимся двадцать седьмого августа.|Wedding: 27th August. — We're getting married on the twenty-seventh of August.
"""
TAB = lambda h: table(h, [["1", "der <b>erste</b>", "am <b>ersten</b>"], ["2", "der zweite", "am zweiten"], ["3", "der <b>dritte</b>", "am <b>dritten</b>"], ["7", "der <b>siebte</b>", "am <b>siebten</b>"],
                          ["8", "der <b>achte</b>", "am <b>achten</b>"], ["19", "der neunzehnte", "am neunzehnten"], ["20", "der zwanzig<b>ste</b>", "am zwanzig<b>sten</b>"], ["31", "der einunddreißig<b>ste</b>", "am einunddreißig<b>sten</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p>Даты говорят порядковым числом. 1–19: число + <b>-te</b> / <b>-ten</b>; с 20: число + <b>-ste</b> / <b>-sten</b>. "
                "«Какое сегодня число?» — Heute ist <b>der</b> dritte Mai (окончание -te). «Когда?» — <b>am</b> dritten Mai (окончание -ten, ведь после am — Dativ). "
                "«С … по …» — <b>vom</b> ersten <b>bis zum</b> fünften. Особые формы: <b>erste</b>, dritte, siebte, achte.</p>" + TAB(["", "Какое число?", "Когда?"]),
                ["Вопрос «когда?» → <b>am</b> … -ten / -sten: am zweiten, am zwanzigsten.", "Вопрос «какое число?» → <b>der</b> … -te / -ste: der zweite, der zwanzigste.",
                 "До 19 — <b>-ten</b>, с 20 — <b>-sten</b>.", "Запомни: <b>erste</b>, dritte, siebte, achte. Промежуток: <b>vom</b> … <b>bis zum</b> …"],
                [("Heute ist der dritte Mai.", "Сегодня третье мая."), ("Mein Geburtstag ist am zwanzigsten Juni.", "Мой день рождения двадцатого июня."),
                 ("Am ersten Mai ist ein Feiertag.", "Первое мая — праздник."), ("Ich habe vom ersten bis zum fünften Urlaub.", "У меня отпуск с первого по пятое.")],
                ["✗ am <b>zehnte</b> → ✓ am <b>zehnten</b>", "✗ am fünfundzwanzig<b>ten</b> → ✓ am fünfundzwanzig<b>sten</b>", "✗ am <b>einten</b> / <b>dreiten</b> → ✓ am <b>ersten</b> / <b>dritten</b>", "✗ Heute ist <b>am</b> fünfte Juni → ✓ Heute ist <b>der</b> fünfte Juni"])
    if lang == "de":
        return ("<p>Ein Datum sagt man mit Ordinalzahlen. 1–19: Zahl + <b>-te</b> / <b>-ten</b>; ab 20: Zahl + <b>-ste</b> / <b>-sten</b>. "
                "„Welches Datum ist heute?“ — Heute ist <b>der</b> dritte Mai. „Wann?“ — <b>am</b> dritten Mai (nach am: Dativ, -ten). "
                "„Von … bis …“ — <b>vom</b> ersten <b>bis zum</b> fünften. Besondere Formen: <b>erste</b>, dritte, siebte, achte.</p>" + TAB(["", "Welches Datum?", "Wann?"]),
                ["Frage „Wann?“ → <b>am</b> … -ten / -sten: am zweiten, am zwanzigsten.", "Frage „Welches Datum?“ → <b>der</b> … -te / -ste: der zweite, der zwanzigste.",
                 "Bis 19 <b>-ten</b>, ab 20 <b>-sten</b>.", "Merke: <b>erste</b>, dritte, siebte, achte. Zeitraum: <b>vom</b> … <b>bis zum</b> …"],
                [("Heute ist der dritte Mai.", ""), ("Mein Geburtstag ist am zwanzigsten Juni.", ""), ("Am ersten Mai ist ein Feiertag.", ""), ("Ich habe vom ersten bis zum fünften Urlaub.", "")],
                ["✗ am <b>zehnte</b> → ✓ am <b>zehnten</b>", "✗ am fünfundzwanzig<b>ten</b> → ✓ am fünfundzwanzig<b>sten</b>", "✗ am <b>einten</b> / <b>dreiten</b> → ✓ am <b>ersten</b> / <b>dritten</b>", "✗ Heute ist <b>am</b> fünfte Juni → ✓ Heute ist <b>der</b> fünfte Juni"])
    return ("<p>Dates use ordinal numbers. 1–19: number + <b>-te</b> / <b>-ten</b>; from 20: number + <b>-ste</b> / <b>-sten</b>. "
            "\"What's the date?\" — Heute ist <b>der</b> dritte Mai. \"When?\" — <b>am</b> dritten Mai (after am: dative, -ten). "
            "\"From … to …\" — <b>vom</b> ersten <b>bis zum</b> fünften. Special forms: <b>erste</b>, dritte, siebte, achte.</p>" + TAB(["", "What date?", "When?"]),
            ["Question \"when?\" → <b>am</b> … -ten / -sten: am zweiten, am zwanzigsten.", "Question \"what date?\" → <b>der</b> … -te / -ste: der zweite, der zwanzigste.",
             "Up to 19 <b>-ten</b>, from 20 <b>-sten</b>.", "Remember: <b>erste</b>, dritte, siebte, achte. A period: <b>vom</b> … <b>bis zum</b> …"],
            [("Heute ist der dritte Mai.", "Today is the third of May."), ("Mein Geburtstag ist am zwanzigsten Juni.", "My birthday is on the twentieth of June."),
             ("Am ersten Mai ist ein Feiertag.", "The first of May is a holiday."), ("Ich habe vom ersten bis zum fünften Urlaub.", "I'm off from the first to the fifth.")],
            ["✗ am <b>zehnte</b> → ✓ am <b>zehnten</b>", "✗ am fünfundzwanzig<b>ten</b> → ✓ am fünfundzwanzig<b>sten</b>", "✗ am <b>einten</b> / <b>dreiten</b> → ✓ am <b>ersten</b> / <b>dritten</b>", "✗ Heute ist <b>am</b> fünfte Juni → ✓ Heute ist <b>der</b> fünfte Juni"])

RULE = rule(ELS, T, "am vierundzwanzigsten Dezember · Heute ist der dritte Mai.", {l: B(l) for l in ("ru", "de", "en")})
