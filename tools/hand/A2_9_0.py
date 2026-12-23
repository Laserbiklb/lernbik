# A2.9.0 Ratschläge: sollte + Infinitiv
from _lib import rule, note, table

TAB = lambda h: table(h, [["ich", "<b>sollte</b>"], ["du", "<b>solltest</b>"], ["er / sie / es", "<b>sollte</b>"], ["wir", "<b>sollten</b>"], ["ihr", "<b>solltet</b>"], ["sie / Sie", "<b>sollten</b>"]])
ELS = {
 "sollte": note("ich, er, sie, es → <b>sollte</b>.", "ich, er, sie, es → <b>sollte</b>.", "ich, er, sie, es → <b>sollte</b>."),
 "solltest": note("du → <b>solltest</b>.", "du → <b>solltest</b>.", "du → <b>solltest</b>."),
 "sollten": note("wir, sie (они), Sie (вы) → <b>sollten</b>.", "wir, sie (Plural), Sie → <b>sollten</b>.", "wir, sie (they), Sie (you) → <b>sollten</b>."),
 "solltet": note("ihr → <b>solltet</b>.", "ihr → <b>solltet</b>.", "ihr → <b>solltet</b>."),
 "Ende": note("sollte — на 2-м месте, <b>инфинитив в конце</b>.", "sollte auf Platz 2, <b>Infinitiv am Ende</b>.", "sollte in position 2, <b>infinitive at the end</b>."),
}
T = """
P|sollte|ich|Ich ___ mehr Sport machen.|sollte|solltest;sollten;solltet|Мне стоило бы больше заниматься спортом.|I should do more sport.
P|sollte|er|Er hustet. Er ___ zum Arzt gehen.|sollte|solltest;sollten;solltet|Он кашляет. Ему стоило бы сходить к врачу.|He's coughing. He should go to the doctor.
T|sollte|sie (Sg.)|Meine Mutter ___ weniger arbeiten.||Маме стоило бы меньше работать.|My mother should work less.
E|sollte|ich|Ich solltest früher ins Bett gehen.|solltest|sollte|Мне стоило бы ложиться спать раньше.|I should go to bed earlier.
P|sollte|man|Man ___ jeden Tag genug Wasser trinken.|sollte|sollten;solltest;solltet|Каждый день стоит пить достаточно воды.|You should drink enough water every day.
T|sollte|ich|Ich ___ mehr Obst essen.||Мне стоило бы есть больше фруктов.|I should eat more fruit.
P|sollte|es|Das Kind hat Fieber. Es ___ im Bett bleiben.|sollte|sollten;solltest;solltet|У ребёнка температура. Ему стоило бы полежать в постели.|The child has a temperature. It should stay in bed.
E|sollte|er|Dein Bruder sollten nicht so viel rauchen.|sollten|sollte|Твоему брату не стоило бы столько курить.|Your brother shouldn't smoke so much.
P|sollte|sie (Sg.)|Sie ist immer müde. Sie ___ mehr schlafen.|sollte|solltest;solltet;sollen|Она всё время уставшая. Ей стоило бы больше спать.|She's always tired. She should sleep more.
T|sollte|man|Bei Erkältung ___ man viel Tee trinken.||При простуде стоит пить много чая.|With a cold you should drink lots of tea.
P|sollte|ich|Was ___ ich gegen Kopfschmerzen tun?|sollte|solltest;sollten;solltet|Что мне делать от головной боли?|What should I do about a headache?
P|solltest|du|Du ___ mehr schlafen.|solltest|sollte;sollten;solltet|Тебе стоило бы больше спать.|You should sleep more.
T|solltest|du|Du ___ nicht so viel Kaffee trinken.||Тебе не стоило бы пить столько кофе.|You shouldn't drink so much coffee.
E|solltest|du|Du sollte mal einen Tag Pause machen.|sollte|solltest|Тебе стоило бы сделать денёк перерыва.|You should take a day off.
P|solltest|du|___ du nicht lieber zu Hause bleiben?|Solltest|Sollte;Sollten;Solltet|Не лучше ли тебе остаться дома?|Shouldn't you rather stay at home?
T|solltest|du|Du bist erkältet. Du ___ einen Schal tragen.||Ты простужен. Тебе стоило бы надеть шарф.|You've got a cold. You should wear a scarf.
P|solltest|du|Du ___ öfter zu Fuß gehen.|solltest|sollte;solltet;sollten|Тебе стоило бы чаще ходить пешком.|You should walk more often.
E|solltest|du|Du sollten weniger Süßigkeiten essen.|sollten|solltest|Тебе стоило бы есть меньше сладкого.|You should eat fewer sweets.
P|solltest|du|Du hast Rückenschmerzen? Du ___ Yoga machen.|solltest|sollte;solltet;sollten|У тебя болит спина? Тебе стоило бы заниматься йогой.|Your back hurts? You should do yoga.
T|solltest|du|Du ___ dich gesund ernähren.||Тебе стоило бы правильно питаться.|You should eat healthily.
P|sollten|Sie|Herr Weber, Sie ___ weniger Zucker essen.|sollten|solltet;sollte;solltest|Господин Вебер, вам стоило бы есть меньше сахара.|Mr Weber, you should eat less sugar.
P|sollten|wir|Wir ___ öfter spazieren gehen.|sollten|solltet;sollte;solltest|Нам стоило бы чаще гулять.|We should go for walks more often.
T|sollten|Sie|___ Sie nicht einen Termin beim Arzt machen?||Не стоило бы вам записаться к врачу?|Shouldn't you make an appointment with the doctor?
E|sollten|sie (Pl.)|Die Kinder solltet mehr draußen spielen.|solltet|sollten|Детям стоило бы больше играть на улице.|The children should play outside more.
P|sollten|sie (Pl.)|Viele Leute ___ mehr Gemüse essen.|sollten|sollte;solltet;solltest|Многим стоило бы есть больше овощей.|Many people should eat more vegetables.
T|sollten|wir|Wir ___ heute früh schlafen gehen.||Нам стоило бы сегодня рано лечь.|We should go to bed early tonight.
P|sollten|Sie|Herr Klein, Sie ___ nicht mehr rauchen.|sollten|sollte;solltest;solltet|Господин Кляйн, вам не стоило бы больше курить.|Mr Klein, you shouldn't smoke any more.
E|sollten|wir|Wir sollte mehr Wasser trinken.|sollte|sollten|Нам стоило бы пить больше воды.|We should drink more water.
P|sollten|sie (Pl.)|Meine Eltern ___ mal Urlaub machen.|sollten|sollte;solltet;solltest|Моим родителям стоило бы съездить в отпуск.|My parents should go on holiday.
T|sollten|Sie|Bei Fieber ___ Sie zu Hause bleiben.||При температуре вам стоит остаться дома.|With a temperature you should stay at home.
P|solltet|ihr|Ihr ___ mehr Obst essen.|solltet|sollten;solltest;sollte|Вам стоило бы есть больше фруктов.|You should eat more fruit.
T|solltet|ihr|Ihr ___ nicht so spät ins Bett gehen.||Вам не стоило бы так поздно ложиться.|You shouldn't go to bed so late.
E|solltet|ihr|Ihr sollten euch warm anziehen.|sollten|solltet|Вам стоило бы тепло одеться.|You should dress warmly.
P|solltet|ihr|Kinder, ihr ___ jetzt die Zähne putzen!|solltet|sollten;solltest;sollte|Дети, вам пора почистить зубы!|Children, you should brush your teeth now!
T|solltet|ihr|___ ihr nicht lieber den Bus nehmen?||Не лучше ли вам поехать на автобусе?|Shouldn't you rather take the bus?
P|solltet|ihr|Ihr ___ am Wochenende mal Sport treiben.|solltet|sollten;solltest;sollte|Вам стоило бы на выходных позаниматься спортом.|You should do some sport at the weekend.
E|solltet|ihr|Solltest ihr nicht mehr lernen?|Solltest|Solltet|Не стоило бы вам больше учиться?|Shouldn't you study more?
T|solltet|ihr|Ihr ___ mehr Gemüse kochen.||Вам стоило бы готовить больше овощей.|You should cook more vegetables.
O|Ende|sollte … Infinitiv|Rat: mehr schlafen|Du solltest mehr schlafen.||Совет: больше спать. — Тебе стоило бы больше спать.|Advice: sleep more. — You should sleep more.
O|Ende|sollte … Infinitiv|Rat: weniger Zucker|Sie sollten weniger Zucker essen.||Совет: меньше сахара. — Вам стоило бы есть меньше сахара.|Advice: less sugar. — You should eat less sugar.
O|Ende|sollte … Infinitiv|Rat: zum Arzt|Er sollte zum Arzt gehen.||Совет: к врачу. — Ему стоило бы сходить к врачу.|Advice: the doctor. — He should go to the doctor.
O|Ende|sollte … Infinitiv|Rat: öfter spazieren|Wir sollten öfter spazieren gehen.||Совет: чаще гулять. — Нам стоило бы чаще гулять.|Advice: walk more. — We should go for walks more often.
O|Ende|Sollte … ?|Frage: Was tun?|Was sollte ich tun?||Вопрос: что делать? — Что мне стоило бы сделать?|Question: what to do? — What should I do?
O|Ende|sollte nicht|Rat: nicht rauchen|Du solltest nicht rauchen.||Совет: не курить. — Тебе не стоило бы курить.|Advice: don't smoke. — You shouldn't smoke.
O|Ende|sollte … Infinitiv|Rat: Tee trinken|Ihr solltet viel Tee trinken.||Совет: пить чай. — Вам стоило бы пить много чая.|Advice: drink tea. — You should drink lots of tea.
O|Ende|Solltest du … ?|Frage: Termin?|Solltest du nicht einen Termin machen?||Вопрос: запись? — Не стоило бы тебе записаться?|Question: appointment? — Shouldn't you make an appointment?
T|Ende|sollte … Infinitiv|Du solltest mehr Wasser ___. (trinken)|trinken||Тебе стоило бы пить больше воды.|You should drink more water.
T|Ende|sollte … Infinitiv|Er sollte nicht so viel ___. (arbeiten)|arbeiten||Ему не стоило бы столько работать.|He shouldn't work so much.
O|Ende|sollte … Infinitiv|Rat: Hände waschen|Ihr solltet oft die Hände waschen.|Ihr solltet die Hände oft waschen.|Совет: мыть руки. — Вам стоило бы часто мыть руки.|Advice: wash hands. — You should wash your hands often.
T|Ende|sollte … Infinitiv|Wir sollten jeden Tag eine halbe Stunde ___. (laufen)|laufen||Нам стоило бы каждый день полчаса бегать.|We should run for half an hour every day.
"""

