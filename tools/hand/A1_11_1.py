# A1.11.1 Datum: der erste, am ersten
from _lib import rule, note, table

ELS = {
 "-te": note("От 2 до 19: число + <b>-te</b>: zwei → der zwei<b>te</b>, zehn → der zehn<b>te</b>.", "2–19: Zahl + <b>-te</b>: der zweite, der zehnte.", "2 to 19: number + <b>-te</b>: der zweite, der zehnte."),
 "-ste": note("От 20: число + <b>-ste</b>: zwanzig → der zwanzig<b>ste</b>, einunddreißig → der einunddreißig<b>ste</b>.", "Ab 20: Zahl + <b>-ste</b>: der zwanzigste.", "From 20: number + <b>-ste</b>: der zwanzigste, der einunddreißigste."),
 "erste": note("Исключения: 1. = der <b>erste</b>, 3. = der <b>dritte</b>, 7. = der <b>siebte</b>, 8. = der <b>achte</b>.", "Unregelmäßig: der <b>erste</b>, der dritte, der siebte, der achte.", "Irregular: 1st = der <b>erste</b>, 3rd = der <b>dritte</b>, 7th = der <b>siebte</b>, 8th = der <b>achte</b>."),
 "am": note("«Когда?» → <b>am</b> … <b>-ten</b> / <b>-sten</b>: am zweiten Mai, am zwanzigsten Juni.", "Wann? → <b>am</b> …-ten / -sten: am zweiten Mai.", "When? → <b>am</b> … <b>-ten</b> / <b>-sten</b>: am zweiten Mai, am zwanzigsten Juni."),
}
T = """
P|-te|-te|Heute ist der ___ Mai. (2.)|zweite|zweiste;zweit;zwei|Сегодня второе мая.|Today is the second of May.
P|-te|-te|Heute ist der ___ Juni. (4.)|vierte|vierste;viert;vier|Сегодня четвёртое июня.|Today is the fourth of June.
T|-te|-te|Heute ist der ___ Oktober. (10.)|zehnte||Сегодня десятое октября.|Today is the tenth of October.
E|-te|-te|Heute ist der fünfste März.|fünfste|fünfte|Сегодня пятое марта.|Today is the fifth of March.
P|-te|-te|Morgen ist der ___ Juli. (12.)|zwölfte|zwölfste;zwölften;zwölf|Завтра двенадцатое июля.|Tomorrow is the twelfth of July.
T|-te|-te|Heute ist der ___ April. (6.)|sechste||Сегодня шестое апреля.|Today is the sixth of April.
O|-te|-te|Datum: 9.9.|Heute ist der neunte September.||Дата: 9.9. — Сегодня девятое сентября.|Date: 9/9. — Today is the ninth of September.
E|-te|-te|Heute ist der fünfzehnste August.|fünfzehnste|fünfzehnte|Сегодня пятнадцатое августа.|Today is the fifteenth of August.
P|-te|-te|Der ___ Februar ist ein Montag. (14.)|vierzehnte|vierzehnste;vierzehn;vierzehnten|Четырнадцатое февраля — понедельник.|The fourteenth of February is a Monday.
T|-te|-te|Heute ist der ___ Januar. (11.)|elfte||Сегодня одиннадцатое января.|Today is the eleventh of January.
P|-te|-te|Welches Datum ist heute? — Der ___. (5.)|fünfte|fünfste;fünften;fünf|Какое сегодня число? — Пятое.|What's the date today? — The fifth.
O|-te|-te|Datum: 16.11.|Heute ist der sechzehnte November.||Дата: 16.11. — Сегодня шестнадцатое ноября.|Date: 16/11. — Today is the sixteenth of November.
T|-te|-te|Heute ist der ___ Dezember. (19.)|neunzehnte||Сегодня девятнадцатое декабря.|Today is the nineteenth of December.
P|-ste|-ste|Heute ist der ___ Mai. (20.)|zwanzigste|zwanzigte;zwanzig;zwanzigsten|Сегодня двадцатое мая.|Today is the twentieth of May.
P|-ste|-ste|Heute ist der ___ Juni. (21.)|einundzwanzigste|einundzwanzigte;einundzwanzig;einundzwanzigsten|Сегодня двадцать первое июня.|Today is the twenty-first of June.
T|-ste|-ste|Silvester ist am ___ Dezember. (31., am)|einunddreißigsten||Новый год (канун) — тридцать первого декабря.|New Year's Eve is on the thirty-first of December.
E|-ste|-ste|Heute ist der dreißigte April.|dreißigte|dreißigste|Сегодня тридцатое апреля.|Today is the thirtieth of April.
P|-ste|-ste|Morgen ist der ___ März. (25.)|fünfundzwanzigste|fünfundzwanzigte;fünfundzwanzig;fünfundzwanzigsten|Завтра двадцать пятое марта.|Tomorrow is the twenty-fifth of March.
T|-ste|-ste|Heute ist der ___ Juli. (30.)|dreißigste||Сегодня тридцатое июля.|Today is the thirtieth of July.
O|-ste|-ste|Datum: 24.12.|Heute ist der vierundzwanzigste Dezember.||Дата: 24.12. — Сегодня двадцать четвёртое декабря.|Date: 24/12. — Today is the twenty-fourth of December.
E|-ste|-ste|Mein Geburtstag ist am zweiundzwanzigten Mai.|zweiundzwanzigten|zweiundzwanzigsten|Мой день рождения двадцать второго мая.|My birthday is on the twenty-second of May.
P|-ste|-ste|Der ___ Oktober ist ein Feiertag. (31.)|einunddreißigste|einunddreißigte;einunddreißig;einunddreißigsten|Тридцать первое октября — праздник.|The thirty-first of October is a holiday.
T|-ste|-ste|Heute ist der ___ Januar. (28.)|achtundzwanzigste||Сегодня двадцать восьмое января.|Today is the twenty-eighth of January.
O|-ste|-ste|Datum: 23.8.|Heute ist der dreiundzwanzigste August.||Дата: 23.8. — Сегодня двадцать третье августа.|Date: 23/8. — Today is the twenty-third of August.
P|-ste|-ste|Wir fahren am ___ Juli in Urlaub. (26.)|sechsundzwanzigsten|sechsundzwanzigten;sechsundzwanzigste;sechsundzwanzig|Мы едем в отпуск двадцать шестого июля.|We're going on holiday on the twenty-sixth of July.
P|erste|erste|Heute ist der ___ Mai. (1.)|erste|einte;einste;eins|Сегодня первое мая.|Today is the first of May.
P|erste|dritte|Heute ist der ___ Oktober. (3.)|dritte|dreite;dreiste;drei|Сегодня третье октября.|Today is the third of October.
T|erste|siebte|Heute ist der ___ Juni. (7.)|siebte||Сегодня седьмое июня.|Today is the seventh of June.
E|erste|erste|Heute ist der einte Januar.|einte|erste|Сегодня первое января.|Today is the first of January.
P|erste|achte|Heute ist der ___ März. (8.)|achte|achtte;achtste;acht|Сегодня восьмое марта.|Today is the eighth of March.
T|erste|dritte|Mein Geburtstag ist am ___ April. (3., am)|dritten||Мой день рождения третьего апреля.|My birthday is on the third of April.
O|erste|erste|Datum: 1.1.|Heute ist der erste Januar.||Дата: 1.1. — Сегодня первое января.|Date: 1/1. — Today is the first of January.
E|erste|dritte|Wir kommen am dreiten Juni.|dreiten|dritten|Мы приедем третьего июня.|We're coming on the third of June.
P|erste|siebte|Der Kurs beginnt am ___ September. (7.)|siebten|siebtsten;siebte;sieben|Курс начинается седьмого сентября.|The course starts on the seventh of September.
T|erste|erste|Der Termin ist am ___ August. (1., am)|ersten||Встреча первого августа.|The appointment is on the first of August.
P|erste|achte|Am ___ Mai habe ich frei. (8.)|achten|achtten;achte;achtsten|Восьмого мая у меня выходной.|I'm off on the eighth of May.
E|erste|siebte|Heute ist der siebenste Juli.|siebenste|siebte|Сегодня седьмое июля.|Today is the seventh of July.
O|erste|dritte|Datum: 3.3.|Heute ist der dritte März.||Дата: 3.3. — Сегодня третье марта.|Date: 3/3. — Today is the third of March.
P|am|am + -ten|Mein Geburtstag ist ___ zweiten Mai.|am|im;um;der|Мой день рождения второго мая.|My birthday is on the second of May.
P|am|am + -ten|Wir fliegen am ___ Juli. (5.)|fünften|fünfte;fünf;fünfsten|Мы летим пятого июля.|We're flying on the fifth of July.
T|am|am + -ten|Der Arzttermin ist am ___ Juni. (10.)|zehnten||Приём у врача десятого июня.|The doctor's appointment is on the tenth of June.
E|am|am + -ten|Die Party ist am vierte Februar.|vierte|vierten|Вечеринка четвёртого февраля.|The party is on the fourth of February.
P|am|am + -sten|Wir heiraten am ___ August. (20.)|zwanzigsten|zwanzigste;zwanzigten;zwanzig|Мы женимся двадцатого августа.|We're getting married on the twentieth of August.
T|am|am|Wann hast du Geburtstag? — ___ neunten März.|Am||Когда у тебя день рождения? — Девятого марта.|When's your birthday? — On the ninth of March.
O|am|am + -ten|Wann? — 6. Mai — die Prüfung|Die Prüfung ist am sechsten Mai.|Am sechsten Mai ist die Prüfung.|Когда? — 6 мая — экзамен. — Экзамен шестого мая.|When? — 6 May — the exam. — The exam is on the sixth of May.
E|am|am|Ich komme im zwölften Juni.|im|am|Я приду двенадцатого июня.|I'm coming on the twelfth of June.
P|am|am + -ten|Die Ferien beginnen am ___ Juli. (15.)|fünfzehnten|fünfzehnte;fünfzehnsten;fünfzehn|Каникулы начинаются пятнадцатого июля.|The holidays start on the fifteenth of July.
T|am|am + -sten|Wir ziehen am ___ Oktober um. (30.)|dreißigsten||Мы переезжаем тридцатого октября.|We're moving on the thirtieth of October.
O|am|am + -ten|Wann? — 11. November — der Kurs beginnt|Der Kurs beginnt am elften November.|Am elften November beginnt der Kurs.|Когда? — 11 ноября — курс начинается. — Курс начинается одиннадцатого ноября.|When? — 11 November — the course starts. — The course starts on the eleventh of November.
P|am|am + -ten|Am ___ Februar ist Valentinstag. (14.)|vierzehnten|vierzehnte;vierzehn;vierzehnsten|Четырнадцатого февраля — День святого Валентина.|The fourteenth of February is Valentine's Day.
P|am|der / am|Heute ist ___ zweite Juni.|der|am;den;dem|Сегодня второе июня.|Today is the second of June.
"""
TAB = lambda h: table(h[:2], [["1.–19.: -te", "der zwei<b>te</b>, der zehn<b>te</b> · <b>erste, dritte, siebte, achte</b>"], ["ab 20.: -ste", "der zwanzig<b>ste</b>, der einunddreißig<b>ste</b>"], ["Wann? am …-ten", "<b>am</b> zwei<b>ten</b> Mai · <b>am</b> zwanzig<b>sten</b> Juni"]])
def B(lang):
    t = {"ru": ["Что", "Как"], "de": ["Was", "Wie"], "en": ["What", "How"]}[lang]
    if lang == "ru":
        return ("<p>Дата — это порядковое число. Числа до 19 получают <b>-te</b>, от 20 — <b>-ste</b>. Исключения: der <b>erste</b>, der <b>dritte</b>, der <b>siebte</b>, der <b>achte</b>. "
                "«Сегодня …» → <b>Heute ist der</b> zweite Mai. «Когда? (какого числа)» → <b>am</b> + окончание <b>-ten / -sten</b>: am zweiten Mai.</p>" + TAB(t),
                ["Какое сегодня число? → Heute ist <b>der</b> …-te / …-ste.", "Когда? → <b>am</b> …-ten / …-sten.", "До 19 → -te, от 20 → -ste.", "1 = erste, 3 = dritte, 7 = siebte, 8 = achte — запомни."],
                [("Heute ist der dritte Mai.", "Сегодня третье мая."), ("Mein Geburtstag ist am ersten Juni.", "Мой день рождения первого июня."), ("Heute ist der zwanzigste März.", "Сегодня двадцатое марта."), ("am einunddreißigsten Dezember", "тридцать первого декабря")],
                ["✗ der <b>einte</b> → ✓ der <b>erste</b>", "✗ der <b>dreiste</b> / dreite → ✓ der <b>dritte</b>", "✗ der dreißig<b>te</b> → ✓ der dreißig<b>ste</b>", "✗ <b>im</b> zwölften Juni → ✓ <b>am</b> zwölften Juni"])
    if lang == "de":
        return ("<p>Das Datum ist eine Ordnungszahl: bis 19 <b>-te</b>, ab 20 <b>-ste</b>. Unregelmäßig: der <b>erste</b>, der dritte, der siebte, der achte. "
                "Heute ist <b>der</b> zweite Mai. Wann? → <b>am</b> + -ten / -sten: am zweiten Mai.</p>" + TAB(t),
                ["Heute ist <b>der</b> …-te / …-ste.", "Wann? → <b>am</b> …-ten / …-sten.", "Bis 19 → -te, ab 20 → -ste.", "erste, dritte, siebte, achte."],
                [("Heute ist der dritte Mai.", ""), ("Mein Geburtstag ist am ersten Juni.", ""), ("Heute ist der zwanzigste März.", ""), ("am einunddreißigsten Dezember", "")],
                ["✗ der <b>einte</b> → ✓ der <b>erste</b>", "✗ der <b>dreite</b> → ✓ der <b>dritte</b>", "✗ der dreißig<b>te</b> → ✓ der dreißig<b>ste</b>", "✗ <b>im</b> zwölften Juni → ✓ <b>am</b> zwölften Juni"])
    return ("<p>A date is an ordinal number. Up to 19 it takes <b>-te</b>, from 20 <b>-ste</b>. Irregular: der <b>erste</b>, der <b>dritte</b>, der <b>siebte</b>, der <b>achte</b>. "
            "\"Today is …\" → <b>Heute ist der</b> zweite Mai. \"When? (on what date)\" → <b>am</b> + ending <b>-ten / -sten</b>: am zweiten Mai.</p>" + TAB(t),
            ["What's the date? → Heute ist <b>der</b> …-te / …-ste.", "When? → <b>am</b> …-ten / …-sten.", "Up to 19 → -te, from 20 → -ste.", "1 = erste, 3 = dritte, 7 = siebte, 8 = achte — learn them."],
            [("Heute ist der dritte Mai.", "Today is the third of May."), ("Mein Geburtstag ist am ersten Juni.", "My birthday is on the first of June."), ("Heute ist der zwanzigste März.", "Today is the twentieth of March."), ("am einunddreißigsten Dezember", "on the thirty-first of December")],
            ["✗ der <b>einte</b> → ✓ der <b>erste</b>", "✗ der <b>dreite</b> → ✓ der <b>dritte</b>", "✗ der dreißig<b>te</b> → ✓ der dreißig<b>ste</b>", "✗ <b>im</b> zwölften Juni → ✓ <b>am</b> zwölften Juni"])

RULE = rule(ELS, T, "Heute ist der 3. Mai. · am 3. Mai", {l: B(l) for l in ("ru", "de", "en")})
