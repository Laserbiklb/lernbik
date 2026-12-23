# A1.10.2 seit + Dativ
from _lib import rule, note, table

ELS = {
 "einem": note("der / das → seit <b>einem</b> / dem: seit einem Jahr, seit einem Monat, seit dem Sommer.", "der / das → seit <b>einem</b> / dem: seit einem Jahr, seit dem Sommer.", "der / das → seit <b>einem</b> / dem: seit einem Jahr, seit einem Monat, seit dem Sommer."),
 "einer": note("die → seit <b>einer</b> / der: seit einer Woche, seit einer Stunde.", "die → seit <b>einer</b> / der: seit einer Woche.", "die → seit <b>einer</b> / der: seit einer Woche, seit einer Stunde."),
 "Monaten": note("Множественное число: Dativ + <b>-n</b>: seit drei <b>Monaten</b>, seit zwei Jahren, seit vier Tagen.", "Plural: Dativ + <b>-n</b>: seit drei <b>Monaten</b>, seit zwei Jahren.", "Plural: dative + <b>-n</b>: seit drei <b>Monaten</b>, seit zwei Jahren, seit vier Tagen."),
 "Präsens": note("Действие ещё длится → глагол в <b>Präsens</b> (настоящем): Ich <b>wohne</b> seit 2020 hier.", "Es dauert noch an → <b>Präsens</b>: Ich wohne seit 2020 hier.", "Still going on → the verb is in the <b>Präsens</b> (present): Ich <b>wohne</b> seit 2020 hier."),
}
T = """
P|einem|seit + einem|Ich wohne seit ___ Jahr in Lüneburg.|einem|ein;einen;einer|Я живу в Люнебурге уже год.|I've lived in Lüneburg for a year.
P|einem|seit + einem|Er lernt seit ___ Monat Deutsch.|einem|ein;einen;einer|Он учит немецкий уже месяц.|He's been learning German for a month.
T|einem|seit + dem|Wir warten seit ___ Morgen. (der Morgen)|dem||Мы ждём с утра.|We've been waiting since the morning.
E|einem|seit + einem|Ich arbeite seit ein Jahr bei Siemens.|ein|einem|Я работаю в Siemens уже год.|I've worked at Siemens for a year.
P|einem|seit + dem|Seit ___ Sommer spiele ich Tennis.|dem|der;den;die|С лета я играю в теннис.|I've played tennis since the summer.
T|einem|seit + einem|Sie ist seit ___ Jahr verheiratet. (ein)|einem||Она замужем уже год.|She's been married for a year.
O|einem|seit + einem|ein Monat — ich — hier wohnen|Ich wohne seit einem Monat hier.|Ich wohne hier seit einem Monat.;Seit einem Monat wohne ich hier.|Месяц — я — жить здесь. — Я живу здесь уже месяц.|A month — I — live here. — I've lived here for a month.
E|einem|seit + dem|Seit den Frühling fahre ich mit dem Rad.|den|dem|С весны я езжу на велосипеде.|Since the spring I've been cycling.
P|einem|seit + dem|Das Baby schläft seit ___ Mittag.|dem|der;den;die|Малыш спит с полудня.|The baby has been asleep since midday.
T|einem|seit + dem|Seit ___ Umzug habe ich keine Zeit. (der Umzug)|dem||С переезда у меня нет времени.|Since the move I haven't had any time.
P|einem|seit + dem|Ich bin seit ___ Wochenende krank.|dem|das;den;der|Я болею с выходных.|I've been ill since the weekend.
O|einem|seit + dem|der Winter — wir — Deutsch lernen|Wir lernen seit dem Winter Deutsch.|Seit dem Winter lernen wir Deutsch.|Зима — мы — учить немецкий. — Мы учим немецкий с зимы.|The winter — we — learn German. — We've been learning German since the winter.
P|einer|seit + einer|Ich warte seit ___ Stunde.|einer|einem;eine;einen|Я жду уже час.|I've been waiting for an hour.
P|einer|seit + einer|Wir sind seit ___ Woche im Urlaub.|einer|einem;eine;einen|Мы в отпуске уже неделю.|We've been on holiday for a week.
T|einer|seit + der|Seit ___ Hochzeit wohnen sie in Hamburg. (die Hochzeit)|der||Со свадьбы они живут в Гамбурге.|Since the wedding they've lived in Hamburg.
E|einer|seit + einer|Er ist seit eine Woche krank.|eine|einer|Он болеет уже неделю.|He's been ill for a week.
P|einer|seit + der|Seit ___ Geburt von Max schlafen wir wenig.|der|die;dem;den|С рождения Макса мы мало спим.|Since Max was born we haven't slept much.
T|einer|seit + einer|Ich kenne sie seit ___ Woche. (eine)|einer||Я знаю её неделю.|I've known her for a week.
O|einer|seit + einer|eine Stunde — der Bus — nicht kommen|Der Bus kommt seit einer Stunde nicht.|Seit einer Stunde kommt der Bus nicht.|Час — автобус — не приходить. — Автобуса нет уже час.|An hour — the bus — not come. — The bus hasn't come for an hour.
E|einer|seit + der|Seit die Operation geht es mir besser.|die|der|После операции мне лучше.|Since the operation I've been feeling better.
P|einer|seit + einer|Seit ___ Minute klingelt das Telefon.|einer|einem;eine;einen|Телефон звонит уже минуту.|The phone has been ringing for a minute.
T|einer|seit + der|Seit ___ Prüfung habe ich frei. (die Prüfung)|der||После экзамена я свободен.|I've been free since the exam.
O|einer|seit + der|die Party — er — müde sein|Er ist seit der Party müde.|Seit der Party ist er müde.|Вечеринка — он — уставший. — Он уставший после вечеринки.|The party — he — be tired. — He's been tired since the party.
P|einer|seit + der|Seit ___ Pause ist es sehr ruhig.|der|die;dem;den|После перерыва очень тихо.|It's been very quiet since the break.
P|Monaten|seit + Pl. -n|Ich lerne seit drei ___ Deutsch.|Monaten|Monate;Monat;Monats|Я учу немецкий три месяца.|I've been learning German for three months.
P|Monaten|seit + Pl. -n|Wir wohnen seit zwei ___ hier.|Jahren|Jahre;Jahr;Jahres|Мы живём здесь два года.|We've lived here for two years.
T|Monaten|seit + Pl. -n|Er ist seit vier ___ krank. (die Tage)|Tagen||Он болеет четыре дня.|He's been ill for four days.
E|Monaten|seit + Pl. -n|Ich arbeite seit fünf Jahre als Koch.|Jahre|Jahren|Я работаю поваром пять лет.|I've worked as a cook for five years.
P|Monaten|seit + Pl. -n|Sie sind seit zwei ___ zusammen.|Wochen|Woche;Wochens;Wochenen|Они вместе две недели.|They've been together for two weeks.
T|Monaten|seit + Pl. -n|Ich warte seit zehn ___! (die Minuten)|Minuten||Я жду уже десять минут!|I've been waiting for ten minutes!
O|Monaten|seit + Pl. -n|drei Jahre — sie — in Deutschland leben|Sie lebt seit drei Jahren in Deutschland.|Seit drei Jahren lebt sie in Deutschland.|Три года — она — жить в Германии. — Она живёт в Германии три года.|Three years — she — live in Germany. — She's lived in Germany for three years.
E|Monaten|seit + Pl. -n|Wir kennen uns seit vielen Monate.|Monate|Monaten|Мы знакомы много месяцев.|We've known each other for many months.
P|Monaten|seit + Pl. -n|Seit zwei ___ regnet es.|Stunden|Stunde;Stundes;Stundenen|Дождь идёт уже два часа.|It's been raining for two hours.
T|Monaten|seit + Pl. -n|Ich spiele seit acht ___ Gitarre. (die Jahre)|Jahren||Я играю на гитаре восемь лет.|I've played the guitar for eight years.
O|Monaten|seit + Pl. -n|sechs Monate — er — hier arbeiten|Er arbeitet seit sechs Monaten hier.|Er arbeitet hier seit sechs Monaten.;Seit sechs Monaten arbeitet er hier.|Шесть месяцев — он — работать здесь. — Он работает здесь полгода.|Six months — he — work here. — He's worked here for six months.
P|Monaten|seit + Pl. -n|Mein Opa ist seit vielen ___ Rentner.|Jahren|Jahre;Jahr;Jahrs|Дедушка давно на пенсии.|Grandad has been retired for many years.
P|Präsens|Präsens|Ich ___ seit 2022 in Deutschland.|wohne|habe gewohnt;gewohnt;bin gewohnt|Я живу в Германии с 2022 года.|I've lived in Germany since 2022.
P|Präsens|Präsens|Wie lange ___ du schon Deutsch?|lernst|hast gelernt;gelernt;bist gelernt|Как давно ты учишь немецкий?|How long have you been learning German?
T|Präsens|Präsens|Er ___ seit einem Jahr bei Lidl. (arbeiten)|arbeitet||Он работает в Lidl уже год.|He's worked at Lidl for a year.
E|Präsens|Präsens|Er arbeitete seit Mai bei uns und ist immer noch da.|arbeitete|arbeitet|Он работает у нас с мая и всё ещё здесь.|He's worked for us since May and is still here.
P|Präsens|Präsens|Seit wann ___ ihr verheiratet?|seid|ist;habt;sind|С какого времени вы женаты?|How long have you (all) been married?
T|Präsens|Präsens|Wir ___ uns seit der Schule. (kennen)|kennen||Мы знакомы со школы.|We've known each other since school.
O|Präsens|Präsens|seit wann — du — hier wohnen?|Seit wann wohnst du hier?||С каких пор — ты — жить здесь? — Как давно ты здесь живёшь?|Since when — you — live here? — How long have you lived here?
E|Präsens|Präsens|Sie war seit Montag krank und ist es immer noch.|war|ist|Она болеет с понедельника и всё ещё болеет.|She's been ill since Monday and still is.
P|Präsens|Präsens|Meine Eltern ___ seit 30 Jahren in Kiew.|leben|haben gelebt;gelebt;sind gelebt|Мои родители живут в Киеве 30 лет.|My parents have lived in Kyiv for 30 years.
T|Präsens|Präsens|Seit wann ___ du Vegetarier? (sein)|bist||С какого времени ты вегетарианец?|Since when have you been a vegetarian?
O|Präsens|Präsens|seit Januar — ich — einen Job haben|Ich habe seit Januar einen Job.|Seit Januar habe ich einen Job.|С января — я — иметь работу. — У меня есть работа с января.|Since January — I — have a job. — I've had a job since January.
P|Präsens|Präsens|Er ___ seit einer Woche nicht mehr.|raucht|hat geraucht;geraucht;ist geraucht|Он не курит уже неделю.|He hasn't smoked for a week.
T|Präsens|Präsens|Wie lange ___ Sie schon in Lüneburg? (wohnen)|wohnen||Как долго вы уже живёте в Люнебурге?|How long have you been living in Lüneburg?
P|Präsens|Präsens|Ich ___ seit Montag Urlaub.|habe|gehabt;habe gehabt;bin|У меня отпуск с понедельника.|I've been on holiday since Monday.
"""
TAB = lambda h: table(["", "seit + Dativ"], [["der / das", "seit <b>einem</b> Jahr · seit <b>dem</b> Sommer"], ["die", "seit <b>einer</b> Woche · seit <b>der</b> Prüfung"], ["Plural", "seit drei <b>Monaten</b> · seit zwei Jahre<b>n</b>"], ["Verb", "Ich <b>wohne</b> seit 2022 hier. (Präsens)"]])
def B(lang):
    if lang == "ru":
        return ("<p><b>seit</b> = «уже, с (какого-то момента)». После seit всегда <b>Dativ</b>: einem / dem (der, das), einer / der (die), во множественном числе к слову добавляется <b>-n</b>, если оно ещё не кончается на -n или -s (seit zwei Wochen). "
                "Действие ещё продолжается, поэтому глагол — в <b>Präsens</b>, а не в прошедшем: Ich <b>wohne</b> seit einem Jahr hier.</p>" + TAB(None),
                ["seit → Dativ: seit <b>einem</b> Jahr, seit <b>einer</b> Woche.", "Много: seit drei Monate<b>n</b>, seit zwei Jahre<b>n</b>, seit vier Tage<b>n</b>.", "Глагол в настоящем времени: Ich <b>lerne</b> seit … (по-русски тоже «учу»).", "Seit wann …? = С каких пор / как давно?"],
                [("Ich wohne seit einem Jahr in Lüneburg.", "Я живу в Люнебурге уже год."), ("Er ist seit einer Woche krank.", "Он болеет уже неделю."), ("Ich lerne seit drei Monaten Deutsch.", "Я учу немецкий три месяца."), ("Seit wann wohnst du hier?", "Как давно ты здесь живёшь?")],
                ["✗ seit <b>ein</b> Jahr → ✓ seit <b>einem</b> Jahr", "✗ seit <b>eine</b> Woche → ✓ seit <b>einer</b> Woche", "✗ seit fünf <b>Jahre</b> → ✓ seit fünf <b>Jahren</b>", "✗ Ich <b>habe</b> seit 2022 hier <b>gewohnt</b> (и живу) → ✓ Ich <b>wohne</b> seit 2022 hier"])
    if lang == "de":
        return ("<p>Nach <b>seit</b> steht immer der <b>Dativ</b>: einem / dem (der, das), einer / der (die), im Plural + <b>-n</b> (außer bei -n / -s: seit zwei Wochen). "
                "Es dauert noch an, deshalb steht das Verb im <b>Präsens</b>: Ich wohne seit einem Jahr hier.</p>" + TAB(None),
                ["seit → Dativ: seit <b>einem</b> Jahr, seit <b>einer</b> Woche.", "Plural: seit drei Monate<b>n</b>.", "Verb im Präsens: Ich lerne seit …", "Seit wann …?"],
                [("Ich wohne seit einem Jahr in Lüneburg.", ""), ("Er ist seit einer Woche krank.", ""), ("Ich lerne seit drei Monaten Deutsch.", ""), ("Seit wann wohnst du hier?", "")],
                ["✗ seit <b>ein</b> Jahr → ✓ seit <b>einem</b> Jahr", "✗ seit <b>eine</b> Woche → ✓ seit <b>einer</b> Woche", "✗ seit fünf <b>Jahre</b> → ✓ seit fünf <b>Jahren</b>", "✗ Ich <b>habe</b> seit 2022 hier <b>gewohnt</b> → ✓ Ich <b>wohne</b> seit 2022 hier"])
    return ("<p><b>seit</b> = \"for / since\" (something that started in the past and is still going on). It's always followed by the <b>dative</b>: einem / dem (der, das), einer / der (die), and plurals add <b>-n</b> unless they already end in -n or -s (seit zwei Wochen). "
            "Because it's still going on, the verb is in the <b>Präsens</b> (present), not the past: Ich <b>wohne</b> seit einem Jahr hier = I've lived here for a year.</p>" + TAB(None),
            ["seit → dative: seit <b>einem</b> Jahr, seit <b>einer</b> Woche.", "Plural: seit drei Monate<b>n</b>, seit zwei Jahre<b>n</b>, seit vier Tage<b>n</b>.", "Present tense in German where English says \"have been\": Ich <b>lerne</b> seit …", "Seit wann …? = How long / since when?"],
            [("Ich wohne seit einem Jahr in Lüneburg.", "I've lived in Lüneburg for a year."), ("Er ist seit einer Woche krank.", "He's been ill for a week."), ("Ich lerne seit drei Monaten Deutsch.", "I've been learning German for three months."), ("Seit wann wohnst du hier?", "How long have you lived here?")],
            ["✗ seit <b>ein</b> Jahr → ✓ seit <b>einem</b> Jahr", "✗ seit <b>eine</b> Woche → ✓ seit <b>einer</b> Woche", "✗ seit fünf <b>Jahre</b> → ✓ seit fünf <b>Jahren</b>", "✗ Ich <b>habe</b> seit 2022 hier <b>gewohnt</b> (and still do) → ✓ Ich <b>wohne</b> seit 2022 hier"])

RULE = rule(ELS, T, "seit einem Jahr · seit drei Monaten", {l: B(l) for l in ("ru", "de", "en")})
