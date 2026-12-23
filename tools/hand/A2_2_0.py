# A2.2.0 Nebensätze mit weil
from _lib import rule, note, table

ELS = {
 "weil": note("Причина («потому что») с глаголом в конце → <b>weil</b>.", "Grund, Verb am Ende → <b>weil</b>.", "A reason (\"because\"), verb at the end → <b>weil</b>."),
 "Ende": note("После weil изменяемый глагол — <b>в конце</b>.", "Nach weil steht das konjugierte Verb <b>am Ende</b>.", "After weil the conjugated verb goes <b>at the end</b>."),
 "denn": note("<b>denn</b> тоже «потому что», но порядок слов обычный: denn + подлежащее + глагол.", "<b>denn</b> heißt auch „weil“, aber mit normaler Wortstellung: denn + Subjekt + Verb.", "<b>denn</b> also means \"because\" but keeps normal word order: denn + subject + verb."),
}
T = """
P|weil|Grund|Ich bleibe zu Hause, ___ ich krank bin.|weil|dass;denn;ob|Я остаюсь дома, потому что болею.|I'm staying at home because I'm ill.
P|weil|Grund|Ich lese E-Books, ___ sie leicht sind.|weil|dass;wenn;ob|Я читаю электронные книги, потому что они лёгкие.|I read e-books because they're light.
T|weil|Grund|Warum chattest du? — ___ es schnell geht.|Weil||Почему ты переписываешься? — Потому что это быстро.|Why do you chat? — Because it's quick.
E|weil|Grund|Ich komme nicht, dass ich keine Zeit habe.|dass|weil|Я не приду, потому что у меня нет времени.|I'm not coming because I have no time.
P|weil|Grund|Sie lernt Deutsch, ___ sie in Deutschland arbeiten möchte.|weil|dass;wenn;ob|Она учит немецкий, потому что хочет работать в Германии.|She's learning German because she wants to work in Germany.
T|weil|Grund|Er ist müde, ___ er lange gearbeitet hat.||Он устал, потому что долго работал.|He's tired because he worked for a long time.
P|weil|Grund|Warum bist du zu spät? — ___ der Bus nicht gekommen ist.|Weil|Dass;Wenn;Ob|Почему ты опоздал? — Потому что автобус не пришёл.|Why are you late? — Because the bus didn't come.
E|weil|Grund|Ich höre gern Podcasts, dass ich dabei kochen kann.|dass|weil|Я люблю подкасты, потому что могу их слушать, пока готовлю.|I like podcasts because I can listen while I cook.
P|weil|Grund|Wir kaufen online, ___ es bequem ist.|weil|dass;denn;ob|Мы покупаем онлайн, потому что это удобно.|We shop online because it's convenient.
T|weil|Grund|Ich rufe dich an, ___ ich eine Frage habe.||Я звоню тебе, потому что у меня вопрос.|I'm calling you because I have a question.
P|weil|Grund|Die Kinder sind froh, ___ heute keine Schule ist.|weil|denn;ob;wann|Дети рады, потому что сегодня нет школы.|The children are happy because there's no school today.
P|weil|Grund|Ich sehe wenig fern, ___ das Programm langweilig ist.|weil|dass;denn;ob|Я мало смотрю телевизор, потому что программы скучные.|I don't watch much TV because the programmes are boring.
T|weil|Grund|Er nimmt den Bus, ___ sein Auto kaputt ist.||Он едет на автобусе, потому что его машина сломана.|He's taking the bus because his car is broken.
E|weil|Grund|Ich trinke Tee, ob ich keinen Kaffee mag.|ob|weil|Я пью чай, потому что не люблю кофе.|I drink tea because I don't like coffee.
P|weil|Grund|Warum lernst du so viel? — ___ ich die Prüfung bestehen will.|Weil|Dass;Wenn;Ob|Почему ты так много учишься? — Потому что хочу сдать экзамен.|Why are you studying so much? — Because I want to pass the exam.
P|weil|Grund|Ich habe kein Handy dabei, ___ der Akku leer ist.|weil|dass;wenn;ob|У меня нет с собой телефона, потому что сел аккумулятор.|I don't have my phone with me because the battery is flat.
P|Ende|weil … Verb|Ich bleibe zu Hause, weil ich krank ___.|bin|ist;sein;bist|Я остаюсь дома, потому что болею.|I'm staying at home because I'm ill.
T|Ende|weil … Verb|Ich komme nicht, weil ich keine Zeit ___. (haben)|habe||Я не приду, потому что у меня нет времени.|I'm not coming because I have no time.
O|Ende|weil … Verb|Warum gehst du schlafen? Ich bin müde.|Ich gehe schlafen, weil ich müde bin.|Weil ich müde bin, gehe ich schlafen.|Почему ты идёшь спать? Я устал. — Я иду спать, потому что устал.|Why are you going to bed? I'm tired. — I'm going to bed because I'm tired.
O|Ende|weil … Verb|Warum lernst du Deutsch? Ich arbeite hier.|Ich lerne Deutsch, weil ich hier arbeite.|Weil ich hier arbeite, lerne ich Deutsch.|Почему ты учишь немецкий? Я здесь работаю. — Потому что здесь работаю.|Why are you learning German? I work here. — Because I work here.
P|Ende|weil … Modalverb|Ich gehe früh, weil ich morgen früh aufstehen ___.|muss|müssen;musst;gemusst|Я ухожу рано, потому что завтра рано вставать.|I'm leaving early because I have to get up early tomorrow.
T|Ende|weil … Perfekt|Er ist traurig, weil er die Prüfung nicht bestanden ___.|hat||Он грустный, потому что не сдал экзамен.|He's sad because he didn't pass the exam.
O|Ende|weil … Verb|Warum kaufst du online? Es ist billiger.|Ich kaufe online, weil es billiger ist.|Weil es billiger ist, kaufe ich online.|Почему покупаешь онлайн? Так дешевле. — Потому что так дешевле.|Why do you shop online? It's cheaper. — Because it's cheaper.
P|Ende|weil … trennbar|Ich bin nervös, weil mein Chef heute ___.|anruft|ruft an;anrufen;angerufen|Я нервничаю, потому что сегодня звонит начальник.|I'm nervous because my boss is calling today.
O|Ende|weil … Modalverb|Warum bleibst du? Ich kann nicht fahren.|Ich bleibe hier, weil ich nicht fahren kann.|Weil ich nicht fahren kann, bleibe ich hier.|Почему ты остаёшься? Я не могу ехать. — Потому что не могу ехать.|Why are you staying? I can't drive. — Because I can't drive.
T|Ende|weil … Verb|Wir gehen nicht raus, weil es ___. (regnen)|regnet||Мы не выходим, потому что идёт дождь.|We're not going out because it's raining.
O|Ende|weil … Verb|Warum lachst du? Der Film ist lustig.|Ich lache, weil der Film lustig ist.|Weil der Film lustig ist, lache ich.|Почему ты смеёшься? Фильм смешной. — Потому что фильм смешной.|Why are you laughing? The film is funny. — Because the film is funny.
P|Ende|weil … Verb|Sie chattet gern, weil es schnell ___.|geht|gehen;gegangen;gehst|Она любит переписываться, потому что это быстро.|She likes chatting because it's quick.
T|Ende|weil … trennbar|Ich bin müde, weil ich so früh ___. (aufstehen, Perfekt)|aufgestanden bin||Я устал, потому что так рано встал.|I'm tired because I got up so early.
O|Ende|weil … Verb|Warum bist du glücklich? Ich habe eine neue Stelle.|Ich bin glücklich, weil ich eine neue Stelle habe.|Weil ich eine neue Stelle habe, bin ich glücklich.|Почему ты счастлив? У меня новая работа. — Потому что у меня новая работа.|Why are you happy? I have a new job. — Because I have a new job.
P|Ende|weil … Verb|Ich nehme ein Taxi, weil es schon spät ___.|ist|sind;bin;war es|Я беру такси, потому что уже поздно.|I'm taking a taxi because it's already late.
P|denn|denn + Subjekt + Verb|Ich bleibe zu Hause, ___ ich bin krank.|denn|weil;dass;wenn|Я остаюсь дома, потому что болею.|I'm staying at home because I'm ill.
P|denn|weil / denn|Ich gehe heute nicht zur Arbeit, ___ ich Fieber habe.|weil|denn;dass;wenn|Я сегодня не иду на работу, потому что у меня температура.|I'm not going to work today because I have a temperature.
T|denn|denn + Subjekt + Verb|Wir kommen später, ___ wir haben noch einen Termin.|denn||Мы придём позже, потому что у нас ещё встреча.|We'll come later because we still have an appointment.
E|denn|denn + Subjekt + Verb|Ich lese viel, weil ich mag Bücher.|weil|denn|Я много читаю, потому что люблю книги.|I read a lot because I like books.
P|denn|weil / denn|Er kann nicht kommen, ___ er arbeiten muss.|weil|denn;dass;ob|Он не может прийти, потому что должен работать.|He can't come because he has to work.
P|denn|denn + Subjekt + Verb|Er kann nicht kommen, ___ er muss arbeiten.|denn|weil;dass;ob|Он не может прийти, потому что должен работать.|He can't come because he has to work.
E|denn|denn + Subjekt + Verb|Sie nimmt den Bus, weil das ist billiger.|weil|denn|Она едет на автобусе, потому что так дешевле.|She takes the bus because it's cheaper.
T|denn|weil / denn|Ich bin müde, ___ ich schlecht geschlafen habe.|weil||Я устал, потому что плохо спал.|I'm tired because I slept badly.
P|denn|denn + Subjekt + Verb|Wir bleiben drinnen, ___ es ist kalt.|denn|weil;wenn;dass|Мы остаёмся внутри, потому что холодно.|We're staying inside because it's cold.
O|denn|denn + Subjekt + Verb|Warum gehst du nicht mit? (denn)|Ich gehe nicht mit, denn ich habe keine Zeit.||Почему ты не идёшь? (denn) — Не иду, потому что нет времени.|Why aren't you coming? (denn) — I'm not coming because I have no time.
E|denn|denn + Subjekt + Verb|Ich esse kein Fleisch, weil ich bin Vegetarier.|weil|denn|Я не ем мяса, потому что я вегетарианец.|I don't eat meat because I'm a vegetarian.
P|denn|weil / denn|Ich esse kein Fleisch, ___ ich Vegetarier bin.|weil|denn;dass;ob|Я не ем мяса, потому что я вегетарианец.|I don't eat meat because I'm a vegetarian.
T|denn|denn + Subjekt + Verb|Sie lernt viel, ___ sie will die Prüfung bestehen.|denn||Она много учится, потому что хочет сдать экзамен.|She studies a lot because she wants to pass the exam.
O|weil|weil|Warum trinkst du Wasser? Ich habe Durst.|Ich trinke Wasser, weil ich Durst habe.|Weil ich Durst habe, trinke ich Wasser.|Почему ты пьёшь воду? Хочу пить. — Потому что хочу пить.|Why are you drinking water? I'm thirsty. — Because I'm thirsty.
O|weil|weil|Warum ist sie froh? Sie hat Urlaub.|Sie ist froh, weil sie Urlaub hat.|Weil sie Urlaub hat, ist sie froh.|Почему она рада? У неё отпуск. — Потому что у неё отпуск.|Why is she happy? She's on holiday. — Because she's on holiday.
P|weil|Grund|Warum hörst du Radio? — ___ ich Nachrichten mag.|Weil|Dass;Wenn;Ob|Почему ты слушаешь радио? — Потому что люблю новости.|Why do you listen to the radio? — Because I like the news.
T|weil|Grund|Ich schreibe eine E-Mail, ___ das Telefon kaputt ist.||Я пишу письмо, потому что сломан телефон.|I'm writing an email because the phone is broken.
P|Ende|weil … Verb|Er kommt zu spät, weil er den Bus verpasst ___.|hat|ist;haben;hatte es|Он опаздывает, потому что опоздал на автобус.|He's late because he missed the bus.
O|Ende|weil … Verb|Warum gehst du zum Arzt? Mir tut der Rücken weh.|Ich gehe zum Arzt, weil mir der Rücken wehtut.|Weil mir der Rücken wehtut, gehe ich zum Arzt.|Почему ты идёшь к врачу? Болит спина. — Потому что болит спина.|Why are you going to the doctor? My back hurts. — Because my back hurts.
"""
TAB = lambda h: table(h[:2], [["…, <b>weil</b>", "ich krank <b>bin</b>."], ["…, <b>denn</b>", "ich <b>bin</b> krank."]])
def B(lang):
    t = {"ru": ["Союз", "Порядок слов", ""], "de": ["Konjunktion", "Wortstellung", ""], "en": ["Conjunction", "Word order", ""]}[lang]
    if lang == "ru":
        return ("<p><b>weil</b> = «потому что». Это придаточное: изменяемый глагол уходит <b>в конец</b> (Ende). Перед weil — запятая. "
                "На вопрос Warum? можно ответить одним придаточным: Weil es schnell geht. "
                "Похожий союз <b>denn</b> значит то же самое, но после него обычный порядок слов: denn ich <b>bin</b> krank.</p>" + TAB(t),
                ["Причина → <b>weil</b>.", "После weil — подлежащее, всё остальное, а глагол <b>в самый конец</b>: weil ich krank <b>bin</b>.",
                 "С модальным или Perfekt в конец уходит изменяемая часть: weil ich arbeiten <b>muss</b>, weil ich gearbeitet <b>habe</b>.", "Хочешь обычный порядок слов — бери <b>denn</b>."],
                [("Ich bleibe zu Hause, weil ich krank bin.", "Я остаюсь дома, потому что болею."), ("Warum chattest du? — Weil es schnell geht.", "Почему ты переписываешься? — Потому что это быстро."),
                 ("Ich gehe früh, weil ich früh aufstehen muss.", "Я ухожу рано, потому что рано вставать."), ("Ich bleibe zu Hause, denn ich bin krank.", "Я остаюсь дома, ведь я болею.")],
                ["✗ weil ich <b>bin</b> krank → ✓ weil ich krank <b>bin</b> (или: denn ich bin krank)", "✗ <b>dass</b> ich keine Zeit habe (причина) → ✓ <b>weil</b> …",
                 "✗ denn ich krank <b>bin</b> → ✓ denn ich <b>bin</b> krank", "✗ без запятой перед weil → ✓ …, weil …"])
    if lang == "de":
        return ("<p><b>weil</b> nennt einen Grund. Es ist ein Nebensatz: Das konjugierte Verb geht ans <b>Ende</b>. Vor weil steht ein Komma. "
                "Auf Warum? kann man auch nur mit dem Nebensatz antworten: Weil es schnell geht. "
                "<b>denn</b> bedeutet dasselbe, aber danach kommt die normale Wortstellung: denn ich <b>bin</b> krank.</p>" + TAB(t),
                ["Grund → <b>weil</b>.", "Nach weil: Subjekt, Rest, das Verb ganz ans <b>Ende</b>: weil ich krank <b>bin</b>.",
                 "Mit Modalverb oder Perfekt geht der konjugierte Teil ans Ende: weil ich arbeiten <b>muss</b>, weil ich gearbeitet <b>habe</b>.", "Normale Wortstellung? → <b>denn</b>."],
                [("Ich bleibe zu Hause, weil ich krank bin.", ""), ("Warum chattest du? — Weil es schnell geht.", ""), ("Ich gehe früh, weil ich früh aufstehen muss.", ""), ("Ich bleibe zu Hause, denn ich bin krank.", "")],
                ["✗ weil ich <b>bin</b> krank → ✓ weil ich krank <b>bin</b> (oder: denn ich bin krank)", "✗ <b>dass</b> ich keine Zeit habe (Grund) → ✓ <b>weil</b> …",
                 "✗ denn ich krank <b>bin</b> → ✓ denn ich <b>bin</b> krank", "✗ kein Komma vor weil → ✓ …, weil …"])
    return ("<p><b>weil</b> = \"because\". It starts a subordinate clause: the conjugated verb goes to the <b>end</b> (Ende). A comma goes before weil. "
            "You can answer Warum? with just the clause: Weil es schnell geht. "
            "<b>denn</b> means the same, but keeps normal word order: denn ich <b>bin</b> krank.</p>" + TAB(t),
            ["A reason → <b>weil</b>.", "After weil: subject, the rest, the verb right at the <b>end</b>: weil ich krank <b>bin</b>.",
             "With a modal or the Perfekt the conjugated part goes to the end: weil ich arbeiten <b>muss</b>, weil ich gearbeitet <b>habe</b>.", "Want normal word order? → <b>denn</b>."],
            [("Ich bleibe zu Hause, weil ich krank bin.", "I'm staying at home because I'm ill."), ("Warum chattest du? — Weil es schnell geht.", "Why do you chat? — Because it's quick."),
             ("Ich gehe früh, weil ich früh aufstehen muss.", "I'm leaving early because I have to get up early."), ("Ich bleibe zu Hause, denn ich bin krank.", "I'm staying at home, as I'm ill.")],
            ["✗ weil ich <b>bin</b> krank → ✓ weil ich krank <b>bin</b> (or: denn ich bin krank)", "✗ <b>dass</b> ich keine Zeit habe (a reason) → ✓ <b>weil</b> …",
             "✗ denn ich krank <b>bin</b> → ✓ denn ich <b>bin</b> krank", "✗ no comma before weil → ✓ …, weil …"])

RULE = rule(ELS, T, "…, weil ich keine Zeit habe.", {l: B(l) for l in ("ru", "de", "en")})