def B(lang):
    if lang == "ru":
        return ("<p>Мягкий совет («тебе стоило бы …») — это <b>sollte</b> + <b>инфинитив в конце</b>. sollte стоит на 2-м месте и меняется по лицам; "
                "инфинитив стоит в конце (Ende) и не меняется. Это вежливее, чем «Du musst …».</p>" + TAB(["Кто", "Форма"]),
                ["Найди, кому совет: du → <b>solltest</b>, Sie → <b>sollten</b>, ihr → <b>solltet</b>.",
                 "Форма sollte — на второе место: Du <b>solltest</b> …",
                 "Что делать — инфинитив в самый конец: Du solltest mehr <b>schlafen</b>.",
                 "В вопросе sollte — первым: <b>Solltest</b> du nicht zum Arzt gehen?"],
                [("Du solltest mehr schlafen.", "Тебе стоило бы больше спать."), ("Sie sollten weniger Zucker essen.", "Вам стоило бы есть меньше сахара."),
                 ("Wir sollten öfter spazieren gehen.", "Нам стоило бы чаще гулять."), ("Solltest du nicht zum Arzt gehen?", "Не стоило бы тебе сходить к врачу?")],
                ["✗ Du <b>sollte</b> … → ✓ Du <b>solltest</b> …", "✗ Ich <b>solltest</b> … → ✓ Ich <b>sollte</b> … (-st только с du)",
                 "✗ Du solltest gehen zum Arzt. → ✓ Du solltest zum Arzt <b>gehen</b>.", "✗ Ihr <b>sollten</b> … → ✓ Ihr <b>solltet</b> …"])
    if lang == "de":
        return ("<p>Einen Rat gibt man mit <b>sollte</b> + <b>Infinitiv am Ende</b>. sollte steht auf Platz 2 und ändert sich je nach Person; "
                "der Infinitiv steht am Ende und bleibt gleich. Das ist höflicher als „Du musst …“.</p>" + TAB(["Person", "Form"]),
                ["Wem gibst du den Rat? du → <b>solltest</b>, Sie → <b>sollten</b>, ihr → <b>solltet</b>.",
                 "sollte auf Platz 2: Du <b>solltest</b> …",
                 "Was man tun soll, kommt als Infinitiv ans Ende: Du solltest mehr <b>schlafen</b>.",
                 "In der Ja/Nein-Frage steht sollte vorn: <b>Solltest</b> du nicht zum Arzt gehen?"],
                [("Du solltest mehr schlafen.", ""), ("Sie sollten weniger Zucker essen.", ""), ("Wir sollten öfter spazieren gehen.", ""), ("Solltest du nicht zum Arzt gehen?", "")],
                ["✗ Du <b>sollte</b> … → ✓ Du <b>solltest</b> …", "✗ Ich <b>solltest</b> … → ✓ Ich <b>sollte</b> … (-st nur bei du)",
                 "✗ Du solltest gehen zum Arzt. → ✓ Du solltest zum Arzt <b>gehen</b>.", "✗ Ihr <b>sollten</b> … → ✓ Ihr <b>solltet</b> …"])
    return ("<p>Soft advice (\"you should …\") is <b>sollte</b> + <b>infinitive at the end</b>. sollte is in position 2 and changes with the person; "
            "the infinitive goes at the end (Ende) and does not change. It is more polite than \"Du musst …\".</p>" + TAB(["Person", "Form"]),
            ["Who is the advice for? du → <b>solltest</b>, Sie → <b>sollten</b>, ihr → <b>solltet</b>.",
             "sollte in position 2: Du <b>solltest</b> …",
             "What to do goes to the end as an infinitive: Du solltest mehr <b>schlafen</b>.",
             "In a yes/no question sollte comes first: <b>Solltest</b> du nicht zum Arzt gehen?"],
            [("Du solltest mehr schlafen.", "You should sleep more."), ("Sie sollten weniger Zucker essen.", "You should eat less sugar."),
             ("Wir sollten öfter spazieren gehen.", "We should go for walks more often."), ("Solltest du nicht zum Arzt gehen?", "Shouldn't you go to the doctor?")],
            ["✗ Du <b>sollte</b> … → ✓ Du <b>solltest</b> …", "✗ Ich <b>solltest</b> … → ✓ Ich <b>sollte</b> … (-st only with du)",
             "✗ Du solltest gehen zum Arzt. → ✓ Du solltest zum Arzt <b>gehen</b>.", "✗ Ihr <b>sollten</b> … → ✓ Ihr <b>solltet</b> …"])

RULE = rule(ELS, T, "Du solltest mehr schlafen.", {l: B(l) for l in ("ru", "de", "en")})
