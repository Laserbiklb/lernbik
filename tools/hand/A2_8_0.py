# A2.8.0 Nebensätze mit damit / um … zu
from _lib import rule, note, table

ELS = {
 "damit": note("Разные лица в двух частях (я даю — <b>ты</b> покупаешь) → только <b>damit</b>.", "Verschiedene Subjekte (ich gebe — <b>du</b> kaufst) → nur <b>damit</b>.", "Different subjects (I give — <b>you</b> buy) → only <b>damit</b>."),
 "um": note("Одно и то же лицо → <b>um … zu</b> + инфинитив, без подлежащего.", "Dasselbe Subjekt → <b>um … zu</b> + Infinitiv, ohne Subjekt.", "Same subject → <b>um … zu</b> + infinitive, no subject."),
 "zu": note("<b>zu</b> стоит перед инфинитивом в конце; у отделяемых — внутри: auf<b>zu</b>stehen.", "<b>zu</b> steht vor dem Infinitiv am Ende; bei trennbaren Verben in der Mitte: auf<b>zu</b>stehen.", "<b>zu</b> goes before the infinitive at the end; with separable verbs in the middle: auf<b>zu</b>stehen."),
 "Ende": note("После damit изменяемый глагол — <b>в конце</b>.", "Nach damit steht das konjugierte Verb <b>am Ende</b>.", "After damit the conjugated verb goes <b>at the end</b>."),
}
T = """
P|damit|ich ≠ du|Ich gebe dir Geld, ___ du Brot kaufen kannst.|damit|um;dass;weil|Я даю тебе деньги, чтобы ты купил хлеба.|I'm giving you money so that you can buy bread.
P|damit|ich ≠ die Kinder|Ich koche früh, ___ die Kinder pünktlich essen.|damit|um;dass;denn|Я готовлю рано, чтобы дети поели вовремя.|I cook early so that the children eat on time.
T|damit|ich ≠ du|Ich erkläre es dir noch einmal, ___ du es verstehst.|damit||Я объясню тебе ещё раз, чтобы ты понял.|I'll explain it again so that you understand.
E|damit|ich ≠ er|Ich rufe ihn an, um er nicht vergisst.|um|damit|Я ему позвоню, чтобы он не забыл.|I'll call him so that he doesn't forget.
P|damit|die Lehrerin ≠ wir|Die Lehrerin spricht langsam, ___ wir alles verstehen.|damit|um;dass;weil|Учительница говорит медленно, чтобы мы всё понимали.|The teacher speaks slowly so that we understand everything.
T|damit|wir ≠ der Chef|Wir schicken die Bewerbung heute, ___ der Chef sie morgen liest.|damit||Мы отправим заявление сегодня, чтобы начальник прочитал его завтра.|We'll send the application today so that the boss reads it tomorrow.
P|damit|ich ≠ mein Sohn|Ich helfe meinem Sohn, ___ er die Prüfung schafft.|damit|um;dass;denn|Я помогаю сыну, чтобы он сдал экзамен.|I'm helping my son so that he passes the exam.
E|damit|sie ≠ das Baby|Sie singt leise, um das Baby schläft.|um|damit|Она тихо поёт, чтобы малыш уснул.|She sings quietly so that the baby falls asleep.
P|damit|er ≠ seine Familie|Er arbeitet viel, ___ seine Familie gut leben kann.|damit|um;dass;weil|Он много работает, чтобы его семья могла хорошо жить.|He works a lot so that his family can live well.
T|damit|ich ≠ ihr|Ich schreibe die Adresse auf, ___ ihr den Weg findet.|damit||Я запишу адрес, чтобы вы нашли дорогу.|I'll write the address down so that you find the way.
P|damit|wir ≠ die Nachbarn|Wir sind leise, ___ die Nachbarn schlafen können.|damit|um;dass;weil|Мы тихо, чтобы соседи могли спать.|We're quiet so that the neighbours can sleep.
P|um|ich = ich|Ich lerne Deutsch, ___ in Deutschland zu arbeiten.|um|damit;dass;weil|Я учу немецкий, чтобы работать в Германии.|I'm learning German in order to work in Germany.
P|um|sie = sie|Sie spart Geld, ___ ein Auto zu kaufen.|um|damit;dass;für|Она копит деньги, чтобы купить машину.|She's saving money to buy a car.
T|um|er = er|Er geht in die Stadt, ___ Kleidung zu kaufen.|um||Он идёт в город, чтобы купить одежду.|He's going into town to buy clothes.
E|um|wir = wir|Wir fahren zum Bahnhof, damit den Zug zu nehmen.|damit|um|Мы едем на вокзал, чтобы сесть на поезд.|We're driving to the station to catch the train.
P|um|ich = ich|Ich mache einen Kurs, ___ eine bessere Stelle zu finden.|um|damit;dass;weil|Я прохожу курс, чтобы найти лучшее место.|I'm doing a course to find a better job.
T|um|du = du|Du brauchst einen Pass, ___ ins Ausland zu reisen.|um||Тебе нужен паспорт, чтобы поехать за границу.|You need a passport to travel abroad.
P|um|wir = wir|Wir stehen früh auf, ___ den Bus nicht zu verpassen.|um|damit;dass;weil|Мы встаём рано, чтобы не опоздать на автобус.|We get up early so as not to miss the bus.
E|um|ich = ich|Ich gehe zur Bank, damit Geld abzuheben.|damit|um|Я иду в банк, чтобы снять деньги.|I'm going to the bank to withdraw money.
P|um|sie (Pl.) = sie|Viele Leute kommen nach Deutschland, ___ hier zu studieren.|um|damit;dass;weil|Многие приезжают в Германию, чтобы здесь учиться.|Many people come to Germany to study here.
T|um|ich = ich|Ich brauche das Wörterbuch, ___ den Brief zu verstehen.|um||Мне нужен словарь, чтобы понять письмо.|I need the dictionary to understand the letter.
P|um|er = er|Er macht Sport, ___ gesund zu bleiben.|um|damit;dass;für|Он занимается спортом, чтобы оставаться здоровым.|He does sport to stay healthy.
P|zu|um … zu|Ich lerne viel, um die Prüfung ___ bestehen.|zu|um;damit;für|Я много учусь, чтобы сдать экзамен.|I study a lot to pass the exam.
T|zu|aufstehen|Ich stelle den Wecker, um früh ___. (aufstehen)|aufzustehen||Я ставлю будильник, чтобы рано встать.|I set the alarm to get up early.
E|zu|anrufen|Ich gehe kurz raus, um meinen Vater anrufen.|anrufen|anzurufen|Я ненадолго выйду, чтобы позвонить папе.|I'm popping outside to call my father.
P|zu|anrufen|Ich gehe raus, um meine Mutter ___.|anzurufen|zu anrufen;anrufen;anzuruft|Я выхожу, чтобы позвонить маме.|I'm going outside to call my mother.
T|zu|kennenlernen|Sie geht in den Verein, um neue Leute ___. (kennenlernen)|kennenzulernen|kennen zu lernen|Она идёт в клуб, чтобы познакомиться с новыми людьми.|She joins the club to meet new people.
P|zu|um … zu|Er braucht Geld, um eine Wohnung zu ___.|mieten|mietet;gemietet;miete|Ему нужны деньги, чтобы снять квартиру.|He needs money to rent a flat.
E|zu|teilnehmen|Ich habe Urlaub genommen, um am Kurs teilnehmen.|teilnehmen|teilzunehmen|Я взял отпуск, чтобы участвовать в курсе.|I took time off to take part in the course.
T|zu|abholen|Ich fahre zum Flughafen, um meinen Bruder ___. (abholen)|abzuholen||Я еду в аэропорт, чтобы встретить брата.|I'm driving to the airport to pick up my brother.
P|zu|ausgeben|Ich spare, um nicht zu viel Geld ___.|auszugeben|zu ausgeben;ausgeben;ausgegeben|Я экономлю, чтобы не тратить слишком много денег.|I'm saving so as not to spend too much money.
T|zu|um … zu|Wir gehen in den Park, um Fußball ___ spielen.|zu||Мы идём в парк, чтобы поиграть в футбол.|We're going to the park to play football.
P|Ende|damit … Verb|Ich gebe dir den Schlüssel, damit du die Tür ___ kannst.|öffnen|öffnest;geöffnet;zu öffnen|Я даю тебе ключ, чтобы ты мог открыть дверь.|I'm giving you the key so that you can open the door.
T|Ende|damit … Verb|Sprich lauter, damit alle dich ___! (hören)|hören||Говори громче, чтобы все тебя слышали!|Speak louder so that everyone hears you!
O|Ende|damit … Verb|Die Kinder sollen gut schlafen.|Wir sind leise, damit die Kinder gut schlafen.|Damit die Kinder gut schlafen, sind wir leise.|Дети должны хорошо спать. — Мы тихо, чтобы дети хорошо спали.|The children should sleep well. — We're quiet so that the children sleep well.
O|Ende|damit … Verb|Du sollst pünktlich sein.|Ich wecke dich, damit du pünktlich bist.|Damit du pünktlich bist, wecke ich dich.|Ты должен быть вовремя. — Я тебя разбужу, чтобы ты был вовремя.|You should be on time. — I'll wake you so that you're on time.
O|Ende|um … zu|Ziel: Deutsch lernen|Ich mache einen Kurs, um Deutsch zu lernen.|Um Deutsch zu lernen, mache ich einen Kurs.|Цель: выучить немецкий. — Я прохожу курс, чтобы выучить немецкий.|Goal: learn German. — I'm doing a course to learn German.
O|Ende|damit … können|Er soll gut arbeiten können.|Er bekommt einen Laptop, damit er gut arbeiten kann.|Damit er gut arbeiten kann, bekommt er einen Laptop.|Он должен хорошо работать. — Он получит ноутбук, чтобы мог хорошо работать.|He should be able to work well. — He gets a laptop so that he can work well.
P|Ende|damit … Verb|Ich erkläre es langsam, damit du es ___.|verstehst|verstehen;verstanden;zu verstehen|Я объясняю медленно, чтобы ты понял.|I'm explaining it slowly so that you understand it.
O|Ende|um … zu|Ziel: früh aufstehen|Ich gehe früh ins Bett, um früh aufzustehen.|Um früh aufzustehen, gehe ich früh ins Bett.|Цель: рано встать. — Я рано ложусь, чтобы рано встать.|Goal: get up early. — I go to bed early to get up early.
T|Ende|damit … Verb|Ich schreibe dir die Nummer auf, damit du mich anrufen ___. (können)|kannst||Я запишу тебе номер, чтобы ты мог мне позвонить.|I'll write down the number so that you can call me.
O|Ende|damit … Verb|Alle sollen es wissen.|Ich sage es laut, damit alle es wissen.|Ich sage es laut, damit es alle wissen.;Damit alle es wissen, sage ich es laut.;Damit es alle wissen, sage ich es laut.|Все должны это знать. — Я говорю громко, чтобы все знали.|Everyone should know. — I'm saying it out loud so that everyone knows.
P|Ende|damit … Verb|Mach das Fenster zu, damit es nicht so kalt ___.|ist|sein;bist;sind|Закрой окно, чтобы не было так холодно.|Close the window so that it isn't so cold.
O|Ende|um … zu|Ziel: Geld abheben|Er geht zur Bank, um Geld abzuheben.|Um Geld abzuheben, geht er zur Bank.|Цель: снять деньги. — Он идёт в банк, чтобы снять деньги.|Goal: withdraw money. — He's going to the bank to withdraw money.
T|Ende|damit … Verb|Ich helfe dir, damit du schneller fertig ___. (sein)|bist||Я помогу тебе, чтобы ты быстрее закончил.|I'll help you so that you finish faster.
P|damit|der Arzt ≠ ich|Der Arzt gibt mir Tabletten, ___ ich schnell gesund werde.|damit|um;dass;weil|Врач даёт мне таблетки, чтобы я быстро выздоровел.|The doctor gives me tablets so that I get well quickly.
P|um|ich = ich|Ich gehe zum Bürgeramt, ___ meinen Pass abzuholen.|um|damit;dass;weil|Я иду в бюро, чтобы забрать паспорт.|I'm going to the citizens' office to collect my passport.
O|um|um … zu|Ziel: neue Leute kennenlernen|Sie geht in den Verein, um neue Leute kennenzulernen.|Um neue Leute kennenzulernen, geht sie in den Verein.|Цель: новые знакомства. — Она идёт в клуб, чтобы познакомиться с людьми.|Goal: meet new people. — She joins the club to meet new people.
O|damit|damit|Die Gäste sollen satt werden.|Wir kochen viel, damit die Gäste satt werden.|Damit die Gäste satt werden, kochen wir viel.|Гости должны наесться. — Мы много готовим, чтобы гости наелись.|The guests should get enough to eat. — We cook a lot so that the guests get full.
P|um|wir = wir|Wir sparen jeden Monat, ___ im Sommer zu verreisen.|um|damit;dass;weil|Мы копим каждый месяц, чтобы летом поехать в путешествие.|We save every month to go away in the summer.
"""
TAB = lambda h: table(h, [["ich ≠ du", "Ich gebe dir Geld, <b>damit</b> du Brot kaufen <b>kannst</b>."], ["ich = ich", "Ich lerne Deutsch, <b>um</b> in Deutschland <b>zu</b> arbeiten."], ["ich = ich", "Ich lerne Deutsch, <b>damit</b> ich in Deutschland arbeiten <b>kann</b>."]])
def B(lang):
    if lang == "ru":
        return ("<p>Цель («чтобы») выражают двумя способами. <b>damit</b> + подлежащее + … + глагол в конце (Ende). "
                "<b>um … zu</b> + инфинитив — без подлежащего. Если в обеих частях <b>разные лица</b> — только damit. "
                "Если лицо одно — можно оба, но чаще говорят um … zu. У отделяемых глаголов <b>zu</b> стоит внутри: auf<b>zu</b>stehen.</p>" + TAB(["Кто", "Пример"]),
                ["Кто делает действие в первой части? А во второй?", "Разные (я → ты) → <b>damit</b>: Ich gebe dir Geld, damit <b>du</b> … kaufen kannst.",
                 "Один и тот же (я → я) → <b>um … zu</b>: Ich lerne, um … <b>zu</b> arbeiten.", "После damit — глагол в конец; после um — <b>zu + инфинитив</b> в конец."],
                [("Ich gebe dir Geld, damit du Brot kaufen kannst.", "Я даю тебе деньги, чтобы ты мог купить хлеба."), ("Ich lerne Deutsch, um in Deutschland zu arbeiten.", "Я учу немецкий, чтобы работать в Германии."),
                 ("Ich stehe früh auf, um den Bus nicht zu verpassen.", "Я встаю рано, чтобы не опоздать на автобус."), ("Ich stelle den Wecker, um früh aufzustehen.", "Я ставлю будильник, чтобы рано встать.")],
                ["✗ Ich rufe ihn an, <b>um</b> er nicht vergisst. → ✓ <b>damit</b> er nicht vergisst (разные лица)", "✗ um … <b>zu einkaufen</b> → ✓ um … <b>einzukaufen</b>",
                 "✗ damit du verstehst es → ✓ damit du es <b>verstehst</b> (глагол в конец)", "✗ um <b>ich</b> zu arbeiten → ✓ um zu arbeiten (без подлежащего)"])
    if lang == "de":
        return ("<p>Ein Ziel drückt man auf zwei Arten aus: <b>damit</b> + Subjekt + … + Verb am Ende, oder <b>um … zu</b> + Infinitiv ohne Subjekt. "
                "Haben beide Teile <b>verschiedene Subjekte</b>, geht nur damit. Bei gleichem Subjekt geht beides, man sagt aber meist um … zu. "
                "Bei trennbaren Verben steht <b>zu</b> in der Mitte: auf<b>zu</b>stehen.</p>" + TAB(["Subjekte", "Beispiel"]),
                ["Wer tut etwas im ersten Teil, wer im zweiten?", "Verschieden (ich → du) → <b>damit</b>: Ich gebe dir Geld, damit <b>du</b> … kaufen kannst.",
                 "Gleich (ich → ich) → <b>um … zu</b>: Ich lerne, um … <b>zu</b> arbeiten.", "Nach damit kommt das Verb ans Ende; nach um kommt <b>zu + Infinitiv</b> ans Ende."],
                [("Ich gebe dir Geld, damit du Brot kaufen kannst.", ""), ("Ich lerne Deutsch, um in Deutschland zu arbeiten.", ""),
                 ("Ich stehe früh auf, um den Bus nicht zu verpassen.", ""), ("Ich stelle den Wecker, um früh aufzustehen.", "")],
                ["✗ Ich rufe ihn an, <b>um</b> er nicht vergisst. → ✓ <b>damit</b> er nicht vergisst (verschiedene Subjekte)", "✗ um … <b>zu einkaufen</b> → ✓ um … <b>einzukaufen</b>",
                 "✗ damit du verstehst es → ✓ damit du es <b>verstehst</b> (Verb ans Ende)", "✗ um <b>ich</b> zu arbeiten → ✓ um zu arbeiten (ohne Subjekt)"])
    return ("<p>A purpose (\"so that / in order to\") can be said two ways: <b>damit</b> + subject + … + verb at the end (Ende), or <b>um … zu</b> + infinitive with no subject. "
            "If the two parts have <b>different subjects</b>, only damit works. With the same subject both work, but um … zu is more common. "
            "With separable verbs <b>zu</b> goes in the middle: auf<b>zu</b>stehen.</p>" + TAB(["Subjects", "Example"]),
            ["Who does something in the first part, and in the second?", "Different (I → you) → <b>damit</b>: Ich gebe dir Geld, damit <b>du</b> … kaufen kannst.",
             "Same (I → I) → <b>um … zu</b>: Ich lerne, um … <b>zu</b> arbeiten.", "After damit the verb goes to the end; after um, <b>zu + infinitive</b> goes to the end."],
            [("Ich gebe dir Geld, damit du Brot kaufen kannst.", "I'm giving you money so that you can buy bread."), ("Ich lerne Deutsch, um in Deutschland zu arbeiten.", "I'm learning German in order to work in Germany."),
             ("Ich stehe früh auf, um den Bus nicht zu verpassen.", "I get up early so as not to miss the bus."), ("Ich stelle den Wecker, um früh aufzustehen.", "I set the alarm to get up early.")],
            ["✗ Ich rufe ihn an, <b>um</b> er nicht vergisst. → ✓ <b>damit</b> er nicht vergisst (different subjects)", "✗ um … <b>zu einkaufen</b> → ✓ um … <b>einzukaufen</b>",
             "✗ damit du verstehst es → ✓ damit du es <b>verstehst</b> (verb to the end)", "✗ um <b>ich</b> zu arbeiten → ✓ um zu arbeiten (no subject)"])

RULE = rule(ELS, T, "…, damit du kommen kannst · …, um zu arbeiten", {l: B(l) for l in ("ru", "de", "en")})
