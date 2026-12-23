# A2.6.0 Das Verb lassen
from _lib import rule, note, table

ELS = {
 "lasse": note("ich → <b>lasse</b>.", "ich → <b>lasse</b>.", "ich → <b>lasse</b>."),
 "lässt": note("du, er, sie, es → <b>lässt</b> (с умлаутом).", "du, er, sie, es → <b>lässt</b> (mit Umlaut).", "du, er, sie, es → <b>lässt</b> (with umlaut)."),
 "lassen": note("wir, sie (они), Sie → <b>lassen</b>.", "wir, sie (Plural), Sie → <b>lassen</b>.", "wir, sie (they), Sie → <b>lassen</b>."),
 "lasst": note("ihr → <b>lasst</b> (без умлаута).", "ihr → <b>lasst</b> (ohne Umlaut).", "ihr → <b>lasst</b> (no umlaut)."),
 "Ende": note("lassen на 2-м месте, <b>инфинитив — в конце</b>: Ich lasse das Auto <b>reparieren</b>.", "lassen auf Platz 2, <b>Infinitiv am Ende</b>: Ich lasse das Auto <b>reparieren</b>.", "lassen in position 2, <b>infinitive at the end</b>: Ich lasse das Auto <b>reparieren</b>."),
}
T = """
P|lasse|ich|Ich ___ die Wohnung renovieren.|lasse|lässt;lassen;lasst|Я делаю ремонт квартиры (руками мастеров).|I'm having the flat renovated.
P|lasse|ich|Ich ___ mir die Haare schneiden.|lasse|lässt;lasst;lassen|Я стригусь (в парикмахерской).|I'm having my hair cut.
T|lasse|ich|Ich ___ das Auto in der Werkstatt reparieren.||Я ремонтирую машину в мастерской.|I'm having the car repaired at the garage.
E|lasse|ich|Ich lässt den Computer reparieren.|lässt|lasse|Я отдаю компьютер в ремонт.|I'm having the computer repaired.
P|lasse|ich|Morgen ___ ich die Heizung prüfen.|lasse|lässt;lassen;lasst|Завтра я вызову мастера проверить отопление.|Tomorrow I'm having the heating checked.
T|lasse|ich|Ich ___ meinen Anzug reinigen.||Я сдаю костюм в химчистку.|I'm having my suit cleaned.
P|lasse|ich|Ich ___ die Kinder heute länger spielen.|lasse|lässt;lassen;lasst|Сегодня я разрешаю детям поиграть подольше.|I'm letting the children play longer today.
E|lasse|ich|Ich lassen das Fahrrad im Keller.|lassen|lasse|Я оставляю велосипед в подвале.|I'm leaving the bike in the cellar.
P|lasse|ich|Ich ___ meine Brille reparieren.|lasse|lässt;lassen;lasst|Я отдаю очки в ремонт.|I'm having my glasses repaired.
T|lasse|ich|Heute ___ ich das Auto stehen und fahre mit dem Rad.||Сегодня я оставлю машину и поеду на велосипеде.|Today I'm leaving the car and going by bike.
P|lässt|du|___ du das Auto waschen?|Lässt|Lasse;Lasst;Lassen|Ты отдаёшь машину на мойку?|Are you having the car washed?
P|lässt|er|Er ___ sich die Haare schneiden.|lässt|lasst;lasse;lassen|Он стрижётся (у парикмахера).|He's having his hair cut.
T|lässt|sie (Sg.)|Sie ___ die Küche neu streichen.||Она заказывает покраску кухни.|She's having the kitchen repainted.
E|lässt|er|Der Vermieter lasst das Dach reparieren.|lasst|lässt|Арендодатель ремонтирует крышу (через мастеров).|The landlord is having the roof repaired.
P|lässt|du|Warum ___ du den Fernseher nicht reparieren?|lässt|lasst;lasse;lassen|Почему ты не отдашь телевизор в ремонт?|Why don't you have the TV repaired?
T|lässt|du|Du ___ mich nie ausreden!||Ты никогда не даёшь мне договорить!|You never let me finish!
P|lässt|es|Das Wetter ___ uns heute nicht wandern.|lässt|lasst;lassen;lasse|Погода не даёт нам сегодня пойти в поход.|The weather won't let us go hiking today.
E|lässt|du|Lasst du dein Fahrrad immer draußen?|Lasst|Lässt|Ты всегда оставляешь велосипед на улице?|Do you always leave your bike outside?
P|lässt|sie (Sg.)|Meine Mutter ___ mich nicht allein in die Stadt fahren.|lässt|lasst;lassen;lasse|Мама не отпускает меня одного в город.|My mother doesn't let me go into town alone.
T|lässt|er|Er ___ seinen Hund im Garten spielen.||Он пускает собаку поиграть в саду.|He lets his dog play in the garden.
P|lassen|wir|Wir ___ die Wohnung renovieren.|lassen|lasst;lässt;lasse|Мы делаем ремонт квартиры (с мастерами).|We're having the flat renovated.
P|lassen|Sie|___ Sie Ihre Reifen hier wechseln?|Lassen|Lasst;Lässt;Lasse|Вы меняете шины здесь?|Are you having your tyres changed here?
T|lassen|sie (Pl.)|Meine Eltern ___ ein neues Bad einbauen.||Мои родители заказывают новую ванную.|My parents are having a new bathroom put in.
E|lassen|wir|Wir lässt die Kinder bei Oma.|lässt|lassen|Мы оставляем детей у бабушки.|We're leaving the children with grandma.
P|lassen|sie (Pl.)|Viele Leute ___ ihre Steuererklärung machen.|lassen|lässt;lasst;lasse|Многие поручают заполнение налоговой декларации.|Many people have their tax return done for them.
T|lassen|wir|Wir ___ uns eine Pizza liefern.||Мы заказываем доставку пиццы.|We're having a pizza delivered.
P|lassen|Sie|Bitte ___ Sie mich ausreden!|lassen|lasst;lässt;lasse|Пожалуйста, дайте мне договорить!|Please let me finish!
E|lassen|sie (Pl.)|Die Nachbarn lasst den Baum fällen.|lasst|lassen|Соседи заказывают спил дерева.|The neighbours are having the tree cut down.
P|lassen|wir|Heute ___ wir das Essen kommen.|lassen|lasst;lässt;lasse|Сегодня мы закажем еду на дом.|Today we're having food delivered.
T|lassen|Sie|___ Sie Ihr Auto regelmäßig prüfen?||Вы регулярно проверяете машину (у мастеров)?|Do you have your car checked regularly?
P|lasst|ihr|___ ihr die Möbel liefern?|Lasst|Lässt;Lassen;Lasse|Вы заказываете доставку мебели?|Are you having the furniture delivered?
T|lasst|ihr|Warum ___ ihr das Fenster nicht reparieren?||Почему вы не отдадите окно в ремонт?|Why don't you have the window repaired?
E|lasst|ihr|Ihr lässt die Tür immer offen!|lässt|lasst|Вы всегда оставляете дверь открытой!|You always leave the door open!
P|lasst|ihr|Kinder, ___ die Katze schlafen!|lasst|lässt;lassen;lasse|Дети, дайте кошке поспать!|Children, let the cat sleep!
T|lasst|ihr|___ ihr euch die Haare beim Friseur schneiden?||Вы стрижётесь у парикмахера?|Do you have your hair cut at the hairdresser's?
P|lasst|ihr|Ihr ___ eure Sachen überall liegen!|lasst|lässt;lassen;lasse|Вы везде разбрасываете свои вещи!|You leave your things lying around everywhere!
E|lasst|ihr|Lassen ihr uns bitte in Ruhe?|Lassen|Lasst|Оставите нас, пожалуйста, в покое?|Will you please leave us alone?
T|lasst|ihr|Ihr ___ den Hund nicht ins Schlafzimmer, oder?||Вы ведь не пускаете собаку в спальню?|You don't let the dog into the bedroom, do you?
O|Ende|lassen + Infinitiv|Der Computer ist kaputt.|Ich lasse den Computer reparieren.||Компьютер сломался. — Я отдам компьютер в ремонт.|The computer is broken. — I'm having the computer repaired.
O|Ende|lassen + Infinitiv|Die Haare sind zu lang.|Er lässt sich die Haare schneiden.||Волосы слишком длинные. — Он стрижётся.|His hair is too long. — He's having his hair cut.
O|Ende|lassen + Infinitiv|Die Wohnung ist alt.|Wir lassen die Wohnung renovieren.||Квартира старая. — Мы делаем ремонт с мастерами.|The flat is old. — We're having the flat renovated.
O|Ende|lassen + Infinitiv|Keine Zeit zum Kochen|Wir lassen uns eine Pizza liefern.||Нет времени готовить. — Мы закажем пиццу.|No time to cook. — We're having a pizza delivered.
O|Ende|selbst ↔ lassen|Der Elektriker kommt morgen.|Ich lasse die Lampe montieren.||Электрик придёт завтра. — Я поручу ему повесить лампу.|The electrician is coming tomorrow. — I'm having the lamp fitted.
O|Ende|lassen + Infinitiv|Bitte nicht unterbrechen!|Lass mich bitte ausreden!|Bitte lass mich ausreden!|Не перебивай, пожалуйста! — Дай мне договорить!|Please don't interrupt! — Let me finish, please!
P|Ende|selbst ↔ lassen|Ich habe keine Zeit, das Auto selbst zu waschen. Ich lasse es ___.|waschen|wasche;gewaschen;zu waschen|У меня нет времени мыть машину самому. Я отдам её на мойку.|I have no time to wash the car myself. I'm having it washed.
T|Ende|lassen + Infinitiv|Sie lässt ihr Kleid ___. (ändern)|ändern||Она отдаёт платье переделать.|She's having her dress altered.
P|Ende|selbst ↔ lassen|Renovierst du selbst? — Nein, ich lasse die Wohnung ___.|renovieren|renoviere;renoviert;zu renovieren|Ты делаешь ремонт сам? — Нет, нанимаю мастеров.|Are you renovating yourself? — No, I'm having the flat renovated.
T|Ende|lassen + Infinitiv|Wir lassen das Essen ___. (bringen)|bringen||Мы заказываем доставку еды.|We're having the food brought.
O|Ende|lassen + Infinitiv|Neue Fenster|Die Vermieterin lässt neue Fenster einbauen.||Новые окна. — Хозяйка ставит новые окна (через мастеров).|New windows. — The landlady is having new windows put in.
P|lasse|ich|Ich ___ meinen Pass beim Bürgeramt verlängern.|lasse|lässt;lassen;lasst|Я продлеваю паспорт в бюро.|I'm having my passport renewed at the citizens' office.
"""
TAB = lambda h: table(h, [["ich", "<b>lasse</b>"], ["du", "<b>lässt</b>"], ["er / sie / es", "<b>lässt</b>"], ["wir", "<b>lassen</b>"], ["ihr", "<b>lasst</b>"], ["sie / Sie", "<b>lassen</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p><b>lassen</b> + инфинитив в конце (Ende) значит «поручить кому-то сделать» (Ich lasse das Auto reparieren — машину ремонтирую не я, а мастер) "
                "или «позволить, оставить» (Lass mich ausreden! — Дай договорить). У du и er/sie/es — умлаут: <b>lässt</b>; у ihr — без умлаута: <b>lasst</b>.</p>" + TAB(["Кто", "Форма"]),
                ["Делаешь сам → обычный глагол: Ich repariere das Auto.", "Делает кто-то другой для тебя → <b>lassen</b> + инфинитив: Ich <b>lasse</b> das Auto <b>reparieren</b>.",
                 "Формы: ich lasse, du/er <b>lässt</b>, wir/sie lassen, ihr <b>lasst</b>.", "Инфинитив — в самый конец."],
                [("Ich lasse die Wohnung renovieren.", "Я делаю ремонт квартиры (руками мастеров)."), ("Er lässt sich die Haare schneiden.", "Он стрижётся (у парикмахера)."),
                 ("Wir lassen uns eine Pizza liefern.", "Мы заказываем доставку пиццы."), ("Lass mich bitte ausreden!", "Дай мне, пожалуйста, договорить!")],
                ["✗ Ich <b>lässt</b> … → ✓ Ich <b>lasse</b> …", "✗ Er <b>lasst</b> … → ✓ Er <b>lässt</b> … (с умлаутом)", "✗ Ihr <b>lässt</b> … → ✓ Ihr <b>lasst</b> … (без умлаута)", "✗ Ich lasse reparieren das Auto → ✓ Ich lasse das Auto <b>reparieren</b>"])
    if lang == "de":
        return ("<p><b>lassen</b> + Infinitiv am Ende heißt: jemand anderes macht es für mich (Ich lasse das Auto reparieren — die Werkstatt repariert es) "
                "oder: erlauben (Lass mich ausreden!). Bei du und er/sie/es mit Umlaut: <b>lässt</b>; bei ihr ohne Umlaut: <b>lasst</b>.</p>" + TAB(["Person", "Form"]),
                ["Ich mache es selbst → normales Verb: Ich repariere das Auto.", "Jemand macht es für mich → <b>lassen</b> + Infinitiv: Ich <b>lasse</b> das Auto <b>reparieren</b>.",
                 "Formen: ich lasse, du/er <b>lässt</b>, wir/sie lassen, ihr <b>lasst</b>.", "Der Infinitiv steht ganz am Ende."],
                [("Ich lasse die Wohnung renovieren.", ""), ("Er lässt sich die Haare schneiden.", ""), ("Wir lassen uns eine Pizza liefern.", ""), ("Lass mich bitte ausreden!", "")],
                ["✗ Ich <b>lässt</b> … → ✓ Ich <b>lasse</b> …", "✗ Er <b>lasst</b> … → ✓ Er <b>lässt</b> … (mit Umlaut)", "✗ Ihr <b>lässt</b> … → ✓ Ihr <b>lasst</b> … (ohne Umlaut)", "✗ Ich lasse reparieren das Auto → ✓ Ich lasse das Auto <b>reparieren</b>"])
    return ("<p><b>lassen</b> + infinitive at the end (Ende) means someone else does it for me (Ich lasse das Auto reparieren — the garage repairs it) "
            "or: to let (Lass mich ausreden! — Let me finish). du and er/sie/es have an umlaut: <b>lässt</b>; ihr has none: <b>lasst</b>.</p>" + TAB(["Person", "Form"]),
            ["You do it yourself → normal verb: Ich repariere das Auto.", "Someone does it for you → <b>lassen</b> + infinitive: Ich <b>lasse</b> das Auto <b>reparieren</b>.",
             "Forms: ich lasse, du/er <b>lässt</b>, wir/sie lassen, ihr <b>lasst</b>.", "The infinitive goes right at the end."],
            [("Ich lasse die Wohnung renovieren.", "I'm having the flat renovated."), ("Er lässt sich die Haare schneiden.", "He's having his hair cut."),
             ("Wir lassen uns eine Pizza liefern.", "We're having a pizza delivered."), ("Lass mich bitte ausreden!", "Let me finish, please!")],
            ["✗ Ich <b>lässt</b> … → ✓ Ich <b>lasse</b> …", "✗ Er <b>lasst</b> … → ✓ Er <b>lässt</b> … (umlaut)", "✗ Ihr <b>lässt</b> … → ✓ Ihr <b>lasst</b> … (no umlaut)", "✗ Ich lasse reparieren das Auto → ✓ Ich lasse das Auto <b>reparieren</b>"])

RULE = rule(ELS, T, "Ich lasse die Wohnung renovieren.", {l: B(l) for l in ("ru", "de", "en")})
