# A1.3.0 Ja/Nein-Fragen
from _lib import rule, note, table

ELS = {
 "Verb": note("В вопросе «да/нет» <b>глагол</b> (Verb) стоит на 1-м месте, сразу за ним подлежащее: <b>Hast</b> du einen Balkon?", "<b>Verb</b> auf Position 1, dann Subjekt: Hast du einen Balkon?", "In a yes/no question the <b>verb</b> (Verb) comes first, then the subject: <b>Hast</b> du einen Balkon?"),
 "Ja": note("Ответ «да» → <b>Ja</b>, + обычное предложение: Ja, ich habe einen Balkon.", "Antwort <b>Ja</b>, + Aussagesatz: Ja, ich habe einen Balkon.", "A \"yes\" answer → <b>Ja</b>, + a normal statement: Ja, ich habe einen Balkon."),
 "Nein": note("Ответ «нет» → <b>Nein</b>, + отрицание nicht / kein: Nein, ich habe keinen Balkon.", "<b>Nein</b>, + nicht / kein: Nein, ich habe keinen Balkon.", "A \"no\" answer → <b>Nein</b>, + nicht / kein: Nein, ich habe keinen Balkon."),
}
T = """
P|Verb|Verb vorn|___ du einen Balkon?|Hast|Du hast;Habe;Hat|У тебя есть балкон?|Do you have a balcony?
P|Verb|Verb vorn|___ Sie aus Polen?|Kommen|Sie kommen;Kommt;Kommst|Вы из Польши?|Are you from Poland?
O|Verb|Verb vorn|du — Deutsch — sprechen?|Sprichst du Deutsch?||Ты — немецкий — говорить? — Ты говоришь по-немецки?|You — German — speak? — Do you speak German?
T|Verb|Verb vorn|___ du verheiratet? (sein)|Bist||Ты женат / замужем?|Are you married?
E|Verb|Verb vorn|Wohnst du in Lüneburg? — Ja, ich wohnst in Lüneburg.|wohnst|wohne|Ты живёшь в Люнебурге? — Да.|Do you live in Lüneburg? — Yes.
P|Verb|Verb vorn|___ die Wohnung groß?|Ist|Sind;Bist;Die Wohnung ist|Квартира большая?|Is the flat big?
O|Verb|Verb vorn|ihr — Kinder — haben?|Habt ihr Kinder?||Вы — дети — иметь? — У вас есть дети?|You (all) — children — have? — Do you have children?
T|Verb|Verb vorn|___ er in Hamburg? (arbeiten)|Arbeitet||Он работает в Гамбурге?|Does he work in Hamburg?
P|Verb|Verb vorn|___ du Kaffee?|Trinkst|Du trinkst;Trinkt;Trinke|Ты пьёшь кофе?|Do you drink coffee?
O|Verb|Verb vorn|die Küche — modern — sein?|Ist die Küche modern?||Кухня — современная — быть? — Кухня современная?|The kitchen — modern — be? — Is the kitchen modern?
E|Verb|Verb vorn|Kommt du heute?|Kommt|Kommst|Ты сегодня придёшь?|Are you coming today?
P|Verb|Verb vorn|___ ihr Zeit?|Habt|Hast;Ihr habt;Haben ihr|У вас есть время?|Do you (all) have time?
T|Verb|Verb vorn|___ Sie Herr Weber? (sein)|Sind||Вы господин Вебер?|Are you Mr Weber?
O|Verb|Verb vorn|das Zimmer — hell — sein?|Ist das Zimmer hell?||Комната — светлая — быть? — Комната светлая?|The room — bright — be? — Is the room bright?
P|Verb|Verb vorn|___ der Bus nach Lüneburg?|Fährt|Der Bus fährt;Fahrt;Fahren|Этот автобус идёт в Люнебург?|Does the bus go to Lüneburg?
T|Verb|Verb vorn|___ du gern? (kochen)|Kochst||Ты любишь готовить?|Do you like cooking?
P|Verb|Verb vorn|___ wir heute einen Test?|Schreiben|Wir schreiben;Schreibt;Schreibst|Мы сегодня пишем тест?|Are we doing a test today?
E|Verb|Verb vorn|Hat ihr ein Auto?|Hat|Habt|У вас есть машина?|Do you (all) have a car?
P|Ja|Ja + Satz|Hast du einen Garten? — Ja, ich ___ einen Garten.|habe|hast;hat;haben|У тебя есть сад? — Да, есть.|Do you have a garden? — Yes, I have a garden.
P|Ja|Ja + Satz|Ist das dein Auto? — ___, das ist mein Auto.|Ja|Nein;Doch;Kein|Это твоя машина? — Да, моя.|Is that your car? — Yes, that's my car.
T|Ja|Ja + Satz|Wohnen Sie hier? — Ja, ich ___ hier. (wohnen)|wohne||Вы здесь живёте? — Да.|Do you live here? — Yes, I live here.
E|Ja|Ja + Satz|Bist du müde? — Ja, ich bist müde.|bist|bin|Ты устал? — Да, устал.|Are you tired? — Yes, I'm tired.
O|Ja|Ja + Satz|Sprechen Sie Englisch? — ja — ich — Englisch — sprechen|Ja, ich spreche Englisch.||Вы говорите по-английски? — да — я — английский — говорить. — Да, я говорю по-английски.|Do you speak English? — yes — I — English — speak. — Yes, I speak English.
P|Ja|Ja + Satz|Habt ihr Hunger? — Ja, wir ___ Hunger.|haben|habt;hat;habe|Вы голодны? — Да, мы голодны.|Are you hungry? — Yes, we're hungry.
T|Ja|Ja + Satz|Ist die Wohnung teuer? — Ja, ___ ist teuer. (die Wohnung → …)|sie|die|Квартира дорогая? — Да, дорогая.|Is the flat expensive? — Yes, it's expensive.
O|Ja|Ja + Satz|Kommst du mit? — ja — ich — gern — mitkommen|Ja, ich komme gern mit.||Пойдёшь с нами? — да — я — охотно — пойти. — Да, с удовольствием пойду.|Are you coming along? — yes — I — gladly — come along. — Yes, I'd love to come along.
E|Ja|Ja + Satz|Hast du Zeit? — Ja, ich hast Zeit.|hast|habe|У тебя есть время? — Да, есть.|Do you have time? — Yes, I have time.
P|Ja|Ja + Satz|Arbeitet Anna hier? — Ja, sie ___ hier.|arbeitet|arbeite;arbeiten;arbeitest|Анна здесь работает? — Да.|Does Anna work here? — Yes, she works here.
T|Ja|Ja + Satz|Bist du Studentin? — Ja, ich ___ Studentin. (sein)|bin||Ты студентка? — Да.|Are you a student? — Yes, I'm a student.
O|Ja|Ja + Satz|Ist das Bad groß? — ja — es — groß — sein|Ja, es ist groß.||Ванная большая? — да — она — большая — быть. — Да, большая.|Is the bathroom big? — yes — it — big — be. — Yes, it's big.
P|Ja|Ja + Satz|Fahrt ihr nach Berlin? — Ja, wir ___ nach Berlin.|fahren|fahrt;fährt;fahre|Вы едете в Берлин? — Да.|Are you going to Berlin? — Yes, we are.
T|Ja|Ja + Satz|Haben Sie einen Termin? — ___, um zehn Uhr.|Ja||У вас назначено? — Да, на десять.|Do you have an appointment? — Yes, at ten.
P|Ja|Ja + Satz|Kennst du Tom? — Ja, ich ___ ihn.|kenne|kennst;kennt;kennen|Ты знаешь Тома? — Да, знаю.|Do you know Tom? — Yes, I know him.
P|Nein|Nein + nicht|Wohnst du in Hamburg? — Nein, ich wohne ___ in Hamburg.|nicht|kein;keine;nein|Ты живёшь в Гамбурге? — Нет.|Do you live in Hamburg? — No, I don't live in Hamburg.
P|Nein|Nein + kein|Hast du ein Auto? — Nein, ich habe ___ Auto.|kein|nicht;keine;keinen|У тебя есть машина? — Нет.|Do you have a car? — No, I don't have a car.
T|Nein|Nein + nicht|Ist die Wohnung groß? — Nein, sie ist ___ groß.|nicht||Квартира большая? — Нет, не большая.|Is the flat big? — No, it isn't big.
E|Nein|Nein + kein|Hast du Kinder? — Nein, ich habe nicht Kinder.|nicht|keine|У тебя есть дети? — Нет.|Do you have children? — No, I don't have any children.
O|Nein|Nein + nicht|Kommst du heute? — nein — ich — heute — nicht — kommen|Nein, ich komme heute nicht.|Nein, heute komme ich nicht.|Ты придёшь сегодня? — нет — я — сегодня — не — прийти. — Нет, сегодня я не приду.|Are you coming today? — no — I — today — not — come. — No, I'm not coming today.
P|Nein|Nein|Sind Sie Frau Müller? — ___, ich bin Frau Schulz.|Nein|Ja;Doch;Nicht|Вы госпожа Мюллер? — Нет, я госпожа Шульц.|Are you Mrs Müller? — No, I'm Mrs Schulz.
T|Nein|Nein + kein|Hast du einen Balkon? — Nein, ich habe ___ Balkon. (kein)|keinen||У тебя есть балкон? — Нет.|Do you have a balcony? — No, I don't have a balcony.
E|Nein|Nein + nicht|Spielst du gut Tennis? — Nein, ich spiele kein gut.|kein|nicht|Ты хорошо играешь в теннис? — Нет, не хорошо.|Do you play tennis well? — No, not well.
O|Nein|Nein + kein|Gibt es hier einen Aufzug? — nein — es gibt — keinen Aufzug|Nein, es gibt keinen Aufzug.||Здесь есть лифт? — нет — есть — нет лифта. — Нет, лифта нет.|Is there a lift here? — no — there is — no lift. — No, there's no lift.
P|Nein|Nein + nicht|Ist das teuer? — Nein, das ist ___ teuer.|nicht|kein;keine;nichts|Это дорого? — Нет, недорого.|Is that expensive? — No, it isn't expensive.
T|Nein|Nein|Arbeitest du heute? — ___, heute habe ich frei.|Nein||Ты сегодня работаешь? — Нет, у меня выходной.|Are you working today? — No, I'm off today.
P|Nein|Nein + kein|Trinkst du Kaffee? — Nein, ich trinke ___ Kaffee.|keinen|nicht;kein;keine|Ты пьёшь кофе? — Нет.|Do you drink coffee? — No, I don't drink coffee.
O|Nein|Nein + nicht|Bist du müde? — nein — ich — nicht — müde — sein|Nein, ich bin nicht müde.||Ты устал? — нет — я — не — устал — быть. — Нет, я не устал.|Are you tired? — no — I — not — tired — be. — No, I'm not tired.
E|Nein|Nein + kein|Habt ihr einen Garten? — Nein, wir haben keine Garten.|keine|keinen|У вас есть сад? — Нет.|Do you have a garden? — No, we don't.
P|Nein|Nein + nicht|Kommt Tom mit? — Nein, er kommt ___ mit.|nicht|kein;keine;nein|Том пойдёт с нами? — Нет.|Is Tom coming along? — No, he isn't.
T|Nein|Nein + kein|Hast du eine Katze? — Nein, ich habe ___ Katze. (kein)|keine||У тебя есть кошка? — Нет.|Do you have a cat? — No, I don't have a cat.
P|Nein|Nein + nicht|Ist das Zimmer frei? — Nein, es ist ___ frei.|nicht|kein;keine;nichts|Комната свободна? — Нет.|Is the room free? — No, it isn't.
"""
TAB = lambda h: table(["1", "2", "…", "Antwort"], [["<b>Hast</b>", "du", "einen Balkon?", "Ja, ich habe einen Balkon."], ["<b>Ist</b>", "die Wohnung", "groß?", "Nein, sie ist nicht groß."], ["<b>Kommst</b>", "du", "heute?", "Nein, ich komme heute nicht."]])
def B(lang):
    if lang == "ru":
        return ("<p>В вопросе, на который отвечают «да» или «нет», <b>глагол</b> стоит <b>первым</b>, за ним — подлежащее: <b>Hast du</b> einen Balkon? Вопросительного слова нет. "
                "Ответ: <b>Ja</b>, + обычное предложение; <b>Nein</b>, + отрицание: nicht (не) или kein (никакой, нет).</p>" + TAB(None),
                ["Вопрос «да/нет» → глагол на 1-м месте: <b>Kommst</b> du?", "Глагол согласуем с подлежащим: Kommst <b>du</b>? Kommt <b>er</b>?", "Ja, ich … / Nein, ich … — в ответе снова обычный порядок.", "Нет + существительное → kein; нет + остальное → nicht."],
                [("Hast du einen Balkon? — Ja.", "У тебя есть балкон? — Да."), ("Ist die Wohnung groß? — Nein, sie ist nicht groß.", "Квартира большая? — Нет."), ("Sprechen Sie Deutsch?", "Вы говорите по-немецки?"), ("Hast du ein Auto? — Nein, ich habe kein Auto.", "У тебя есть машина? — Нет.")],
                ["✗ <b>Du hast</b> einen Balkon? → ✓ <b>Hast du</b> einen Balkon?", "✗ <b>Kommt</b> du heute? → ✓ <b>Kommst</b> du heute?", "✗ Ja, ich <b>hast</b> Zeit → ✓ Ja, ich <b>habe</b> Zeit", "✗ ich habe <b>nicht</b> Kinder → ✓ ich habe <b>keine</b> Kinder"])
    if lang == "de":
        return ("<p>Ja/Nein-Fragen: <b>Verb</b> auf Position 1, dann Subjekt: Hast du einen Balkon? Antwort: <b>Ja</b>, + Satz; <b>Nein</b>, + nicht / kein.</p>" + TAB(None),
                ["<b>Verb</b> vorn: Kommst du?", "Verb passt zum Subjekt.", "Antwort mit normaler Wortstellung.", "Nomen → kein, sonst → nicht."],
                [("Hast du einen Balkon? — Ja.", ""), ("Ist die Wohnung groß? — Nein, sie ist nicht groß.", ""), ("Sprechen Sie Deutsch?", ""), ("Hast du ein Auto? — Nein, ich habe kein Auto.", "")],
                ["✗ <b>Du hast</b> einen Balkon? → ✓ <b>Hast du</b> einen Balkon?", "✗ <b>Kommt</b> du heute? → ✓ <b>Kommst</b> du heute?", "✗ Ja, ich <b>hast</b> Zeit → ✓ Ja, ich <b>habe</b> Zeit", "✗ ich habe <b>nicht</b> Kinder → ✓ ich habe <b>keine</b> Kinder"])
    return ("<p>In a question answered with \"yes\" or \"no\", the <b>verb</b> comes <b>first</b>, then the subject: <b>Hast du</b> einen Balkon? There's no question word. "
            "The answer: <b>Ja</b>, + a normal sentence; <b>Nein</b>, + a negative: nicht (not) or kein (no).</p>" + TAB(None),
            ["Yes/no question → verb in position 1: <b>Kommst</b> du?", "Match the verb to the subject: Kommst <b>du</b>? Kommt <b>er</b>?", "Ja, ich … / Nein, ich … — the answer has normal word order.", "No + noun → kein; no + anything else → nicht."],
            [("Hast du einen Balkon? — Ja.", "Do you have a balcony? — Yes."), ("Ist die Wohnung groß? — Nein, sie ist nicht groß.", "Is the flat big? — No, it isn't."), ("Sprechen Sie Deutsch?", "Do you speak German?"), ("Hast du ein Auto? — Nein, ich habe kein Auto.", "Do you have a car? — No, I don't.")],
            ["✗ <b>Du hast</b> einen Balkon? → ✓ <b>Hast du</b> einen Balkon?", "✗ <b>Kommt</b> du heute? → ✓ <b>Kommst</b> du heute?", "✗ Ja, ich <b>hast</b> Zeit → ✓ Ja, ich <b>habe</b> Zeit", "✗ ich habe <b>nicht</b> Kinder → ✓ ich habe <b>keine</b> Kinder"])

RULE = rule(ELS, T, "Hast du einen Balkon? — Ja. / Nein.", {l: B(l) for l in ("ru", "de", "en")})
