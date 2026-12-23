# A2.3.1 ja, nein, doch
from _lib import rule, note, table

ELS = {
 "ja": note("Обычный вопрос, ответ «да» → <b>ja</b>.", "Positive Frage, Antwort positiv → <b>ja</b>.", "A positive question, answer yes → <b>ja</b>."),
 "nein": note("Ответ «нет» (на любой вопрос) → <b>nein</b>.", "Antwort negativ → <b>nein</b>.", "Answer no → <b>nein</b>."),
 "doch": note("Вопрос с <b>nicht / kein</b>, а ответ положительный («нет, как раз да») → <b>doch</b>.", "Frage mit <b>nicht / kein</b>, Antwort positiv → <b>doch</b>.", "A question with <b>nicht / kein</b>, but a positive answer → <b>doch</b>."),
}
J = "ja;nein;doch"
def o(a): return ";".join(x for x in ["Ja", "Nein", "Doch"] if x != a)
T = f"""
P|ja|+ Frage, + Antwort|Hast du Zeit? — ___, ich habe Zeit.|Ja|{o('Ja')}|У тебя есть время? — Да, есть.|Do you have time? — Yes, I do.
P|ja|+ Frage, + Antwort|Kommst du morgen? — ___, gern.|Ja|{o('Ja')}|Ты придёшь завтра? — Да, с удовольствием.|Are you coming tomorrow? — Yes, gladly.
T|ja|+ Frage, + Antwort|Ist das dein Fahrrad? — ___, das ist meins.||Это твой велосипед? — Да, мой.|Is that your bike? — Yes, it's mine.
E|ja|+ Frage, + Antwort|Möchtest du Kaffee? — Doch, gern.|Doch|Ja|Хочешь кофе? — Да, с удовольствием.|Would you like a coffee? — Yes, please.
P|ja|+ Frage, + Antwort|Wohnst du in Lüneburg? — ___, seit zwei Jahren.|Ja|{o('Ja')}|Ты живёшь в Люнебурге? — Да, уже два года.|Do you live in Lüneburg? — Yes, for two years.
T|ja|+ Frage, + Antwort|Sprechen Sie Englisch? — ___, ein bisschen.||Вы говорите по-английски? — Да, немного.|Do you speak English? — Yes, a little.
P|ja|+ Frage, + Antwort|Hast du die Hausaufgaben gemacht? — ___, alle.|Ja|{o('Ja')}|Ты сделал домашку? — Да, всю.|Have you done your homework? — Yes, all of it.
E|ja|+ Frage, + Antwort|Bist du müde? — Doch, sehr.|Doch|Ja|Ты устал? — Да, очень.|Are you tired? — Yes, very.
P|ja|+ Frage, + Antwort|Gefällt dir die Wohnung? — ___, sehr!|Ja|{o('Ja')}|Тебе нравится квартира? — Да, очень!|Do you like the flat? — Yes, very much!
T|ja|+ Frage, + Antwort|Kennst du Anna? — ___, wir sind Freundinnen.||Ты знаешь Анну? — Да, мы подруги.|Do you know Anna? — Yes, we're friends.
P|ja|+ Frage, + Antwort|Ist der Platz frei? — ___, bitte.|Ja|{o('Ja')}|Место свободно? — Да, пожалуйста.|Is this seat free? — Yes, go ahead.
P|ja|+ Frage, + Antwort|Hat das Geschäft heute geöffnet? — ___, bis 20 Uhr.|Ja|{o('Ja')}|Магазин сегодня открыт? — Да, до 20 часов.|Is the shop open today? — Yes, until 8 pm.
P|nein|+ Frage, − Antwort|Hast du Zeit? — ___, leider nicht.|Nein|{o('Nein')}|У тебя есть время? — Нет, к сожалению.|Do you have time? — No, unfortunately not.
P|nein|− Frage, − Antwort|Hast du keine Zeit? — ___, ich habe keine Zeit.|Nein|{o('Nein')}|У тебя нет времени? — Нет, нету.|Don't you have time? — No, I don't.
T|nein|+ Frage, − Antwort|Kommst du mit? — ___, ich bleibe zu Hause.||Пойдёшь с нами? — Нет, я останусь дома.|Are you coming along? — No, I'm staying at home.
E|nein|− Frage, − Antwort|Kommst du nicht mit? — Doch, ich bin krank.|Doch|Nein|Ты не пойдёшь с нами? — Нет, я болею.|Aren't you coming along? — No, I'm ill.
P|nein|+ Frage, − Antwort|Ist das dein Schlüssel? — ___, das ist nicht meiner.|Nein|{o('Nein')}|Это твой ключ? — Нет, не мой.|Is that your key? — No, it's not mine.
T|nein|− Frage, − Antwort|Isst du kein Fleisch? — ___, ich bin Vegetarier.||Ты не ешь мясо? — Нет, я вегетарианец.|Don't you eat meat? — No, I'm a vegetarian.
P|nein|− Frage, − Antwort|Hast du nicht angerufen? — ___, ich hatte keine Zeit.|Nein|{o('Nein')}|Ты не позвонил? — Нет, не было времени.|Didn't you call? — No, I didn't have time.
E|nein|+ Frage, − Antwort|Möchtest du noch Suppe? — Doch, danke, ich bin satt.|Doch|Nein|Хочешь ещё супа? — Нет, спасибо, я сыт.|Would you like more soup? — No thanks, I'm full.
P|nein|+ Frage, − Antwort|Regnet es? — ___, die Sonne scheint.|Nein|{o('Nein')}|Идёт дождь? — Нет, светит солнце.|Is it raining? — No, the sun is shining.
T|nein|− Frage, − Antwort|Hast du keinen Hunger? — ___, gar nicht.||Ты не голоден? — Нет, совсем.|Aren't you hungry? — No, not at all.
P|nein|− Frage, − Antwort|Ist das nicht dein Auto? — ___, das gehört meinem Bruder.|Nein|{o('Nein')}|Разве это не твоя машина? — Нет, она брата.|Isn't that your car? — No, it's my brother's.
P|nein|+ Frage, − Antwort|Bist du verheiratet? — ___, ich bin ledig.|Nein|{o('Nein')}|Ты женат? — Нет, я холост.|Are you married? — No, I'm single.
P|doch|− Frage, + Antwort|Hast du keine Zeit? — ___, ich habe Zeit.|Doch|{o('Doch')}|У тебя нет времени? — Есть!|Don't you have time? — Yes, I do!
P|doch|− Frage, + Antwort|Kommst du nicht mit? — ___, ich komme mit!|Doch|{o('Doch')}|Ты не пойдёшь с нами? — Пойду!|Aren't you coming along? — Yes, I am!
T|doch|− Frage, + Antwort|Isst du kein Fleisch? — ___, ich esse gern Fleisch.||Ты не ешь мясо? — Ем, и с удовольствием.|Don't you eat meat? — Yes, I like meat.
E|doch|− Frage, + Antwort|Hast du keinen Hunger? — Ja, großen Hunger!|Ja|Doch|Ты не голоден? — Ещё как голоден!|Aren't you hungry? — Yes, very hungry!
P|doch|− Frage, + Antwort|Das ist nicht dein Auto, oder? — ___, das ist meins.|Doch|Ja;Nein|Это ведь не твоя машина? — Моя.|That isn't your car, is it? — Yes, it's mine.
T|doch|− Frage, + Antwort|Hast du die Hausaufgaben nicht gemacht? — ___, sie sind fertig!||Ты не сделал домашку? — Сделал, она готова!|Haven't you done your homework? — Yes, it's done!
P|doch|− Frage, + Antwort|Du kommst nicht aus Polen, oder? — ___, aus Warschau.|Doch|{o('Doch')}|Ты ведь не из Польши? — Из Польши, из Варшавы.|You're not from Poland, are you? — Yes I am, from Warsaw.
E|doch|− Frage, + Antwort|Hast du keine Geschwister? — Ja, einen Bruder.|Ja|Doch|У тебя нет братьев и сестёр? — Есть, брат.|Don't you have any brothers or sisters? — Yes, a brother.
P|doch|− Frage, + Antwort|Magst du keine Schokolade? — ___, sehr!|Doch|{o('Doch')}|Ты не любишь шоколад? — Очень люблю!|Don't you like chocolate? — Yes, very much!
T|doch|− Frage, + Antwort|Bist du nicht müde? — ___, sehr müde.||Ты не устал? — Ещё как устал.|Aren't you tired? — Yes, very tired.
P|doch|− Frage, + Antwort|Hast du nicht angerufen? — ___, zweimal!|Doch|{o('Doch')}|Ты не позвонил? — Звонил, дважды!|Didn't you call? — Yes, twice!
P|doch|− Frage, + Antwort|Gibt es hier keinen Supermarkt? — ___, gleich um die Ecke.|Doch|{o('Doch')}|Здесь нет супермаркета? — Есть, прямо за углом.|Isn't there a supermarket here? — Yes, just round the corner.
E|doch|− Frage, + Antwort|Hast du kein Auto? — Ja, ein kleines.|Ja|Doch|У тебя нет машины? — Есть, маленькая.|Don't you have a car? — Yes, a small one.
T|doch|− Frage, + Antwort|Gehst du heute nicht zur Arbeit? — ___, um zehn.||Ты сегодня не идёшь на работу? — Иду, в десять.|Aren't you going to work today? — Yes, at ten.
P|doch|− Frage, + Antwort|Der Laden ist nicht geschlossen, oder? — ___, leider ist er schon zu.|Doch|Ja;Nein|Магазин ведь не закрыт? — Закрыт, к сожалению.|The shop isn't closed, is it? — Yes, unfortunately it is.
P|doch|− Frage, + Antwort|Warst du noch nie in Berlin? — ___, schon dreimal!|Doch|{o('Doch')}|Ты ни разу не был в Берлине? — Был, уже трижды!|Have you never been to Berlin? — Yes, three times!
P|nein|− Frage, − Antwort|Ist der Laden nicht geöffnet? — ___, er ist schon zu.|Nein|{o('Nein')}|Магазин не открыт? — Нет, уже закрыт.|Isn't the shop open? — No, it's already closed.
O|doch|doch|Hast du keine Zeit?|Doch, ich habe Zeit.||У тебя нет времени? — Есть!|Don't you have time? — Yes, I do.
O|nein|nein|Hast du keine Zeit?|Nein, ich habe keine Zeit.||У тебя нет времени? — Нет.|Don't you have time? — No, I don't.
O|ja|ja|Hast du Zeit?|Ja, ich habe Zeit.||У тебя есть время? — Да.|Do you have time? — Yes, I do.
O|doch|doch|Kommst du nicht?|Doch, ich komme gleich.||Ты не придёшь? — Приду, сейчас.|Aren't you coming? — Yes, I'm coming right away.
O|nein|nein|Möchtest du noch etwas?|Nein, danke, ich bin satt.||Хочешь ещё чего-нибудь? — Нет, спасибо, я сыт.|Would you like anything else? — No thanks, I'm full.
P|doch|− Frage, + Antwort|Du warst gestern nicht im Kurs, oder? — ___, ich war da!|Doch|{o('Doch')}|Тебя ведь вчера не было на курсе? — Был!|You weren't in class yesterday, were you? — Yes, I was there!
P|ja|+ Frage, + Antwort|Brauchst du Hilfe? — ___, bitte!|Ja|{o('Ja')}|Тебе нужна помощь? — Да, пожалуйста!|Do you need help? — Yes, please!
P|nein|+ Frage, − Antwort|Ist es schon spät? — ___, erst acht Uhr.|Nein|{o('Nein')}|Уже поздно? — Нет, только восемь.|Is it late already? — No, only eight o'clock.
T|ja|+ Frage, + Antwort|Hast du Hunger? — ___, großen Hunger!||Ты голоден? — Да, очень!|Are you hungry? — Yes, very!
"""
TAB = lambda h: table(h, [["Hast du Zeit?", "<b>Ja</b>, ich habe Zeit.", "<b>Nein</b>, ich habe keine Zeit."], ["Hast du <b>keine</b> Zeit?", "<b>Doch</b>, ich habe Zeit.", "<b>Nein</b>, ich habe keine Zeit."]])
def B(lang):
    t = {"ru": ["Вопрос", "Ответ «да»", "Ответ «нет»"], "de": ["Frage", "positiv", "negativ"], "en": ["Question", "Yes", "No"]}[lang]
    if lang == "ru":
        return ("<p>На обычный вопрос отвечают <b>ja</b> или <b>nein</b>. Если в вопросе есть <b>nicht</b> или <b>kein</b>, а ответ положительный («нет, как раз да»), говорят <b>doch</b>. "
                "Ответ «нет» на такой вопрос — по-прежнему <b>nein</b>.</p>" + TAB(t),
                ["В вопросе нет nicht / kein? → ja или nein.", "В вопросе есть nicht / kein, а ты хочешь сказать «да, есть / да, сделал»? → <b>doch</b>.",
                 "В вопросе nicht / kein, и ты соглашаешься с отрицанием? → <b>nein</b>.", "«ja» на вопрос с kein звучит неясно — лучше doch."],
                [("Hast du keine Zeit? — Doch!", "У тебя нет времени? — Есть!"), ("Kommst du nicht mit? — Doch, ich komme.", "Ты не пойдёшь? — Пойду."),
                 ("Hast du keine Zeit? — Nein, leider nicht.", "У тебя нет времени? — Нет, к сожалению."), ("Hast du Zeit? — Ja.", "У тебя есть время? — Да.")],
                ["✗ Hast du keinen Hunger? — <b>Ja</b>, großen Hunger! → ✓ <b>Doch</b> …", "✗ Möchtest du Kaffee? — <b>Doch</b> → ✓ <b>Ja</b> (в вопросе нет nicht/kein)",
                 "✗ Kommst du nicht mit? — <b>Doch</b>, ich bin krank → ✓ <b>Nein</b>, ich bin krank"])
    if lang == "de":
        return ("<p>Auf eine normale Frage antwortet man <b>ja</b> oder <b>nein</b>. Hat die Frage <b>nicht</b> oder <b>kein</b> und die Antwort ist positiv, sagt man <b>doch</b>. "
                "Eine negative Antwort ist weiter <b>nein</b>.</p>" + TAB(t),
                ["Kein nicht / kein in der Frage? → ja oder nein.", "nicht / kein in der Frage, aber die Antwort ist positiv? → <b>doch</b>.",
                 "nicht / kein in der Frage und die Antwort ist negativ? → <b>nein</b>.", "„Ja“ auf eine Frage mit kein ist unklar — besser doch."],
                [("Hast du keine Zeit? — Doch!", ""), ("Kommst du nicht mit? — Doch, ich komme.", ""), ("Hast du keine Zeit? — Nein, leider nicht.", ""), ("Hast du Zeit? — Ja.", "")],
                ["✗ Hast du keinen Hunger? — <b>Ja</b>, großen Hunger! → ✓ <b>Doch</b> …", "✗ Möchtest du Kaffee? — <b>Doch</b> → ✓ <b>Ja</b> (kein nicht/kein in der Frage)",
                 "✗ Kommst du nicht mit? — <b>Doch</b>, ich bin krank → ✓ <b>Nein</b>, ich bin krank"])
    return ("<p>A normal question is answered with <b>ja</b> or <b>nein</b>. If the question has <b>nicht</b> or <b>kein</b> and the answer is positive (\"yes, I do / yes, there is\"), say <b>doch</b>. "
            "A negative answer is still <b>nein</b>.</p>" + TAB(t),
            ["No nicht / kein in the question? → ja or nein.", "nicht / kein in the question but the answer is positive? → <b>doch</b>.",
             "nicht / kein in the question and the answer is negative? → <b>nein</b>.", "\"ja\" to a question with kein is unclear — use doch."],
            [("Hast du keine Zeit? — Doch!", "Don't you have time? — Yes, I do!"), ("Kommst du nicht mit? — Doch, ich komme.", "Aren't you coming? — Yes, I am."),
             ("Hast du keine Zeit? — Nein, leider nicht.", "Don't you have time? — No, sadly not."), ("Hast du Zeit? — Ja.", "Do you have time? — Yes.")],
            ["✗ Hast du keinen Hunger? — <b>Ja</b>, großen Hunger! → ✓ <b>Doch</b> …", "✗ Möchtest du Kaffee? — <b>Doch</b> → ✓ <b>Ja</b> (no nicht/kein in the question)",
             "✗ Kommst du nicht mit? — <b>Doch</b>, ich bin krank → ✓ <b>Nein</b>, ich bin krank"])

RULE = rule(ELS, T, "Hast du keine Zeit? — Doch!", {l: B(l) for l in ("ru", "de", "en")})
