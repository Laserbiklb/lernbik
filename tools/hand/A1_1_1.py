# A1.1.1 Aussagesätze: Verb auf Platz 2
from _lib import rule, note, table

ELS = {
 "Subjekt": note("Обычный порядок: <b>подлежащее</b> (Subjekt) — глагол — остальное: Ich komme aus Polen.", "Normal: <b>Subjekt</b> – Verb – Rest: Ich komme aus Polen.", "Normal order: <b>subject</b> (Subjekt) — verb — the rest: Ich komme aus Polen."),
 "Inversion": note("Если первым стоит другое слово (Heute, Jetzt, In Lüneburg), глагол всё равно 2-й, подлежащее — после него: Heute <b>komme ich</b>. (Inversion)", "Anderes Wort vorn → Verb Position 2, Subjekt danach (<b>Inversion</b>): Heute komme ich.", "If another word comes first (Heute, Jetzt, In Lüneburg), the verb is still second and the subject follows it: Heute <b>komme ich</b> (<b>Inversion</b>)."),
 "aus": note("Откуда → kommen <b>aus</b>: Ich komme aus der Ukraine. Где живу → wohnen <b>in</b>: Ich wohne in Lüneburg.", "Herkunft → kommen <b>aus</b>, Wohnort → wohnen in.", "Where from → kommen <b>aus</b>: Ich komme aus der Ukraine. Where you live → wohnen <b>in</b>: Ich wohne in Lüneburg."),
 "heiße": note("Представиться: Ich <b>heiße</b> Anna. / Mein Name ist Anna. / Ich bin Anna.", "Sich vorstellen: Ich <b>heiße</b> … / Mein Name ist … / Ich bin …", "Introducing yourself: Ich <b>heiße</b> Anna. / Mein Name ist Anna. / Ich bin Anna."),
}
T = """
O|Subjekt|Subjekt – Verb|ich — aus Polen — kommen|Ich komme aus Polen.|Aus Polen komme ich.|Я — из Польши — приезжать. — Я из Польши.|I — from Poland — come. — I'm from Poland.
P|Subjekt|Verb Position 2|Ich ___ in Lüneburg.|wohne|wohnen;wohnst;wohnt|Я живу в Люнебурге.|I live in Lüneburg.
O|Subjekt|Subjekt – Verb|wir — Deutsch — lernen|Wir lernen Deutsch.||Мы — немецкий — учить. — Мы учим немецкий.|We — German — learn. — We're learning German.
T|Subjekt|Verb Position 2|Maria ___ Englisch und Deutsch. (sprechen)|spricht||Мария говорит по-английски и по-немецки.|Maria speaks English and German.
P|Subjekt|Subjekt – Verb|Mein Mann ___ Koch.|ist|sind;bin;bist|Мой муж — повар.|My husband is a cook.
O|Subjekt|Subjekt – Verb|der Kurs — um neun Uhr — beginnen|Der Kurs beginnt um neun Uhr.|Um neun Uhr beginnt der Kurs.|Курс — в девять — начинаться. — Курс начинается в девять.|The course — at nine — start. — The course starts at nine.
E|Subjekt|Verb Position 2|Ich wohnen in Hamburg.|wohnen|wohne|Я живу в Гамбурге.|I live in Hamburg.
O|Subjekt|Subjekt – Verb|meine Freundin — in Berlin — arbeiten|Meine Freundin arbeitet in Berlin.|In Berlin arbeitet meine Freundin.|Моя подруга — в Берлине — работать. — Моя подруга работает в Берлине.|My friend — in Berlin — work. — My friend works in Berlin.
P|Subjekt|Verb Position 2|Wir ___ zwei Kinder.|haben|hat;habt;habe|У нас двое детей.|We have two children.
T|Subjekt|Verb Position 2|Ich ___ 34 Jahre alt. (sein)|bin||Мне 34 года.|I'm 34 years old.
O|Subjekt|Subjekt – Verb|ich — verheiratet — sein|Ich bin verheiratet.||Я — женат — быть. — Я женат / замужем.|I — married — be. — I'm married.
E|Subjekt|Verb Position 2|Er sprechen gut Deutsch.|sprechen|spricht|Он хорошо говорит по-немецки.|He speaks German well.
P|Subjekt|Verb Position 2|Ich ___ gern Musik.|höre|hören;hörst;hört|Я люблю слушать музыку.|I like listening to music.
P|Inversion|Verb Position 2|Heute ___ ich keine Zeit.|habe|ich habe;hat;haben|Сегодня у меня нет времени.|Today I have no time.
O|Inversion|Verb Position 2|jetzt — ich — in Lüneburg — wohnen|Jetzt wohne ich in Lüneburg.|Ich wohne jetzt in Lüneburg.;In Lüneburg wohne ich jetzt.|Сейчас — я — в Люнебурге — жить. — Сейчас я живу в Люнебурге.|Now — I — in Lüneburg — live. — Now I live in Lüneburg.
P|Inversion|Verb Position 2|In Deutschland ___ ich seit einem Jahr.|bin|ich bin;sein;bist|В Германии я уже год.|I've been in Germany for a year.
T|Inversion|Verb Position 2|Hier ___ ich. (arbeiten)|arbeite||Здесь я работаю.|This is where I work.
E|Inversion|Verb Position 2|Jetzt lernst ich Deutsch.|lernst|lerne|Сейчас я учу немецкий.|Now I'm learning German.
O|Inversion|Verb Position 2|in Polen — meine Eltern — wohnen|In Polen wohnen meine Eltern.|Meine Eltern wohnen in Polen.|В Польше — мои родители — жить. — Мои родители живут в Польше.|In Poland — my parents — live. — My parents live in Poland.
P|Inversion|Verb Position 2|Zu Hause ___ wir Russisch.|sprechen|wir sprechen;spricht;sprecht|Дома мы говорим по-русски.|At home we speak Russian.
T|Inversion|Verb Position 2|Morgen ___ meine Schwester. (kommen)|kommt||Завтра приедет моя сестра.|My sister is coming tomorrow.
O|Inversion|Verb Position 2|in der Freizeit — ich — gern — lesen|In der Freizeit lese ich gern.|Ich lese in der Freizeit gern.;Ich lese gern in der Freizeit.;Gern lese ich in der Freizeit.|В свободное время — я — охотно — читать. — В свободное время я люблю читать.|In my free time — I — gladly — read. — In my free time I like reading.
P|Inversion|Verb Position 2|Abends ___ er oft Fußball.|spielt|er spielt;spielen;spielst|По вечерам он часто играет в футбол.|In the evenings he often plays football.
E|Inversion|Verb Position 2|Im Kurs sind ich neu.|sind|bin|На курсе я новенький.|I'm new in the course.
O|Inversion|Verb Position 2|seit zwei Jahren — wir — hier — leben|Seit zwei Jahren leben wir hier.|Wir leben seit zwei Jahren hier.;Hier leben wir seit zwei Jahren.|Два года — мы — здесь — жить. — Уже два года мы живём здесь.|For two years — we — here — live. — We've lived here for two years.
P|Inversion|Verb Position 2|Leider ___ ich nicht gut Deutsch.|spreche|ich spreche;spricht;sprechen|К сожалению, я плохо говорю по-немецки.|Unfortunately I don't speak German well.
P|aus|kommen aus|Ich komme ___ der Ukraine.|aus|in;von;nach|Я из Украины.|I'm from Ukraine.
P|aus|wohnen in|Ich wohne ___ Lüneburg.|in|aus;nach;von|Я живу в Люнебурге.|I live in Lüneburg.
T|aus|kommen aus|Anna kommt ___ Spanien.|aus||Анна из Испании.|Anna is from Spain.
E|aus|kommen aus|Ich komme von Syrien.|von|aus|Я из Сирии.|I'm from Syria.
O|aus|kommen aus|er — aus der Türkei — kommen|Er kommt aus der Türkei.|Aus der Türkei kommt er.|Он — из Турции — приезжать. — Он из Турции.|He — from Turkey — come. — He's from Turkey.
P|aus|kommen aus|Woher kommst du? — ___ Polen.|Aus|In;Von;Nach|Откуда ты? — Из Польши.|Where are you from? — Poland.
T|aus|wohnen in|Wir wohnen jetzt ___ Hamburg.|in||Сейчас мы живём в Гамбурге.|We live in Hamburg now.
E|aus|wohnen in|Meine Eltern wohnen aus Kiew.|aus|in|Мои родители живут в Киеве.|My parents live in Kyiv.
O|aus|wohnen in|wir — in einer Wohnung — wohnen|Wir wohnen in einer Wohnung.||Мы — в квартире — жить. — Мы живём в квартире.|We — in a flat — live. — We live in a flat.
P|aus|kommen aus|Die Lehrerin kommt ___ Österreich.|aus|in;von;bei|Учительница из Австрии.|The teacher is from Austria.
T|aus|kommen aus|Ich komme ___ dem Iran.|aus||Я из Ирана.|I'm from Iran.
P|aus|wohnen in|Lebst du schon lange ___ Deutschland?|in|aus;nach;von|Ты давно живёшь в Германии?|Have you lived in Germany long?
P|heiße|heißen|Ich ___ Dmytro.|heiße|heißt;heißen;heiß|Меня зовут Дмитрий.|My name is Dmytro.
P|heiße|Name|Mein Name ___ Anna Klein.|ist|bin;sind;bist|Меня зовут Анна Кляйн.|My name is Anna Klein.
T|heiße|heißen|Ich ___ Ben. (heißen)|heiße||Меня зовут Бен.|My name is Ben.
E|heiße|heißen|Ich heißt Lisa.|heißt|heiße|Меня зовут Лиза.|My name is Lisa.
O|heiße|Name|mein Name — Tom Berg — sein|Mein Name ist Tom Berg.|Tom Berg ist mein Name.|Моё имя — Том Берг — быть. — Меня зовут Том Берг.|My name — Tom Berg — be. — My name is Tom Berg.
P|heiße|sein|Hallo, ich ___ Sara.|bin|ist;sind;bist|Привет, я Сара.|Hi, I'm Sara.
T|heiße|Name|Mein ___ ist Ali.|Name||Меня зовут Али.|My name is Ali.
E|heiße|Name|Mein Name heiße Petra.|heiße|ist|Меня зовут Петра.|My name is Petra.
O|heiße|heißen|ich — Olga — heißen|Ich heiße Olga.||Я — Ольга — зваться. — Меня зовут Ольга.|I — Olga — be called. — My name is Olga.
P|heiße|heißen|Mein Sohn ___ Max.|heißt|heiße;heißen;heißst|Моего сына зовут Макс.|My son is called Max.
T|heiße|sein|Ich ___ Lehrerin von Beruf. (sein)|bin||Я учительница по профессии.|I'm a teacher by profession.
P|heiße|Name|Wie ist Ihr ___? — Müller.|Name|Heißen;Namen;Nahme|Как ваша фамилия? — Мюллер.|What's your name? — Müller.
"""
TAB = lambda h: table(["1", "2 (Verb)", "…"], [["<b>Ich</b>", "<b>komme</b>", "aus Polen. (Subjekt vorn)"], ["<b>Heute</b>", "<b>komme</b>", "ich nicht. (Inversion)"], ["<b>In Lüneburg</b>", "<b>wohne</b>", "ich seit einem Jahr."]])
def B(lang):
    if lang == "ru":
        return ("<p>Главное правило немецкого: в утверждении <b>глагол всегда на 2-м месте</b>. Обычно сначала подлежащее: Ich komme aus Polen. "
                "Но на 1-е место можно поставить и другое (время, место): тогда подлежащее идёт <b>после</b> глагола: Heute komme ich nicht (Inversion).</p>" + TAB(None),
                ["Глагол — второй, всегда.", "Подлежащее впереди → Ich <b>komme</b> …", "Что-то другое впереди → Heute <b>komme ich</b> …", "Откуда — kommen <b>aus</b>, где живу — wohnen <b>in</b>."],
                [("Ich komme aus Polen.", "Я из Польши."), ("Heute komme ich nicht.", "Сегодня я не приду."), ("Ich heiße Anna.", "Меня зовут Анна."), ("In Lüneburg wohne ich seit einem Jahr.", "В Люнебурге я живу год.")],
                ["✗ Heute <b>ich komme</b> → ✓ Heute <b>komme ich</b>", "✗ Ich <b>wohnen</b> → ✓ Ich <b>wohne</b>", "✗ Ich komme <b>von</b> Syrien → ✓ … <b>aus</b> Syrien", "✗ Ich <b>heißt</b> Lisa → ✓ Ich <b>heiße</b> Lisa"])
    if lang == "de":
        return ("<p>Im Aussagesatz steht das <b>Verb immer auf Position 2</b>. Meist ist das Subjekt vorn. Steht etwas anderes vorn, kommt das Subjekt nach dem Verb (Inversion): Heute komme ich nicht.</p>" + TAB(None),
                ["Verb auf Position 2.", "Subjekt vorn: Ich komme …", "Anderes vorn: Heute komme ich …", "kommen <b>aus</b>, wohnen <b>in</b>."],
                [("Ich komme aus Polen.", ""), ("Heute komme ich nicht.", ""), ("Ich heiße Anna.", ""), ("In Lüneburg wohne ich seit einem Jahr.", "")],
                ["✗ Heute <b>ich komme</b> → ✓ Heute <b>komme ich</b>", "✗ Ich <b>wohnen</b> → ✓ Ich <b>wohne</b>", "✗ Ich komme <b>von</b> Syrien → ✓ … <b>aus</b> Syrien", "✗ Ich <b>heißt</b> Lisa → ✓ Ich <b>heiße</b> Lisa"])
    return ("<p>The key German rule: in a statement the <b>verb is always in position 2</b>. Usually the subject comes first: Ich komme aus Polen. "
            "But something else (a time, a place) can come first; then the subject goes <b>after</b> the verb: Heute komme ich nicht (Inversion).</p>" + TAB(None),
            ["The verb is second, always.", "Subject first → Ich <b>komme</b> …", "Something else first → Heute <b>komme ich</b> …", "From → kommen <b>aus</b>, live in → wohnen <b>in</b>."],
            [("Ich komme aus Polen.", "I'm from Poland."), ("Heute komme ich nicht.", "I'm not coming today."), ("Ich heiße Anna.", "My name is Anna."), ("In Lüneburg wohne ich seit einem Jahr.", "I've lived in Lüneburg for a year.")],
            ["✗ Heute <b>ich komme</b> → ✓ Heute <b>komme ich</b>", "✗ Ich <b>wohnen</b> → ✓ Ich <b>wohne</b>", "✗ Ich komme <b>von</b> Syrien → ✓ … <b>aus</b> Syrien", "✗ Ich <b>heißt</b> Lisa → ✓ Ich <b>heiße</b> Lisa"])

RULE = rule(ELS, T, "Ich komme aus Polen. · Heute komme ich …", {l: B(l) for l in ("ru", "de", "en")})
