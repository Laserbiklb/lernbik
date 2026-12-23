# A1.5.3 um, am, von … bis
from _lib import rule, note, table

ELS = {
 "Uhr": note("Время по часам → <b>um</b>: um 8 <b>Uhr</b>, um halb neun, um Viertel nach drei.", "<b>Uhr</b>zeit → <b>um</b>: um 8 Uhr.", "Clock time (<b>Uhr</b>) → <b>um</b>: um 8 Uhr, um halb neun, um Viertel nach drei."),
 "Tag": note("<b>Tag</b> недели и часть дня → <b>am</b>: am Montag, am Abend, am Wochenende. Но: in der Nacht.", "<b>Tag</b> und Tageszeit → <b>am</b>: am Montag, am Abend. Aber: in der Nacht.", "Day (<b>Tag</b>) and part of the day → <b>am</b>: am Montag, am Abend, am Wochenende. But: in der Nacht."),
 "im": note("Месяц и время года → <b>im</b>: im Mai, im Sommer, im Winter.", "Monat und Jahreszeit → <b>im</b>: im Mai, im Sommer.", "Month and season → <b>im</b>: im Mai, im Sommer, im Winter."),
 "bis": note("Промежуток → <b>von … bis</b>: von 9 bis 12 Uhr, von Montag <b>bis</b> Freitag.", "Zeitraum → von … <b>bis</b>: von 9 bis 12.", "A period → <b>von … bis</b>: von 9 bis 12 Uhr, von Montag <b>bis</b> Freitag."),
}
T = """
P|Uhr|um + Uhrzeit|Der Kurs beginnt ___ neun Uhr.|um|am;im;von|Курс начинается в девять часов.|The course starts at nine o'clock.
P|Uhr|um + Uhrzeit|Ich stehe ___ halb sieben auf.|um|am;im;bis|Я встаю в половине седьмого.|I get up at half past six.
T|Uhr|um + Uhrzeit|Wir treffen uns ___ drei. (am / um / im?)|um||Встречаемся в три.|Let's meet at three.
E|Uhr|um + Uhrzeit|Der Zug fährt am 8:15 Uhr ab.|am|um|Поезд отправляется в 8:15.|The train leaves at 8:15.
O|Uhr|um + Uhrzeit|der Film — beginnen — 20 Uhr|Der Film beginnt um 20 Uhr.|Um 20 Uhr beginnt der Film.|Фильм — начинаться — 20 часов. — Фильм начинается в 20 часов.|The film — start — 8 pm. — The film starts at 8 pm.
P|Uhr|um + Uhrzeit|___ wie viel Uhr kommst du?|Um|Am;Im;Wann|Во сколько ты придёшь?|What time are you coming?
T|Uhr|um + Uhrzeit|Das Geschäft macht ___ zehn auf. (am / um / im?)|um||Магазин открывается в десять.|The shop opens at ten.
E|Uhr|um + Uhrzeit|Wir essen im zwölf Uhr zu Mittag.|im|um|Мы обедаем в двенадцать.|We have lunch at twelve.
P|Uhr|um + Uhrzeit|Der Arzttermin ist ___ Viertel nach zehn.|um|am;im;bis|Приём у врача в четверть одиннадцатого.|The doctor's appointment is at quarter past ten.
O|Uhr|um + Uhrzeit|ich — Feierabend — haben — 17 Uhr|Ich habe um 17 Uhr Feierabend.|Um 17 Uhr habe ich Feierabend.|Я — конец работы — иметь — 17 часов. — Я заканчиваю работу в 17 часов.|I — finish work — have — 5 pm. — I finish work at 5 pm.
P|Uhr|um + Uhrzeit|Die Kinder gehen ___ acht ins Bett.|um|am;im;von|Дети ложатся спать в восемь.|The children go to bed at eight.
T|Uhr|um + Uhrzeit|Der Bus kommt ___ 7:40. (am / um / im?)|um||Автобус приходит в 7:40.|The bus comes at 7:40.
P|Tag|am + Tag|Ich arbeite ___ Montag.|am|um;im;in|Я работаю в понедельник.|I work on Monday.
P|Tag|am + Tageszeit|___ Abend sehe ich fern.|Am|Um;Im;In|Вечером я смотрю телевизор.|In the evening I watch TV.
T|Tag|am + Tag|Wir fahren ___ Wochenende nach Hamburg. (am / um / im?)|am||На выходных мы едем в Гамбург.|At the weekend we're going to Hamburg.
E|Tag|am + Tag|Im Freitag gehen wir tanzen.|Im|Am|В пятницу мы идём танцевать.|On Friday we're going dancing.
O|Tag|am + Tag|Samstag — wir — einkaufen|Am Samstag kaufen wir ein.|Wir kaufen am Samstag ein.|Суббота — мы — делать покупки. — В субботу мы делаем покупки.|Saturday — we — shop. — On Saturday we go shopping.
P|Tag|am + Tageszeit|___ Morgen trinke ich Kaffee.|Am|Um;Im;Bis|Утром я пью кофе.|In the morning I drink coffee.
T|Tag|am + Tageszeit|___ Nachmittag spielen die Kinder. (am / um / im?)|Am||Днём дети играют.|In the afternoon the children play.
E|Tag|am + Tag|Um Sonntag schlafe ich lange.|Um|Am|В воскресенье я долго сплю.|On Sunday I sleep in.
P|Tag|in der Nacht|___ Nacht schlafe ich.|In der|Am;Um;Im|Ночью я сплю.|At night I sleep.
O|Tag|am + Tageszeit|Mittag — wir — essen — Suppe|Am Mittag essen wir Suppe.|Wir essen am Mittag Suppe.|Полдень — мы — есть — суп. — В обед мы едим суп.|Midday — we — eat — soup. — At midday we eat soup.
P|Tag|am + Tag|Der Laden ist ___ Sonntag geschlossen.|am|um;im;in|В воскресенье магазин закрыт.|The shop is closed on Sunday.
T|Tag|am + Tag|Hast du ___ Dienstag Zeit? (am / um / im?)|am||У тебя есть время во вторник?|Do you have time on Tuesday?
P|im|im + Monat|Mein Geburtstag ist ___ Mai.|im|am;um;in|Мой день рождения в мае.|My birthday is in May.
P|im|im + Jahreszeit|___ Sommer fahren wir ans Meer.|Im|Am;Um;In|Летом мы едем на море.|In summer we go to the seaside.
T|im|im + Monat|Wir haben ___ August Urlaub. (am / um / im?)|im||У нас отпуск в августе.|We're on holiday in August.
E|im|im + Jahreszeit|Am Winter ist es kalt.|Am|Im|Зимой холодно.|It's cold in winter.
O|im|im + Monat|Dezember — es — schneien — oft|Im Dezember schneit es oft.|Es schneit im Dezember oft.|Декабрь — оно — снег идти — часто. — В декабре часто идёт снег.|December — it — snow — often. — It often snows in December.
P|im|im + Jahreszeit|___ Herbst regnet es viel.|Im|Am;Um;Bis|Осенью много дождей.|It rains a lot in autumn.
T|im|im + Monat|Der Kurs beginnt ___ September. (am / um / im?)|im||Курс начинается в сентябре.|The course starts in September.
E|im|im + Monat|Wir heiraten um Juni.|um|im|Мы женимся в июне.|We're getting married in June.
O|im|im + Jahreszeit|Frühling — die Blumen — blühen|Im Frühling blühen die Blumen.|Die Blumen blühen im Frühling.|Весна — цветы — цвести. — Весной цветут цветы.|Spring — the flowers — bloom. — The flowers bloom in spring.
P|im|im + Monat|___ Januar ist es sehr kalt.|Im|Am;Um;In|В январе очень холодно.|It's very cold in January.
P|im|im + Monat|Wir ziehen ___ März um.|im|am;um;in|Мы переезжаем в марте.|We're moving in March.
E|im|im + Monat|Am Oktober habe ich Geburtstag.|Am|Im|В октябре у меня день рождения.|My birthday is in October.
P|Uhr|um + Uhrzeit|Der Bäcker öffnet schon ___ sechs.|um|am;im;bis|Пекарня открывается уже в шесть.|The baker's opens at six.
P|bis|von … bis|Ich arbeite von acht ___ vier.|bis|um;am;zu|Я работаю с восьми до четырёх.|I work from eight to four.
P|bis|von … bis|Der Kurs ist ___ Montag bis Freitag.|von|am;um;im|Курс с понедельника по пятницу.|The course is from Monday to Friday.
T|bis|von … bis|Die Praxis ist von 9 ___ 12 Uhr geöffnet.|bis||Приёмная открыта с 9 до 12.|The surgery is open from 9 to 12.
E|bis|von … bis|Wir haben von Montag zu Mittwoch frei.|zu|bis|У нас выходные с понедельника по среду.|We're off from Monday to Wednesday.
O|bis|von … bis|Öffnungszeiten: 10–18 Uhr — das Museum — geöffnet sein|Das Museum ist von 10 bis 18 Uhr geöffnet.|Von 10 bis 18 Uhr ist das Museum geöffnet.|Часы работы: 10–18 — музей — открыт. — Музей открыт с 10 до 18 часов.|Opening hours: 10–6 — the museum — be open. — The museum is open from 10 to 6.
P|bis|von … bis|Wir machen ___ Juli bis August Urlaub.|von|im;am;um|У нас отпуск с июля по август.|We're on holiday from July to August.
T|bis|von … bis|Ich bin ___ 14 bis 16 Uhr beim Arzt.|von||Я у врача с 14 до 16 часов.|I'm at the doctor's from 2 to 4 pm.
E|bis|von … bis|Der Laden ist von 8 um 20 Uhr offen.|um|bis|Магазин открыт с 8 до 20 часов.|The shop is open from 8 am to 8 pm.
O|bis|von … bis|Mittagspause: 12–13 Uhr — wir — Pause haben|Wir haben von 12 bis 13 Uhr Pause.|Von 12 bis 13 Uhr haben wir Pause.|Обеденный перерыв: 12–13 — мы — перерыв иметь. — У нас перерыв с 12 до 13 часов.|Lunch break: 12–1 — we — have a break. — We have a break from 12 to 1.
P|bis|bis|Ich bleibe ___ Sonntag in Berlin.|bis|von;im;um|Я пробуду в Берлине до воскресенья.|I'm staying in Berlin until Sunday.
T|bis|bis|Tschüss, ___ morgen!|bis||Пока, до завтра!|Bye, see you tomorrow!
P|bis|von … bis|Von wann ___ wann hast du Kurs?|bis|um;von;zu|С какого и до какого времени у тебя курс?|From when until when do you have class?
P|bis|bis|Das Angebot gilt nur ___ Freitag.|bis|von;um;im|Предложение действует только до пятницы.|The offer is only valid until Friday.
O|bis|von … bis|Schule: 8–13 Uhr — die Kinder — Schule haben|Die Kinder haben von 8 bis 13 Uhr Schule.|Von 8 bis 13 Uhr haben die Kinder Schule.|Школа: 8–13 — дети — уроки иметь. — У детей уроки с 8 до 13 часов.|School: 8–1 — the children — have school. — The children have school from 8 to 1.
"""
TAB = lambda h: table(h[:2], [["um + Uhr", "<b>um</b> 8 Uhr · <b>um</b> halb neun"], ["am + Tag / Tageszeit", "<b>am</b> Montag · <b>am</b> Abend · <b>am</b> Wochenende (aber: in der Nacht)"], ["im + Monat / Jahreszeit", "<b>im</b> Mai · <b>im</b> Sommer"], ["von … bis", "<b>von</b> 9 <b>bis</b> 12 Uhr · <b>von</b> Montag <b>bis</b> Freitag"]])
def B(lang):
    t = {"ru": ["Когда", "Пример"], "de": ["Wann", "Beispiel"], "en": ["When", "Example"]}[lang]
    if lang == "ru":
        return ("<p>Ответы на вопрос <b>Wann?</b>: время по часам — <b>um</b> (um 8 Uhr); день недели и часть дня — <b>am</b> (am Montag, am Abend; но in der Nacht); месяц и время года — <b>im</b> (im Mai, im Sommer); "
                "промежуток — <b>von … bis</b> (von 9 bis 12). Просто «до» — <b>bis</b>: bis Sonntag, bis morgen.</p>" + TAB(t),
                ["Часы → <b>um</b>.", "Дни и утро/вечер → <b>am</b>.", "Месяцы и сезоны → <b>im</b>.", "С … до … → <b>von … bis</b>."],
                [("um 8 Uhr", "в 8 часов"), ("am Montag", "в понедельник"), ("im Sommer", "летом"), ("von 9 bis 12 Uhr", "с 9 до 12 часов")],
                ["✗ <b>am</b> 8:15 Uhr → ✓ <b>um</b> 8:15 Uhr", "✗ <b>im</b> Freitag → ✓ <b>am</b> Freitag", "✗ <b>am</b> Winter → ✓ <b>im</b> Winter", "✗ von Montag <b>zu</b> Mittwoch → ✓ von Montag <b>bis</b> Mittwoch"])
    if lang == "de":
        return ("<p>Wann? — <b>um</b> + Uhrzeit, <b>am</b> + Tag / Tageszeit (aber: in der Nacht), <b>im</b> + Monat / Jahreszeit, <b>von … bis</b> für einen Zeitraum, <b>bis</b> allein: bis Sonntag.</p>" + TAB(t),
                ["Uhrzeit → <b>um</b>.", "Tag, Tageszeit → <b>am</b>.", "Monat, Jahreszeit → <b>im</b>.", "Zeitraum → <b>von … bis</b>."],
                [("um 8 Uhr", ""), ("am Montag", ""), ("im Sommer", ""), ("von 9 bis 12 Uhr", "")],
                ["✗ <b>am</b> 8:15 Uhr → ✓ <b>um</b> 8:15 Uhr", "✗ <b>im</b> Freitag → ✓ <b>am</b> Freitag", "✗ <b>am</b> Winter → ✓ <b>im</b> Winter", "✗ von Montag <b>zu</b> Mittwoch → ✓ von Montag <b>bis</b> Mittwoch"])
    return ("<p>Answers to <b>Wann?</b>: clock time — <b>um</b> (um 8 Uhr); day of the week and part of the day — <b>am</b> (am Montag, am Abend; but in der Nacht); month and season — <b>im</b> (im Mai, im Sommer); "
            "a period — <b>von … bis</b> (von 9 bis 12). Just \"until\" — <b>bis</b>: bis Sonntag, bis morgen.</p>" + TAB(t),
            ["Clock time → <b>um</b>.", "Days and morning/evening → <b>am</b>.", "Months and seasons → <b>im</b>.", "From … to … → <b>von … bis</b>."],
            [("um 8 Uhr", "at 8 o'clock"), ("am Montag", "on Monday"), ("im Sommer", "in summer"), ("von 9 bis 12 Uhr", "from 9 to 12")],
            ["✗ <b>am</b> 8:15 Uhr → ✓ <b>um</b> 8:15 Uhr", "✗ <b>im</b> Freitag → ✓ <b>am</b> Freitag", "✗ <b>am</b> Winter → ✓ <b>im</b> Winter", "✗ von Montag <b>zu</b> Mittwoch → ✓ von Montag <b>bis</b> Mittwoch"])

RULE = rule(ELS, T, "um 8 Uhr · am Montag · von 9 bis 12", {l: B(l) for l in ("ru", "de", "en")})
