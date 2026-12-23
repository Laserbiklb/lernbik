# A1.5.2 Zeit im Satz
from _lib import rule, note, table

ELS = {
 "Montag": note("Время <b>первым</b> → глагол вторым, подлежащее третьим: Am <b>Montag</b> spiele ich Fußball.", "Zeit auf Position 1 → Verb Position 2, Subjekt danach: Am <b>Montag</b> spiele ich Fußball.", "Time <b>first</b> → verb second, subject third: Am <b>Montag</b> spiele ich Fußball."),
 "morgen": note("Подлежащее первым → время обычно сразу после глагола: Ich fahre <b>morgen</b> nach Berlin.", "Subjekt auf Position 1 → Zeit meist nach dem Verb: Ich fahre <b>morgen</b> nach Berlin.", "Subject first → the time usually comes right after the verb: Ich fahre <b>morgen</b> nach Berlin."),
 "Wann": note("Вопрос о времени — <b>Wann</b>? Ответ: время + глагол + подлежащее: Wann kommst du? — Um acht komme ich.", "<b>Wann</b>? — Antwort mit Zeit vorn: Um acht komme ich.", "The time question is <b>Wann</b>? Answer: time + verb + subject: Wann kommst du? — Um acht komme ich."),
}
T = """
P|Montag|Zeit + Verb + Subjekt|Am Montag ___ Fußball.|spiele ich|ich spiele;spielen ich;ich spielen|В понедельник я играю в футбол.|On Monday I play football.
P|Montag|Zeit + Verb + Subjekt|Heute ___ keine Zeit.|habe ich|ich habe;hat ich;ich hat|Сегодня у меня нет времени.|I don't have time today.
O|Montag|Zeit + Verb + Subjekt|am Sonntag — ich — lange — schlafen|Am Sonntag schlafe ich lange.|Ich schlafe am Sonntag lange.|В воскресенье — я — долго — спать. — В воскресенье я долго сплю.|On Sunday — I — long — sleep. — On Sundays I sleep in.
T|Montag|Zeit + Verb + Subjekt|Morgen ___ wir nach Hamburg. (fahren)|fahren||Завтра мы едем в Гамбург.|Tomorrow we're going to Hamburg.
P|Montag|Zeit + Verb + Subjekt|Um acht Uhr ___ der Kurs.|beginnt|beginnen;der Kurs beginnt;beginnst|В восемь начинается курс.|The course starts at eight.
O|Montag|Zeit + Verb + Subjekt|heute Abend — wir — Pizza — essen|Heute Abend essen wir Pizza.|Wir essen heute Abend Pizza.|Сегодня вечером — мы — пицца — есть. — Сегодня вечером мы едим пиццу.|This evening — we — pizza — eat. — This evening we're having pizza.
E|Montag|Zeit + Verb + Subjekt|Am Freitag arbeitest ich nicht.|arbeitest|arbeite|В пятницу я не работаю.|I don't work on Friday.
P|Montag|Zeit + Verb + Subjekt|Im Sommer ___ wir ans Meer.|fahren|wir fahren;fahrt;fährt|Летом мы едем на море.|In summer we go to the seaside.
O|Montag|Zeit + Verb + Subjekt|jeden Morgen — er — Kaffee — trinken|Jeden Morgen trinkt er Kaffee.|Er trinkt jeden Morgen Kaffee.|Каждое утро — он — кофе — пить. — Каждое утро он пьёт кофе.|Every morning — he — coffee — drink. — Every morning he drinks coffee.
T|Montag|Zeit + Verb + Subjekt|Am Wochenende ___ ich meine Eltern. (besuchen)|besuche||На выходных я навещаю родителей.|At the weekend I visit my parents.
P|Montag|Zeit + Verb + Subjekt|Nach dem Essen ___ einen Spaziergang.|machen wir|wir machen;macht wir;wir macht|После еды мы гуляем.|After the meal we go for a walk.
O|Montag|Zeit + Verb + Subjekt|um sieben — die Kinder — aufstehen|Um sieben stehen die Kinder auf.|Die Kinder stehen um sieben auf.|В семь — дети — вставать. — В семь дети встают.|At seven — the children — get up. — At seven the children get up.
E|Montag|Zeit + Verb + Subjekt|Am Dienstag hat wir Deutschkurs.|hat|haben|Во вторник у нас курс немецкого.|On Tuesday we have German class.
P|Montag|Zeit + Verb + Subjekt|Morgen ___ meine Schwester Geburtstag.|hat|haben;hast;meine hat|Завтра у моей сестры день рождения.|Tomorrow is my sister's birthday.
O|Montag|Zeit + Verb + Subjekt|im Winter — es — oft — schneien|Im Winter schneit es oft.|Es schneit im Winter oft.;Oft schneit es im Winter.|Зимой — оно — часто — идти снег. — Зимой часто идёт снег.|In winter — it — often — snow. — It often snows in winter.
T|Montag|Zeit + Verb + Subjekt|Am Abend ___ ich fern. (sehen)|sehe||Вечером я смотрю телевизор.|In the evening I watch TV.
P|Montag|Zeit + Verb + Subjekt|Jetzt ___ du Pause.|hast|du hast;habe;hat|Теперь у тебя перерыв.|Now you have a break.
P|morgen|Subjekt + Verb + Zeit|Ich fahre ___ nach Berlin.|morgen|am morgen;der Morgen;morgens am|Я завтра еду в Берлин.|I'm going to Berlin tomorrow.
O|morgen|Subjekt + Verb + Zeit|ich — heute — ins Kino — gehen|Ich gehe heute ins Kino.|Heute gehe ich ins Kino.|Я — сегодня — в кино — идти. — Я сегодня иду в кино.|I — today — to the cinema — go. — I'm going to the cinema today.
P|morgen|Subjekt + Verb + Zeit|Wir ___ am Samstag einen Ausflug.|machen|macht;machen wir;mache|В субботу мы едем на экскурсию.|We're going on a trip on Saturday.
T|morgen|Subjekt + Verb + Zeit|Er ___ jeden Tag um sechs auf. (stehen)|steht||Он каждый день встаёт в шесть.|He gets up at six every day.
O|morgen|Subjekt + Verb + Zeit|wir — am Freitag — zum Arzt — gehen|Wir gehen am Freitag zum Arzt.|Am Freitag gehen wir zum Arzt.|Мы — в пятницу — к врачу — идти. — В пятницу мы идём к врачу.|We — on Friday — to the doctor — go. — We're going to the doctor on Friday.
E|morgen|Subjekt + Verb + Zeit|Ich arbeite heute am acht bis vier.|am|von|Сегодня я работаю с восьми до четырёх.|Today I work from eight to four.
P|morgen|Subjekt + Verb + Zeit|Anna ___ heute nicht.|kommt|kommen;kommst;kommt sie|Анна сегодня не придёт.|Anna isn't coming today.
O|morgen|Subjekt + Verb + Zeit|mein Bruder — im Mai — heiraten|Mein Bruder heiratet im Mai.|Im Mai heiratet mein Bruder.|Мой брат — в мае — жениться. — Мой брат женится в мае.|My brother — in May — marry. — My brother is getting married in May.
O|morgen|Subjekt + Verb + Zeit|ich — heute — Zeit — haben|Ich habe heute Zeit.|Heute habe ich Zeit.|Я — сегодня — время — иметь. — У меня сегодня есть время.|I — today — time — have. — I have time today.
P|morgen|Subjekt + Verb + Zeit|Wir essen ___ um sieben.|abends|am Abends;der Abend;abend|Мы ужинаем вечером в семь.|We have dinner at seven in the evening.
O|morgen|Subjekt + Verb + Zeit|die Kinder — nachmittags — Fußball — spielen|Die Kinder spielen nachmittags Fußball.|Nachmittags spielen die Kinder Fußball.|Дети — днём — в футбол — играть. — Дети после обеда играют в футбол.|The children — in the afternoon — football — play. — The children play football in the afternoon.
E|morgen|Subjekt + Verb + Zeit|Wir haben um Montag einen Termin.|um|am|У нас встреча в понедельник.|We have an appointment on Monday.
P|morgen|Subjekt + Verb + Zeit|Mein Mann arbeitet ___ Wochenende.|am|im;um;an|Мой муж работает на выходных.|My husband works at the weekend.
T|morgen|Subjekt + Verb + Zeit|Wir fliegen ___ Juli nach Spanien. (in + dem)|im||Мы летим в Испанию в июле.|We're flying to Spain in July.
O|morgen|Subjekt + Verb + Zeit|ich — jetzt — nach Hause — gehen|Ich gehe jetzt nach Hause.|Jetzt gehe ich nach Hause.|Я — сейчас — домой — идти. — Я сейчас иду домой.|I — now — home — go. — I'm going home now.
P|morgen|Subjekt + Verb + Zeit|Du kommst immer ___.|zu spät|spät zu;zu später;am spät|Ты всегда опаздываешь.|You're always late.
O|morgen|Subjekt + Verb + Zeit|sie — morgen — Geburtstag — haben|Sie hat morgen Geburtstag.|Morgen hat sie Geburtstag.|Она — завтра — день рождения — иметь. — У неё завтра день рождения.|She — tomorrow — birthday — have. — It's her birthday tomorrow.
P|Montag|Zeit + Verb + Subjekt|Am Nachmittag ___ die Kinder Hausaufgaben.|machen|die Kinder machen;macht;machst|После обеда дети делают уроки.|In the afternoon the children do their homework.
P|Wann|Wann?|___ kommst du? — Um acht.|Wann|Wo;Wie;Was|Когда ты придёшь? — В восемь.|When are you coming? — At eight.
P|Wann|Antwort|Wann hast du Zeit? — Am Montag ___ Zeit.|habe ich|ich habe;hat ich;habe mich|Когда у тебя есть время? — В понедельник.|When do you have time? — I have time on Monday.
O|Wann|Wann?|Frage: der Kurs — beginnen — wann|Wann beginnt der Kurs?||Вопрос: курс — начинаться — когда. — Когда начинается курс?|Question: the course — start — when. — When does the course start?
T|Wann|Wann?|___ fährt der Zug? — Um 10:15.|Wann||Когда отправляется поезд? — В 10:15.|When does the train leave? — At 10:15.
E|Wann|Wann?|Wo hast du Geburtstag? — Im Mai.|Wo|Wann|Когда у тебя день рождения? — В мае.|When is your birthday? — In May.
O|Wann|Antwort|Wann gehst du schlafen? — um elf — ich|Um elf gehe ich schlafen.|Ich gehe um elf schlafen.|Когда ты ложишься спать? — в одиннадцать — я. — Я ложусь спать в одиннадцать.|When do you go to bed? — at eleven — I. — I go to bed at eleven.
P|Wann|Antwort|Wann kommt Oma? — Morgen ___ Oma.|kommt|Oma kommt;kommen;kommst|Когда приедет бабушка? — Завтра.|When is Grandma coming? — Tomorrow.
T|Wann|Antwort|Wann arbeitest du? — Am Wochenende ___ ich. (arbeiten)|arbeite||Когда ты работаешь? — На выходных.|When do you work? — At the weekend.
O|Wann|Wann?|Frage: ihr — in Urlaub — fahren — wann|Wann fahrt ihr in Urlaub?||Вопрос: вы — в отпуск — ехать — когда. — Когда вы едете в отпуск?|Question: you (all) — on holiday — go — when. — When are you going on holiday?
P|Wann|Wann?|Wann ___ der Supermarkt auf?|macht|machen;macht er;mach|Когда открывается супермаркет?|When does the supermarket open?
E|Wann|Antwort|Wann kommt der Bus? — Um zehn Minuten kommt er.|Um|In|Когда придёт автобус? — Через десять минут.|When is the bus coming? — In ten minutes.
O|Wann|Antwort|Wann lernst du Deutsch? — abends — ich|Abends lerne ich Deutsch.|Ich lerne abends Deutsch.|Когда ты учишь немецкий? — вечером — я. — Вечером я учу немецкий.|When do you study German? — in the evening — I. — I study German in the evening.
T|Wann|Wann?|___ beginnt der Film? — Um 20 Uhr.|Wann||Когда начинается фильм? — В 20 часов.|When does the film start? — At 8 pm.
P|Wann|Antwort|Wann treffen wir uns? — Um drei ___ wir uns.|treffen|wir treffen;trefft;trifft|Когда мы встречаемся? — В три.|When are we meeting? — At three.
P|Wann|Wann?|___ hast du Urlaub? — Im August.|Wann|Wo;Wer;Wie|Когда у тебя отпуск? — В августе.|When is your holiday? — In August.
T|Wann|Antwort|Wann isst du zu Mittag? — Um zwölf ___ ich. (essen)|esse||Когда ты обедаешь? — В двенадцать.|When do you have lunch? — At twelve.
"""
TAB = lambda h: table(["1", "2", "3", "…"], [["Ich", "<b>spiele</b>", "am Montag", "Fußball."], ["Am Montag", "<b>spiele</b>", "ich", "Fußball."], ["Heute", "<b>habe</b>", "ich", "keine Zeit."], ["Wann", "<b>kommst</b>", "du?", ""]])
def B(lang):
    if lang == "ru":
        return ("<p>В немецком предложении глагол всегда на <b>2-м месте</b>. Если первым стоит время (Am Montag, Heute, Um acht), то подлежащее идёт <b>после</b> глагола: Am Montag <b>spiele ich</b> Fußball. "
                "Если первым подлежащее, время обычно ставим сразу после глагола: Ich fahre <b>morgen</b> nach Berlin. Вопрос о времени — <b>Wann</b>?</p>" + TAB(None),
                ["Время впереди → <b>глагол + подлежащее</b>: Heute <b>habe ich</b> …", "Подлежащее впереди → время после глагола: Ich habe <b>heute</b> …", "Глагол всегда второй, что бы ни стояло первым.", "Wann? — Um acht / Am Montag / Im Mai."],
                [("Am Montag spiele ich Fußball.", "В понедельник я играю в футбол."), ("Ich fahre morgen nach Berlin.", "Я завтра еду в Берлин."), ("Heute habe ich keine Zeit.", "Сегодня у меня нет времени."), ("Wann kommst du?", "Когда ты придёшь?")],
                ["✗ Am Montag <b>ich spiele</b> → ✓ Am Montag <b>spiele ich</b>", "✗ Heute <b>ich habe</b> → ✓ Heute <b>habe ich</b>", "✗ <b>Wo</b> hast du Geburtstag? → ✓ <b>Wann</b> …?", "✗ Am Dienstag <b>hat</b> wir … → ✓ … <b>haben</b> wir …"])
    if lang == "de":
        return ("<p>Das Verb steht immer auf <b>Position 2</b>. Zeit auf Position 1 → Subjekt nach dem Verb: Am Montag spiele ich Fußball. Subjekt vorn → Zeit meist nach dem Verb: Ich fahre morgen nach Berlin. Frage: <b>Wann</b>?</p>" + TAB(None),
                ["Zeit vorn → Verb + Subjekt.", "Subjekt vorn → Zeit nach dem Verb.", "Verb immer Position 2.", "Wann? — Um acht / Am Montag."],
                [("Am Montag spiele ich Fußball.", ""), ("Ich fahre morgen nach Berlin.", ""), ("Heute habe ich keine Zeit.", ""), ("Wann kommst du?", "")],
                ["✗ Am Montag <b>ich spiele</b> → ✓ Am Montag <b>spiele ich</b>", "✗ Heute <b>ich habe</b> → ✓ Heute <b>habe ich</b>", "✗ <b>Wo</b> hast du Geburtstag? → ✓ <b>Wann</b> …?", "✗ Am Dienstag <b>hat</b> wir … → ✓ … <b>haben</b> wir …"])
    return ("<p>In a German sentence the verb is always in <b>position 2</b>. If a time comes first (Am Montag, Heute, Um acht), the subject goes <b>after</b> the verb: Am Montag <b>spiele ich</b> Fußball. "
            "If the subject comes first, the time usually goes right after the verb: Ich fahre <b>morgen</b> nach Berlin. The time question is <b>Wann</b>?</p>" + TAB(None),
            ["Time first → <b>verb + subject</b>: Heute <b>habe ich</b> …", "Subject first → time after the verb: Ich habe <b>heute</b> …", "The verb is always second, whatever comes first.", "Wann? — Um acht / Am Montag / Im Mai."],
            [("Am Montag spiele ich Fußball.", "On Monday I play football."), ("Ich fahre morgen nach Berlin.", "I'm going to Berlin tomorrow."), ("Heute habe ich keine Zeit.", "I don't have time today."), ("Wann kommst du?", "When are you coming?")],
            ["✗ Am Montag <b>ich spiele</b> → ✓ Am Montag <b>spiele ich</b>", "✗ Heute <b>ich habe</b> → ✓ Heute <b>habe ich</b>", "✗ <b>Wo</b> hast du Geburtstag? → ✓ <b>Wann</b> …?", "✗ Am Dienstag <b>hat</b> wir … → ✓ … <b>haben</b> wir …"])

RULE = rule(ELS, T, "Am Montag spiele ich Fußball.", {l: B(l) for l in ("ru", "de", "en")})
