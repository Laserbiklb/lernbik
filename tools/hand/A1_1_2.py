# A1.1.2 Fragen: Wer? Wie? Woher? Was?
from _lib import rule, note, table

ELS = {
 "Wie heißen": note("<b>Wie</b> — как? <b>Wie heißen</b> Sie? Wie heißt du? Wie geht es Ihnen?", "<b>Wie heißen</b> Sie? Wie geht's?", "<b>Wie</b> — how / what? <b>Wie heißen</b> Sie? Wie heißt du? Wie geht es Ihnen?"),
 "Woher": note("<b>Woher</b> — откуда? Woher kommen Sie? — Aus Polen. (где = Wo)", "<b>Woher</b> kommen Sie? — Aus Polen.", "<b>Woher</b> — where from? Woher kommen Sie? — Aus Polen. (where = Wo)"),
 "Wer ist": note("<b>Wer</b> — кто? <b>Wer ist</b> das? — Das ist Herr Klein.", "<b>Wer ist</b> das? — Das ist …", "<b>Wer</b> — who? <b>Wer ist</b> das? — Das ist Herr Klein."),
 "Was sprechen": note("<b>Was</b> — что? <b>Was sprechen</b> Sie? Was sind Sie von Beruf?", "<b>Was sprechen</b> Sie? Was machen Sie?", "<b>Was</b> — what? <b>Was sprechen</b> Sie? Was sind Sie von Beruf?"),
}
T = """
P|Wie heißen|Wie?|___ heißt du? — Lena.|Wie|Was;Wer;Woher|Как тебя зовут? — Лена.|What's your name? — Lena.
P|Wie heißen|Wie?|Wie ___ Sie? — Ich heiße Petrov.|heißen|heißt;heiße;heißst|Как вас зовут? — Петров.|What's your name? — Petrov.
T|Wie heißen|Wie?|___ geht es Ihnen? — Danke, gut.|Wie||Как у вас дела? — Спасибо, хорошо.|How are you? — Fine, thanks.
E|Wie heißen|Wie?|Was heißt du?|Was|Wie|Как тебя зовут?|What's your name?
O|Wie heißen|Wie?|Frage: Ihre Tochter — heißen — wie|Wie heißt Ihre Tochter?||Вопрос: ваша дочь — зваться — как. — Как зовут вашу дочь?|Question: your daughter — be called — how. — What's your daughter called?
P|Wie heißen|Wie?|Wie ___ du? — Ich heiße Omar.|heißt|heißen;heiße;heiß|Как тебя зовут? — Омар.|What's your name? — Omar.
T|Wie heißen|Wie?|Wie ___ die Lehrerin? (heißen)|heißt||Как зовут учительницу?|What's the teacher's name?
E|Wie heißen|Wie?|Wie heißt Sie, bitte?|heißt|heißen|Как вас зовут, пожалуйста?|What's your name, please?
O|Wie heißen|Wie?|Frage: du — sein — alt — wie|Wie alt bist du?||Вопрос: ты — быть — старый — как. — Сколько тебе лет?|Question: you — be — old — how. — How old are you?
P|Wie heißen|Wie?|___ ist Ihre Telefonnummer?|Wie|Was;Wer;Wo|Какой у вас номер телефона?|What's your phone number?
T|Wie heißen|Wie?|___ ist Ihr Name, bitte?|Wie||Как ваше имя, пожалуйста?|What's your name, please?
P|Wie heißen|Wie?|___ geht's? — Super!|Wie|Was;Wer;Woher|Как дела? — Супер!|How's it going? — Great!
P|Woher|Woher?|___ kommen Sie? — Aus Georgien.|Woher|Wo;Wohin;Wie|Откуда вы? — Из Грузии.|Where are you from? — Georgia.
P|Woher|Woher?|Woher ___ du? — Aus Rumänien.|kommst|kommt;komme;kommen|Откуда ты? — Из Румынии.|Where are you from? — Romania.
T|Woher|Woher?|___ kommt Ihr Mann? — Aus Italien.|Woher||Откуда ваш муж? — Из Италии.|Where's your husband from? — Italy.
E|Woher|Woher?|Wo kommst du? — Aus Afghanistan.|Wo|Woher|Откуда ты? — Из Афганистана.|Where are you from? — Afghanistan.
O|Woher|Woher?|Frage: ihr — kommen — woher|Woher kommt ihr?||Вопрос: вы — приезжать — откуда. — Откуда вы?|Question: you (all) — come — where from. — Where are you from?
P|Woher|Woher?|Woher kommt die Lehrerin? — ___ Österreich.|Aus|In;Von;Nach|Откуда учительница? — Из Австрии.|Where's the teacher from? — Austria.
T|Woher|Woher?|Woher ___ Sie? (kommen)|kommen||Откуда вы?|Where are you from?
E|Woher|Woher?|Woher seid ihr? — Wir kommt aus Polen.|kommt|kommen|Откуда вы? — Из Польши.|Where are you from? — Poland.
O|Woher|Woher?|Frage: deine Eltern — kommen — woher|Woher kommen deine Eltern?||Вопрос: твои родители — приезжать — откуда. — Откуда твои родители?|Question: your parents — come — where from. — Where are your parents from?
P|Woher|Wo?|___ wohnen Sie? — In Lüneburg.|Wo|Woher;Wohin;Wer|Где вы живёте? — В Люнебурге.|Where do you live? — In Lüneburg.
T|Woher|Wo?|___ wohnst du jetzt? — In Adendorf.|Wo||Где ты сейчас живёшь? — В Адендорфе.|Where do you live now? — In Adendorf.
P|Woher|Woher?|___ kommt das Wort „Kaffee“?|Woher|Wo;Wer;Wie|Откуда слово «кофе»?|Where does the word "Kaffee" come from?
P|Wer ist|Wer?|___ ist das? — Das ist Herr Schmidt.|Wer|Was;Wie;Woher|Кто это? — Это господин Шмидт.|Who's that? — That's Mr Schmidt.
P|Wer ist|Wer?|Wer ___ das? — Das sind meine Kinder.|sind|ist;bist;seid|Кто это? — Это мои дети.|Who are they? — They're my children.
T|Wer ist|Wer?|___ ist die Frau da? — Meine Kollegin.|Wer||Кто та женщина? — Моя коллега.|Who's that woman? — My colleague.
E|Wer ist|Wer?|Was ist Frau Neumann? — Unsere Lehrerin.|Was|Wer|Кто такая госпожа Нойман? — Наша учительница.|Who is Mrs Neumann? — Our teacher.
O|Wer ist|Wer?|Frage: das — sein — wer|Wer ist das?||Вопрос: это — быть — кто. — Кто это?|Question: that — be — who. — Who's that?
P|Wer ist|Wer?|___ spricht hier Polnisch?|Wer|Was;Wie;Woher|Кто здесь говорит по-польски?|Who speaks Polish here?
T|Wer ist|Wer?|___ bist du? — Ich bin Jonas.|Wer||Ты кто? — Я Йонас.|Who are you? — I'm Jonas.
E|Wer ist|Wer?|Wer bist Sie? — Ich bin die neue Nachbarin.|bist|sind|Кто вы? — Я новая соседка.|Who are you? — I'm the new neighbour.
O|Wer ist|Wer?|Frage: Ihr Lehrer — sein — wer|Wer ist Ihr Lehrer?||Вопрос: ваш учитель — быть — кто. — Кто ваш учитель?|Question: your teacher — be — who. — Who's your teacher?
P|Wer ist|Wer?|___ wohnt hier? — Familie Kaya.|Wer|Was;Wo;Wie|Кто здесь живёт? — Семья Кая.|Who lives here? — The Kaya family.
T|Wer ist|Wer?|___ kommt heute nicht? — Lisa.|Wer||Кто сегодня не придёт? — Лиза.|Who isn't coming today? — Lisa.
P|Wer ist|Wer?|Wer ___ am Telefon? — Hier ist Paul.|ist|bist;sind;bin|Кто у телефона? — Это Пауль.|Who's on the phone? — It's Paul.
T|Woher|Woher?|___ kommt der Zug? — Aus München.|Woher||Откуда идёт поезд? — Из Мюнхена.|Where's the train coming from? — Munich.
P|Wer ist|Wer?|___ hilft mir? — Ich!|Wer|Was;Wie;Woher|Кто мне поможет? — Я!|Who'll help me? — Me!
P|Was sprechen|Was?|___ sprechen Sie? — Arabisch und Deutsch.|Was|Wer;Wie;Woher|На каких языках вы говорите? — Арабский и немецкий.|What languages do you speak? — Arabic and German.
P|Was sprechen|Was?|Was ___ du von Beruf? — Ich bin Ingenieur.|bist|ist;sind;bin|Кто ты по профессии? — Инженер.|What do you do? — I'm an engineer.
T|Was sprechen|Was?|___ machen Sie hier? — Ich lerne Deutsch.|Was||Что вы здесь делаете? — Учу немецкий.|What are you doing here? — I'm learning German.
E|Was sprechen|Was?|Wer sprichst du? — Russisch und Ukrainisch.|Wer|Was|На каких языках ты говоришь? — Русский и украинский.|What languages do you speak? — Russian and Ukrainian.
O|Was sprechen|Was?|Frage: Sie — von Beruf — sein — was|Was sind Sie von Beruf?||Вопрос: вы — по профессии — быть — что. — Кто вы по профессии?|Question: you — by profession — be — what. — What do you do for a living?
P|Was sprechen|Was?|Was ___ Sie? — Ich spreche Englisch.|sprechen|sprecht;spricht;sprichst|На каком языке вы говорите? — По-английски.|What do you speak? — English.
T|Was sprechen|Was?|Was ___ du gern? (essen)|isst||Что ты любишь есть?|What do you like eating?
E|Was sprechen|Was?|Was macht du am Abend?|macht|machst|Что ты делаешь вечером?|What are you doing this evening?
O|Was sprechen|Was?|Frage: ihr — sprechen — was — zu Hause|Was sprecht ihr zu Hause?||Вопрос: вы — говорить — что — дома. — На каком языке вы говорите дома?|Question: you (all) — speak — what — at home. — What do you speak at home?
P|Was sprechen|Was?|___ ist Ihre Muttersprache?|Was|Wer;Wo;Woher|Какой у вас родной язык?|What's your native language?
T|Was sprechen|Was?|___ ist das auf Deutsch?|Was||Как это по-немецки?|What's that in German?
P|Was sprechen|Was?|Was ___ ihr heute? — Wir lernen.|macht|machen;machst;mache|Что вы сегодня делаете? — Учимся.|What are you doing today? — We're studying.
"""
TAB = lambda h: table(["W-Wort", "Frage → Antwort"], [["Wie", "<b>Wie heißen</b> Sie? — Ich heiße …"], ["Woher", "<b>Woher</b> kommen Sie? — Aus …"], ["Wer", "<b>Wer ist</b> das? — Das ist …"], ["Was", "<b>Was sprechen</b> Sie? — Ich spreche …"]])
def B(lang):
    if lang == "ru":
        return ("<p>Вопросы для знакомства: <b>Wie</b> (как), <b>Woher</b> (откуда), <b>Wer</b> (кто), <b>Was</b> (что). Вопросительное слово — первое, глагол — <b>второй</b>, потом подлежащее: Woher <b>kommen</b> Sie?</p>" + TAB(None),
                ["W-слово + глагол + подлежащее.", "Имя → <b>Wie</b> heißen Sie? (не Was!)", "Откуда → <b>Woher</b>, где → Wo.", "Человек → <b>Wer</b>, вещь / язык / профессия → <b>Was</b>."],
                [("Wie heißen Sie?", "Как вас зовут?"), ("Woher kommen Sie?", "Откуда вы?"), ("Wer ist das?", "Кто это?"), ("Was sprechen Sie?", "На каких языках вы говорите?")],
                ["✗ <b>Was</b> heißt du? → ✓ <b>Wie</b> heißt du?", "✗ <b>Wo</b> kommst du? (откуда) → ✓ <b>Woher</b> …?", "✗ <b>Was</b> ist Frau Neumann? → ✓ <b>Wer</b> …?", "✗ Wie <b>heißt</b> Sie? → ✓ Wie <b>heißen</b> Sie?"])
    if lang == "de":
        return ("<p>Fragen zum Kennenlernen: <b>Wie</b>, <b>Woher</b>, <b>Wer</b>, <b>Was</b>. W-Wort auf Position 1, Verb auf Position 2: Woher kommen Sie?</p>" + TAB(None),
                ["W-Wort + Verb + Subjekt.", "Name → <b>Wie</b> heißen Sie?", "<b>Woher</b> ≠ Wo.", "Person → Wer, Sache → Was."],
                [("Wie heißen Sie?", ""), ("Woher kommen Sie?", ""), ("Wer ist das?", ""), ("Was sprechen Sie?", "")],
                ["✗ <b>Was</b> heißt du? → ✓ <b>Wie</b> heißt du?", "✗ <b>Wo</b> kommst du? → ✓ <b>Woher</b> …?", "✗ <b>Was</b> ist Frau Neumann? → ✓ <b>Wer</b> …?", "✗ Wie <b>heißt</b> Sie? → ✓ Wie <b>heißen</b> Sie?"])
    return ("<p>Questions for getting to know someone: <b>Wie</b> (how / what), <b>Woher</b> (where from), <b>Wer</b> (who), <b>Was</b> (what). The question word comes first, the verb <b>second</b>, then the subject: Woher <b>kommen</b> Sie?</p>" + TAB(None),
            ["W-word + verb + subject.", "Name → <b>Wie</b> heißen Sie? (not Was!)", "Where from → <b>Woher</b>, where → Wo.", "A person → <b>Wer</b>, a thing / language / job → <b>Was</b>."],
            [("Wie heißen Sie?", "What's your name?"), ("Woher kommen Sie?", "Where are you from?"), ("Wer ist das?", "Who's that?"), ("Was sprechen Sie?", "What languages do you speak?")],
            ["✗ <b>Was</b> heißt du? → ✓ <b>Wie</b> heißt du?", "✗ <b>Wo</b> kommst du? (from) → ✓ <b>Woher</b> …?", "✗ <b>Was</b> ist Frau Neumann? → ✓ <b>Wer</b> …?", "✗ Wie <b>heißt</b> Sie? → ✓ Wie <b>heißen</b> Sie?"])

RULE = rule(ELS, T, "Wie heißen Sie? · Woher kommen Sie?", {l: B(l) for l in ("ru", "de", "en")})
