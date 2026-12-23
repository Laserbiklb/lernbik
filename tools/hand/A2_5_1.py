# A2.5.1 Das Verb wissen (und kennen)
from _lib import rule, note, table

ELS = {
 "weiß": note("ich, er, sie, es → <b>weiß</b> (без окончания!).", "ich, er, sie, es → <b>weiß</b> (ohne Endung!).", "ich, er, sie, es → <b>weiß</b> (no ending!)."),
 "weißt": note("du → <b>weißt</b>.", "du → <b>weißt</b>.", "du → <b>weißt</b>."),
 "wissen": note("wir, sie (они), Sie → <b>wissen</b>.", "wir, sie (Plural), Sie → <b>wissen</b>.", "wir, sie (they), Sie → <b>wissen</b>."),
 "wisst": note("ihr → <b>wisst</b>.", "ihr → <b>wisst</b>.", "ihr → <b>wisst</b>."),
 "kennen": note("Человек, место, вещь (знаком с …) → <b>kennen</b>; факт, ответ → wissen.", "Person, Ort, Sache → <b>kennen</b>; eine Information → wissen.", "A person, place, thing (know = be familiar with) → <b>kennen</b>; a fact → wissen."),
}
O4 = lambda a: ";".join([x for x in ["weiß", "weißt", "wissen", "wisst", "weißen", "kenne"] if x != a][:3])
T = f"""
P|weiß|ich|Ich ___ es nicht.|weiß|{O4('weiß')}|Я не знаю.|I don't know.
P|weiß|er|Er ___ die Antwort.|weiß|{O4('weiß')}|Он знает ответ.|He knows the answer.
T|weiß|ich|Das ___ ich schon.||Это я уже знаю.|I already know that.
E|weiß|sie (Sg.)|Meine Kollegin weißt, wo der Drucker ist.|weißt|weiß|Моя коллега знает, где принтер.|My colleague knows where the printer is.
P|weiß|ich|___ ich nicht, wann der Bus kommt.|Weiß|Weißt;Wissen;Wisst|Не знаю, когда придёт автобус.|I don't know when the bus is coming.
T|weiß|man|Man ___ nie, was passiert.||Никогда не знаешь, что случится.|You never know what will happen.
P|weiß|sie (Sg.)|Meine Schwester ___ viel über Computer.|weiß|{O4('weiß')}|Моя сестра много знает о компьютерах.|My sister knows a lot about computers.
E|weiß|ich|Ich weiße das leider nicht.|weiße|weiß|К сожалению, я этого не знаю.|Unfortunately I don't know that.
P|weiß|er|Weiß ___ schon, dass er die Stelle bekommt?|er|du;ihr;wir|Он уже знает, что получит это место?|Does he already know he's getting the job?
T|weiß|ich|Ich ___ nicht mehr, wie er heißt.||Я уже не помню, как его зовут.|I can't remember what he's called any more.
P|weißt|du|___ du, wo mein Handy ist?|Weißt|Weiß;Wisst;Wissen|Ты не знаешь, где мой телефон?|Do you know where my phone is?
P|weißt|du|Du ___ doch alles!|weißt|{O4('weißt')}|Ты же всё знаешь!|You know everything!
T|weißt|du|___ du die Telefonnummer von Anna?|Weißt|Kennst|Ты знаешь номер телефона Анны?|Do you know Anna's phone number?
E|weißt|du|Weiß du, wann die Party beginnt?|Weiß|Weißt|Ты не знаешь, когда начинается вечеринка?|Do you know when the party starts?
P|weißt|du|Woher ___ du das?|weißt|{O4('weißt')}|Откуда ты это знаешь?|How do you know that?
T|weißt|du|Was ___ du über Lüneburg?||Что ты знаешь о Люнебурге?|What do you know about Lüneburg?
P|weißt|du|___ du schon das Neueste?|Weißt|Weiß;Wisst;Wissen|Ты уже знаешь новость?|Have you heard the latest?
E|weißt|du|Du wisst, dass ich dich mag.|wisst|weißt|Ты знаешь, что ты мне нравишься.|You know that I like you.
P|weißt|du|___ du noch, wie das geht?|Weißt|Weiß;Wisst;Wissen|Ты ещё помнишь, как это делается?|Do you still remember how it works?
T|weißt|du|Du ___ ja, ich bin heute nicht da.||Ты же знаешь, меня сегодня нет.|As you know, I'm not here today.
P|wissen|wir|Wir ___ es noch nicht.|wissen|{O4('wissen')}|Мы этого ещё не знаем.|We don't know yet.
P|wissen|Sie|___ Sie, wo die Toilette ist?|Wissen|Weiß;Weißt;Wisst|Вы не знаете, где туалет?|Do you know where the toilet is?
T|wissen|sie (Pl.)|Die Kinder ___ schon, dass Oma kommt.||Дети уже знают, что приедет бабушка.|The children already know that grandma is coming.
E|wissen|wir|Wir weiß nicht, wo wir parken sollen.|weiß|wissen|Мы не знаем, где нам парковаться.|We don't know where to park.
P|wissen|Sie|Das ___ Sie bestimmt schon.|wissen|{O4('wissen')}|Это вы наверняка уже знаете.|You certainly know that already.
T|wissen|wir|___ wir, wann der Zug kommt?||Мы знаем, когда придёт поезд?|Do we know when the train is coming?
P|wissen|sie (Pl.)|Meine Eltern ___ nichts davon.|wissen|{O4('wissen')}|Мои родители ничего об этом не знают.|My parents know nothing about it.
E|wissen|Sie|Wisst Sie, wie spät es ist?|Wisst|Wissen|Вы не знаете, который час?|Do you know what time it is?
P|wissen|wir|Wir ___ nicht, ob wir kommen können.|wissen|{O4('wissen')}|Мы не знаем, сможем ли прийти.|We don't know if we can come.
T|wissen|Sie|___ Sie schon, wann Sie Urlaub haben?||Вы уже знаете, когда у вас отпуск?|Do you already know when you're on holiday?
P|wisst|ihr|___ ihr, wo der Bahnhof ist?|Wisst|Weiß;Weißt;Wissen|Вы не знаете, где вокзал?|Do you know where the station is?
P|wisst|ihr|Ihr ___ doch, dass ich keine Zeit habe.|wisst|{O4('wisst')}|Вы же знаете, что у меня нет времени.|You know I have no time.
T|wisst|ihr|Was ___ ihr über die neue Kollegin?||Что вы знаете о новой коллеге?|What do you know about the new colleague?
E|wisst|ihr|Wissen ihr schon die Antwort?|Wissen|Wisst|Вы уже знаете ответ?|Do you already know the answer?
P|wisst|ihr|Kinder, ___ ihr, wie spät es ist?|wisst|{O4('wisst')}|Дети, вы знаете, который час?|Children, do you know what time it is?
T|wisst|ihr|___ ihr schon, wohin ihr in Urlaub fahrt?||Вы уже знаете, куда поедете в отпуск?|Do you already know where you're going on holiday?
E|wisst|ihr|Ihr weißt das besser als ich.|weißt|wisst|Вы знаете это лучше меня.|You know that better than I do.
P|wisst|ihr|Woher ___ ihr das?|wisst|{O4('wisst')}|Откуда вы это знаете?|How do you know that?
P|kennen|Person|Ich ___ deinen Bruder.|kenne|weiß;wisse;kennt|Я знаю твоего брата.|I know your brother.
P|kennen|Ort|___ du Hamburg?|Kennst|Weißt;Kenne;Kennt|Ты знаешь Гамбург?|Do you know Hamburg?
P|kennen|Fakt|Ich ___, wo er wohnt.|weiß|kenne;kennen;wisse|Я знаю, где он живёт.|I know where he lives.
E|kennen|Person|Weißt du Frau Klein?|Weißt|Kennst|Ты знаешь госпожу Кляйн?|Do you know Ms Klein?
P|kennen|Sache|Wir ___ das Restaurant, es ist sehr gut.|kennen|wissen;weiß;kennt|Мы знаем этот ресторан, он очень хороший.|We know the restaurant, it's very good.
P|kennen|Fakt|___ Sie, wann das Büro öffnet?|Wissen|Kennen;Kennst;Weiß|Вы не знаете, когда открывается офис?|Do you know when the office opens?
E|kennen|Ort|Ich weiß die Stadt gut.|weiß|kenne|Я хорошо знаю этот город.|I know the town well.
P|kennen|Fakt|Er ___ die Antwort nicht.|weiß|wisst;kennen;weißt|Он не знает ответа.|He doesn't know the answer.
T|kennen|Person|Woher ___ ihr euch? (kennen)|kennt||Откуда вы знаете друг друга?|How do you know each other?
P|kennen|Sache|___ du dieses Lied?|Kennst|Weißt;Kenne;Wisst|Ты знаешь эту песню?|Do you know this song?
O|weiß|wissen|Wo ist der Schlüssel?|Ich weiß es nicht.||Где ключ? — Я не знаю.|Where's the key? — I don't know.
O|weißt|wissen|Frag nach der Uhrzeit.|Weißt du, wie spät es ist?||Спроси, который час. — Ты не знаешь, который час?|Ask what time it is. — Do you know what time it is?
O|kennen|kennen|Der neue Kollege|Kennst du den neuen Kollegen?||Новый коллега. — Ты знаешь нового коллегу?|The new colleague. — Do you know the new colleague?
"""
TAB = lambda h: table(h, [["ich", "<b>weiß</b>"], ["du", "<b>weißt</b>"], ["er / sie / es", "<b>weiß</b>"], ["wir", "<b>wissen</b>"], ["ihr", "<b>wisst</b>"], ["sie / Sie", "<b>wissen</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p>Глагол <b>wissen</b> неправильный: у ich и er/sie/es одна форма <b>weiß</b> — без окончания. "
                "wissen — знать <b>факт</b>, информацию (Ich weiß, wo er wohnt). Знать <b>человека, место, вещь</b> (быть знакомым) — <b>kennen</b> (Ich kenne ihn).</p>" + TAB(["Кто", "Форма"]),
                ["ich и er/sie/es — <b>weiß</b>, du — <b>weißt</b>, ihr — <b>wisst</b>, wir/sie/Sie — <b>wissen</b>.", "После wissen часто идёт придаточное: Ich weiß, <b>dass</b> … / <b>wo</b> … / <b>ob</b> …",
                 "Знаю человека, город, фильм → <b>kennen</b>: Kennst du Anna? Kennst du Hamburg?", "Знаю ответ, адрес, время → <b>wissen</b>: Weißt du die Antwort?"],
                [("Ich weiß es nicht.", "Я не знаю."), ("Weißt du, wo mein Handy ist?", "Ты не знаешь, где мой телефон?"),
                 ("Wir wissen es noch nicht.", "Мы этого ещё не знаем."), ("Kennst du meinen Bruder?", "Ты знаешь моего брата?")],
                ["✗ Er <b>weißt</b> → ✓ Er <b>weiß</b>", "✗ Ich <b>weiße</b> → ✓ Ich <b>weiß</b>", "✗ <b>Weißt</b> du Frau Klein? → ✓ <b>Kennst</b> du Frau Klein?", "✗ Ihr <b>weißt</b> → ✓ Ihr <b>wisst</b>"])
    if lang == "de":
        return ("<p>Das Verb <b>wissen</b> ist unregelmäßig: ich und er/sie/es haben dieselbe Form <b>weiß</b> — ohne Endung. "
                "wissen — eine <b>Information</b> haben (Ich weiß, wo er wohnt). Eine <b>Person, einen Ort, eine Sache</b> — <b>kennen</b> (Ich kenne ihn).</p>" + TAB(["Person", "Form"]),
                ["ich und er/sie/es — <b>weiß</b>, du — <b>weißt</b>, ihr — <b>wisst</b>, wir/sie/Sie — <b>wissen</b>.", "Nach wissen kommt oft ein Nebensatz: Ich weiß, <b>dass</b> … / <b>wo</b> … / <b>ob</b> …",
                 "Person, Stadt, Film → <b>kennen</b>: Kennst du Anna? Kennst du Hamburg?", "Antwort, Adresse, Uhrzeit → <b>wissen</b>: Weißt du die Antwort?"],
                [("Ich weiß es nicht.", ""), ("Weißt du, wo mein Handy ist?", ""), ("Wir wissen es noch nicht.", ""), ("Kennst du meinen Bruder?", "")],
                ["✗ Er <b>weißt</b> → ✓ Er <b>weiß</b>", "✗ Ich <b>weiße</b> → ✓ Ich <b>weiß</b>", "✗ <b>Weißt</b> du Frau Klein? → ✓ <b>Kennst</b> du Frau Klein?", "✗ Ihr <b>weißt</b> → ✓ Ihr <b>wisst</b>"])
    return ("<p>The verb <b>wissen</b> is irregular: ich and er/sie/es share the form <b>weiß</b> — no ending. "
            "wissen means knowing a <b>fact</b> (Ich weiß, wo er wohnt). Knowing a <b>person, place or thing</b> (being familiar with it) is <b>kennen</b> (Ich kenne ihn).</p>" + TAB(["Person", "Form"]),
            ["ich and er/sie/es — <b>weiß</b>, du — <b>weißt</b>, ihr — <b>wisst</b>, wir/sie/Sie — <b>wissen</b>.", "wissen is often followed by a clause: Ich weiß, <b>dass</b> … / <b>wo</b> … / <b>ob</b> …",
             "A person, town, film → <b>kennen</b>: Kennst du Anna? Kennst du Hamburg?", "An answer, address, time → <b>wissen</b>: Weißt du die Antwort?"],
            [("Ich weiß es nicht.", "I don't know."), ("Weißt du, wo mein Handy ist?", "Do you know where my phone is?"),
             ("Wir wissen es noch nicht.", "We don't know yet."), ("Kennst du meinen Bruder?", "Do you know my brother?")],
            ["✗ Er <b>weißt</b> → ✓ Er <b>weiß</b>", "✗ Ich <b>weiße</b> → ✓ Ich <b>weiß</b>", "✗ <b>Weißt</b> du Frau Klein? → ✓ <b>Kennst</b> du Frau Klein?", "✗ Ihr <b>weißt</b> → ✓ Ihr <b>wisst</b>"])

RULE = rule(ELS, T, "Ich weiß es nicht. · Kennst du ihn?", {l: B(l) for l in ("ru", "de", "en")})
