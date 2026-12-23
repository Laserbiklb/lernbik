# A1.2.3 W-Fragen
from _lib import rule, note, table

ELS = {
 "Was kostet": note("<b>Was</b> — что? Was kostet das? Was machst du? После W-слова — глагол (Was kostet …).", "<b>Was</b>? — <b>Was kostet</b> das? Was machst du?", "<b>Was</b> — what? <b>Was kostet</b> das? Was machst du? The verb follows the W-word."),
 "Wo": note("<b>Wo</b> — где? · <b>Woher</b> — откуда? · <b>Wohin</b> — куда?", "<b>Wo</b>? Ort · Woher? Herkunft · Wohin? Richtung.", "<b>Wo</b> — where? · <b>Woher</b> — where from? · <b>Wohin</b> — where to?"),
 "Wie viel": note("<b>Wie</b> — как? · <b>Wie viel</b> — сколько (неисчисл.)? · <b>Wie viele</b> — сколько (штук)? · <b>Wann</b> — когда?", "<b>Wie</b>? · <b>Wie viel</b>? · Wie viele? · Wann?", "<b>Wie</b> — how? · <b>Wie viel</b> — how much? · <b>Wie viele</b> — how many? · <b>Wann</b> — when?"),
 "Wer": note("<b>Wer</b> — кто? · <b>Warum</b> — почему? · <b>Welche</b> — какой?", "<b>Wer</b>? Person · Warum? Grund.", "<b>Wer</b> — who? · <b>Warum</b> — why? · <b>Welche</b> — which?"),
}
T = """
P|Was kostet|Was?|___ kostet das Brot?|Was|Wo;Wer;Wie viele|Сколько стоит хлеб?|How much is the bread?
P|Was kostet|Was?|___ machst du am Wochenende?|Was|Wer;Wo;Wann ist|Что ты делаешь на выходных?|What are you doing at the weekend?
T|Was kostet|Was?|___ ist das? — Das ist ein Kuli.|Was||Что это? — Это ручка.|What's that? — It's a biro.
E|Was kostet|Was?|Wer kostet der Tisch? — 80 Euro.|Wer|Was|Сколько стоит стол? — 80 евро.|How much is the table? — 80 euros.
O|Was kostet|Was?|Frage: die Lampe — kosten — was|Was kostet die Lampe?||Вопрос: лампа — стоить — что. — Сколько стоит лампа?|Question: the lamp — cost — what. — How much is the lamp?
P|Was kostet|Was?|Was ___ du von Beruf?|bist|ist;sind;bin|Кто ты по профессии?|What do you do for a living?
T|Was kostet|Was?|___ trinkst du? — Tee, bitte.|Was||Что ты будешь пить? — Чай, пожалуйста.|What are you drinking? — Tea, please.
E|Was kostet|Was?|Was kostest die Schuhe?|kostest|kosten|Сколько стоят туфли?|How much are the shoes?
O|Was kostet|Was?|Frage: ihr — heute — was — machen|Was macht ihr heute?||Вопрос: вы — сегодня — что — делать. — Что вы сегодня делаете?|Question: you (all) — today — what — do. — What are you doing today?
P|Was kostet|Was?|___ bedeutet das Wort?|Was|Wer;Wie viel;Wo|Что значит это слово?|What does the word mean?
T|Was kostet|Was?|Was ___ die Äpfel? (kosten)|kosten||Сколько стоят яблоки?|How much are the apples?
P|Was kostet|Was?|___ ist los?|Was|Wer;Wie;Wo|Что случилось?|What's up?
O|Was kostet|Was?|Frage: Sie — lernen — was|Was lernen Sie?||Вопрос: вы — учить — что. — Что вы учите?|Question: you — learn — what. — What are you learning?
P|Wo|Wo?|___ wohnst du? — In Lüneburg.|Wo|Woher;Wohin;Wer|Где ты живёшь? — В Люнебурге.|Where do you live? — In Lüneburg.
P|Wo|Woher?|___ kommst du? — Aus Polen.|Woher|Wo;Wohin;Wie|Откуда ты? — Из Польши.|Where are you from? — Poland.
T|Wo|Wohin?|___ fährst du? — Nach Hamburg.|Wohin||Куда ты едешь? — В Гамбург.|Where are you going? — To Hamburg.
E|Wo|Wo?|Wohin liegt der Bahnhof?|Wohin|Wo|Где находится вокзал?|Where is the station?
O|Wo|Wo?|Frage: die Toilette — sein — wo|Wo ist die Toilette?||Вопрос: туалет — быть — где. — Где туалет?|Question: the toilet — be — where. — Where's the toilet?
P|Wo|Wo?|___ liegt Lüneburg? — In Niedersachsen.|Wo|Woher;Wohin;Wann|Где находится Люнебург? — В Нижней Саксонии.|Where is Lüneburg? — In Lower Saxony.
T|Wo|Woher?|___ kommen Sie? — Aus der Ukraine.|Woher||Откуда вы? — Из Украины.|Where are you from? — Ukraine.
E|Wo|Woher?|Wo kommt dein Kollege? — Aus Syrien.|Wo|Woher|Откуда твой коллега? — Из Сирии.|Where is your colleague from? — Syria.
O|Wo|Wohin?|Frage: ihr — im Urlaub — fahren — wohin|Wohin fahrt ihr im Urlaub?||Вопрос: вы — в отпуск — ехать — куда. — Куда вы едете в отпуск?|Question: you (all) — on holiday — go — where to. — Where are you going on holiday?
P|Wo|Wohin?|___ gehst du? — Zum Arzt.|Wohin|Wo;Woher;Wann|Куда ты идёшь? — К врачу.|Where are you going? — To the doctor.
T|Wo|Wo?|___ arbeitet Anna? — Bei der Post.|Wo||Где работает Анна? — На почте.|Where does Anna work? — At the post office.
E|Wo|Wohin?|Woher gehst du jetzt? — Nach Hause.|Woher|Wohin|Куда ты сейчас идёшь? — Домой.|Where are you going now? — Home.
P|Wo|Wo?|___ ist mein Handy?|Wo|Wohin;Woher;Wer|Где мой телефон?|Where's my phone?
P|Wie viel|Wie?|___ heißen Sie? — Maria Novak.|Wie|Was;Wer;Wo|Как вас зовут? — Мария Новак.|What's your name? — Maria Novak.
P|Wie viel|Wie alt?|___ alt bist du? — 30.|Wie|Was;Wie viel;Wann|Сколько тебе лет? — 30.|How old are you? — 30.
T|Wie viel|Wie viel?|Wie ___ kostet das?|viel||Сколько это стоит?|How much does that cost?
E|Wie viel|Wie viele?|Wie viel Kinder hast du?|viel|viele|Сколько у тебя детей?|How many children do you have?
O|Wie viel|Wann?|Frage: das Konzert — anfangen — wann|Wann fängt das Konzert an?||Вопрос: концерт — начинаться — когда. — Когда начинается концерт?|Question: the concert — start — when. — When does the concert start?
P|Wie viel|Wie viele?|___ Zimmer hat die Wohnung?|Wie viele|Wie viel;Was;Wann|Сколько комнат в квартире?|How many rooms does the flat have?
T|Wie viel|Wie?|___ geht es dir? — Gut, danke.|Wie||Как дела? — Хорошо, спасибо.|How are you? — Fine, thanks.
E|Wie viel|Wann?|Wo hast du Zeit? — Am Montag.|Wo|Wann|Когда у тебя есть время? — В понедельник.|When do you have time? — On Monday.
O|Wie viel|Wie?|Frage: man — das Wort — schreiben — wie|Wie schreibt man das Wort?||Вопрос: человек — слово — писать — как. — Как пишется это слово?|Question: one — the word — write — how. — How do you spell the word?
P|Wie viel|Wie viel?|___ Geld hast du?|Wie viel|Wie viele;Was;Wer|Сколько у тебя денег?|How much money do you have?
T|Wie viel|Wie viele?|Wie ___ Personen kommen?|viele||Сколько человек придёт?|How many people are coming?
P|Wie viel|Wann?|___ hast du Geburtstag? — Im Mai.|Wann|Wo;Wie;Was|Когда у тебя день рождения? — В мае.|When is your birthday? — In May.
P|Wer|Wer?|___ ist das? — Das ist meine Lehrerin.|Wer|Was;Wo;Wie|Кто это? — Это моя учительница.|Who's that? — That's my teacher.
P|Wer|Warum?|___ kommst du nicht? — Ich bin krank.|Warum|Wer;Wo;Was|Почему ты не придёшь? — Я болен.|Why aren't you coming? — I'm ill.
T|Wer|Wer?|___ spricht Englisch? — Tom.|Wer||Кто говорит по-английски? — Том.|Who speaks English? — Tom.
E|Wer|Wer?|Was kocht heute? — Mein Nachbar.|Was|Wer|Кто сегодня готовит? — Мой сосед.|Who's cooking today? — My neighbour.
O|Wer|Wer?|Frage: heute — kochen — wer|Wer kocht heute?||Вопрос: сегодня — готовить — кто. — Кто сегодня готовит?|Question: today — cook — who. — Who's cooking today?
P|Wer|Warum?|___ lernst du Deutsch? — Für die Arbeit.|Warum|Wer;Wo;Wann|Почему ты учишь немецкий? — Для работы.|Why are you learning German? — For work.
T|Wer|Warum?|___ bist du so müde? — Ich habe schlecht geschlafen.|Warum|Wieso;Weshalb|Почему ты такой уставший? — Я плохо спал.|Why are you so tired? — I slept badly.
E|Wer|Wer?|Wer sind die Leute da? — Das ist meine Eltern.|ist|sind|Кто эти люди? — Это мои родители.|Who are those people? — They're my parents.
O|Wer|Warum?|Frage: du — warum — lachen|Warum lachst du?||Вопрос: ты — почему — смеяться. — Почему ты смеёшься?|Question: you — why — laugh. — Why are you laughing?
P|Wer|Wer?|___ hat Zeit am Freitag?|Wer|Was;Wann;Wie|У кого есть время в пятницу?|Who has time on Friday?
T|Wer|Wer?|___ ist dein Lieblingssänger?|Wer||Кто твой любимый певец?|Who's your favourite singer?
P|Wer|Welche?|___ Sprachen sprichst du?|Welche|Wer;Welcher;Welches|На каких языках ты говоришь?|Which languages do you speak?
"""
TAB = lambda h: table(["W-Wort", "Frage"], [["Was", "<b>Was kostet</b> das? · Was machst du?"], ["Wo / Woher / Wohin", "<b>Wo</b> wohnst du? · Woher kommst du? · Wohin fährst du?"], ["Wie / Wie viel / Wie viele / Wann", "<b>Wie</b> heißt du? · <b>Wie viel</b> kostet das? · Wie viele Kinder? · Wann kommst du?"], ["Wer / Warum / Welche", "<b>Wer</b> ist das? · Warum? · Welche Sprachen?"]])
def B(lang):
    if lang == "ru":
        return ("<p>W-вопрос начинается с вопросительного слова, <b>сразу за ним — глагол</b>, потом подлежащее: <b>Wo wohnst</b> du? Ответ — не «да/нет», а информация. "
                "Важно не путать: <b>Wo</b> — где, <b>Woher</b> — откуда, <b>Wohin</b> — куда; <b>Wie viel</b> — сколько (денег, времени), <b>Wie viele</b> — сколько (штук).</p>" + TAB(None),
                ["W-слово + <b>глагол</b> + подлежащее: Was <b>machst</b> du?", "Где? → Wo. Откуда? → Woher. Куда? → Wohin.", "Wie viel Geld? / Wie viele Kinder?", "Wer — кто, Was — что, Wann — когда, Warum — почему."],
                [("Wo wohnst du?", "Где ты живёшь?"), ("Woher kommen Sie?", "Откуда вы?"), ("Was kostet das?", "Сколько это стоит?"), ("Wie viele Zimmer hat die Wohnung?", "Сколько комнат в квартире?")],
                ["✗ <b>Wohin</b> liegt der Bahnhof? → ✓ <b>Wo</b> …?", "✗ <b>Wo</b> kommt er? (откуда) → ✓ <b>Woher</b> …?", "✗ Wie <b>viel</b> Kinder → ✓ Wie <b>viele</b> Kinder", "✗ <b>Was</b> kocht heute? → ✓ <b>Wer</b> …?"])
    if lang == "de":
        return ("<p>W-Fragen: W-Wort auf Position 1, <b>Verb auf Position 2</b>, dann Subjekt: Wo wohnst du? Wo / Woher / Wohin; Wie viel / Wie viele; Wer / Was / Wann / Warum.</p>" + TAB(None),
                ["W-Wort + <b>Verb</b> + Subjekt.", "Wo? Woher? Wohin?", "Wie viel Geld? / Wie viele Kinder?", "Wer, Was, Wann, Warum."],
                [("Wo wohnst du?", ""), ("Woher kommen Sie?", ""), ("Was kostet das?", ""), ("Wie viele Zimmer hat die Wohnung?", "")],
                ["✗ <b>Wohin</b> liegt der Bahnhof? → ✓ <b>Wo</b> …?", "✗ <b>Wo</b> kommt er? → ✓ <b>Woher</b> …?", "✗ Wie <b>viel</b> Kinder → ✓ Wie <b>viele</b> Kinder", "✗ <b>Was</b> kocht heute? → ✓ <b>Wer</b> …?"])
    return ("<p>A W-question starts with a question word, <b>straight after it comes the verb</b>, then the subject: <b>Wo wohnst</b> du? The answer is information, not yes/no. "
            "Don't mix up: <b>Wo</b> — where, <b>Woher</b> — where from, <b>Wohin</b> — where to; <b>Wie viel</b> — how much, <b>Wie viele</b> — how many.</p>" + TAB(None),
            ["W-word + <b>verb</b> + subject: Was <b>machst</b> du?", "Where? → Wo. Where from? → Woher. Where to? → Wohin.", "Wie viel Geld? / Wie viele Kinder?", "Wer — who, Was — what, Wann — when, Warum — why."],
            [("Wo wohnst du?", "Where do you live?"), ("Woher kommen Sie?", "Where are you from?"), ("Was kostet das?", "How much is that?"), ("Wie viele Zimmer hat die Wohnung?", "How many rooms does the flat have?")],
            ["✗ <b>Wohin</b> liegt der Bahnhof? → ✓ <b>Wo</b> …?", "✗ <b>Wo</b> kommt er? (from) → ✓ <b>Woher</b> …?", "✗ Wie <b>viel</b> Kinder → ✓ Wie <b>viele</b> Kinder", "✗ <b>Was</b> kocht heute? → ✓ <b>Wer</b> …?"])

RULE = rule(ELS, T, "Was kostet das? · Wo liegt …?", {l: B(l) for l in ("ru", "de", "en")})
