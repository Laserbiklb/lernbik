# A2.5.0 Indirekte Fragen mit W-Wort
from _lib import rule, note, table

ELS = {
 "wo": note("Где? → <b>wo</b> остаётся, глагол в конец.", "Wo? → <b>wo</b> bleibt, Verb ans Ende.", "Where? → <b>wo</b> stays, verb to the end."),
 "wann": note("Когда? → <b>wann</b> остаётся, глагол в конец.", "Wann? → <b>wann</b> bleibt, Verb ans Ende.", "When? → <b>wann</b> stays, verb to the end."),
 "wie": note("Как? / Сколько? → <b>wie</b> (wie viel, wie lange) остаётся.", "Wie? → <b>wie</b> (wie viel, wie lange) bleibt.", "How? → <b>wie</b> (wie viel, wie lange) stays."),
 "was": note("Что? → <b>was</b> остаётся (также wer, warum, welch-).", "Was? → <b>was</b> bleibt (auch wer, warum, welch-).", "What? → <b>was</b> stays (also wer, warum, welch-)."),
 "Ende": note("В косвенном вопросе изменяемый глагол — <b>в конце</b>.", "In der indirekten Frage steht das konjugierte Verb <b>am Ende</b>.", "In an indirect question the conjugated verb goes <b>at the end</b>."),
}
W = ["wo", "wann", "wie", "was", "ob", "dass"]
def opts(a): return ";".join([x for x in W if x != a][:3])
T = f"""
P|wo|Wo ist der Drucker?|Wissen Sie, ___ der Drucker ist?|wo|{opts('wo')}|Вы не знаете, где принтер?|Do you know where the printer is?
P|wo|Wo wohnt Frau Klein?|Können Sie mir sagen, ___ Frau Klein wohnt? — In der Bahnhofstraße.|wo|{opts('wo')}|Не подскажете, где живёт госпожа Кляйн? — На Банхофштрассе.|Could you tell me where Ms Klein lives? — In Bahnhofstraße.
T|wo|Wo ist das Büro?|Ich weiß nicht, ___ das Büro ist.||Я не знаю, где офис.|I don't know where the office is.
E|wo|Wo kann ich parken?|Wissen Sie, was ich hier parken kann?|was|wo|Вы не знаете, где здесь можно припарковаться?|Do you know where I can park here?
P|wo|Wo arbeitet er?|Weißt du, ___ dein Bruder arbeitet? — Bei der Post.|wo|{opts('wo')}|Ты не знаешь, где работает твой брат? — На почте.|Do you know where your brother works? — At the post office.
T|wo|Wo finde ich Ordner?|Können Sie mir sagen, ___ ich neue Ordner finde?||Не подскажете, где найти новые папки?|Could you tell me where I can find new folders?
P|wo|Wo liegt der Schlüssel?|Ich habe vergessen, ___ der Schlüssel liegt.|wo|{opts('wo')}|Я забыл, где лежит ключ.|I've forgotten where the key is.
E|wo|Wo ist die Toilette?|Entschuldigung, wissen Sie, ob die Toilette ist?|ob|wo|Извините, вы не знаете, где туалет?|Excuse me, do you know where the toilet is?
P|wo|Wo hält der Bus?|Sag mir bitte, ___ der Bus hält. — Dort an der Ecke.|wo|{opts('wo')}|Скажи, пожалуйста, где останавливается автобус. — Вон там, на углу.|Please tell me where the bus stops. — Over there on the corner.
T|wo|Wo ist mein Handy?|Weißt du, ___ mein Handy ist?||Ты не знаешь, где мой телефон?|Do you know where my phone is?
P|wann|Wann beginnt die Besprechung?|Wissen Sie, ___ die Besprechung beginnt? — Um zehn.|wann|{opts('wann')}|Вы не знаете, когда начинается совещание? — В десять.|Do you know when the meeting starts? — At ten.
P|wann|Wann kommt der Techniker?|Können Sie mir sagen, ___ der Techniker kommt?|wann|{opts('wann')}|Не подскажете, когда придёт техник?|Could you tell me when the technician is coming?
T|wann|Wann hat er Urlaub?|Ich weiß nicht, ___ er Urlaub hat.||Я не знаю, когда у него отпуск.|I don't know when he's on holiday.
E|wann|Wann fährt der Zug?|Weißt du, wo der Zug fährt? — Um 9 Uhr.|wo|wann|Ты не знаешь, когда идёт поезд? — В 9 часов.|Do you know when the train leaves? — At 9.
P|wann|Wann ist das Büro geöffnet?|Ich möchte wissen, ___ das Büro geöffnet ist.|wann|{opts('wann')}|Я хотел бы узнать, когда открыт офис.|I'd like to know when the office is open.
T|wann|Wann ist die Pause?|Weißt du, ___ wir Pause haben?||Ты не знаешь, когда у нас перерыв?|Do you know when we have a break?
P|wann|Wann bekomme ich das Geld?|Können Sie mir sagen, ___ ich das Geld bekomme? — Nächste Woche.|wann|{opts('wann')}|Не подскажете, когда я получу деньги? — На следующей неделе.|Could you tell me when I'll get the money? — Next week.
E|wann|Wann kommt die Post?|Ich weiß nicht, wie die Post kommt. — Meistens um elf.|wie|wann|Я не знаю, когда приходит почта. — Обычно в одиннадцать.|I don't know when the post comes. — Usually at eleven.
P|wann|Wann endet der Kurs?|Wissen Sie schon, ___ der Kurs endet?|wann|{opts('wann')}|Вы уже знаете, когда заканчивается курс?|Do you already know when the course ends?
T|wann|Wann fängt die Schicht an?|Sag mir bitte, ___ die Schicht anfängt.||Скажи, пожалуйста, когда начинается смена.|Please tell me when the shift starts.
P|wie|Wie funktioniert der Drucker?|Können Sie mir zeigen, ___ der Drucker funktioniert?|wie|{opts('wie')}|Можете показать, как работает принтер?|Can you show me how the printer works?
P|wie|Wie viel kostet das?|Wissen Sie, ___ viel das kostet?|wie|{opts('wie')}|Вы не знаете, сколько это стоит?|Do you know how much it costs?
T|wie|Wie heißt der neue Kollege?|Weißt du, ___ der neue Kollege heißt?||Ты не знаешь, как зовут нового коллегу?|Do you know what the new colleague is called?
E|wie|Wie lange dauert das?|Können Sie mir sagen, wann lange das dauert?|wann|wie|Не подскажете, сколько это продлится?|Could you tell me how long it takes?
P|wie|Wie komme ich zum Bahnhof?|Entschuldigung, können Sie mir sagen, ___ ich zum Bahnhof komme?|wie|{opts('wie')}|Извините, не подскажете, как пройти к вокзалу?|Excuse me, could you tell me how to get to the station?
T|wie|Wie alt ist er?|Ich weiß nicht, ___ alt er ist.||Я не знаю, сколько ему лет.|I don't know how old he is.
P|wie|Wie spät ist es?|Weißt du, ___ spät es ist?|wie|{opts('wie')}|Ты не знаешь, который час?|Do you know what time it is?
E|wie|Wie schreibt man das?|Ich weiß nicht, was man das schreibt.|was|wie|Я не знаю, как это пишется.|I don't know how you spell that.
P|wie|Wie oft fährt der Bus?|Wissen Sie, ___ oft der Bus fährt?|wie|{opts('wie')}|Вы не знаете, как часто ходит автобус?|Do you know how often the bus runs?
T|wie|Wie geht das?|Erklär mir bitte, ___ das geht.||Объясни мне, пожалуйста, как это делается.|Please explain to me how it works.
P|was|Was ist passiert?|Weißt du, ___ passiert ist?|was|{opts('was')}|Ты не знаешь, что случилось?|Do you know what happened?
P|was|Was kostet der Kurs?|Können Sie mir sagen, ___ der Kurs kostet?|was|{opts('was')}|Не подскажете, сколько стоит курс?|Could you tell me what the course costs?
T|was|Was bedeutet das Wort?|Ich weiß nicht, ___ das Wort bedeutet.||Я не знаю, что значит это слово.|I don't know what the word means.
E|was|Was möchtest du trinken?|Sag mir, wo du trinken möchtest. — Einen Tee, bitte.|wo|was|Скажи, что ты будешь пить. — Чай, пожалуйста.|Tell me what you'd like to drink. — A tea, please.
P|was|Wer ist der Chef?|Wissen Sie, ___ hier der Chef ist?|wer|wen;wem;wessen|Вы не знаете, кто здесь начальник?|Do you know who the boss is here?
T|was|Warum ist er nicht da?|Weißt du, ___ er heute nicht da ist?|warum|wieso;weshalb|Ты не знаешь, почему его сегодня нет?|Do you know why he isn't here today?
P|was|Was muss ich mitbringen?|Ich möchte wissen, ___ ich mitbringen muss.|was|{opts('was')}|Я хотел бы знать, что мне взять с собой.|I'd like to know what I need to bring.
E|was|Welche Taste ist das?|Können Sie mir sagen, was Taste ich drücken muss?|was|welche|Не подскажете, какую клавишу нажать?|Could you tell me which key I have to press?
P|was|Was ist dein Lieblingsessen?|Ich möchte wissen, ___ dein Lieblingsessen ist.|was|{opts('was')}|Я хочу знать, какое у тебя любимое блюдо.|I'd like to know what your favourite food is.
T|was|Was hat der Arzt gesagt?|Erzähl mal, ___ der Arzt gesagt hat.||Расскажи, что сказал врач.|Tell me what the doctor said.
T|Ende|Wo ist der Drucker?|Wissen Sie, wo der Drucker ___?|ist||Вы не знаете, где принтер?|Do you know where the printer is?
T|Ende|Wann kommst du?|Sag mir, wann du ___. (kommen)|kommst||Скажи мне, когда ты придёшь.|Tell me when you're coming.
O|Ende|Wo ist das Büro?|Wo ist das Büro?|Können Sie mir sagen, wo das Büro ist?||Где офис? — Не подскажете, где офис?|Where is the office? — Could you tell me where the office is?
O|Ende|Wann beginnt der Kurs?|Wann beginnt der Kurs?|Wissen Sie, wann der Kurs beginnt?||Когда начинается курс? — Вы не знаете, когда начинается курс?|When does the course start? — Do you know when the course starts?
O|Ende|Wie heißt sie?|Wie heißt die Kollegin?|Weißt du, wie die Kollegin heißt?||Как зовут коллегу? — Ты не знаешь, как её зовут?|What's the colleague's name? — Do you know what she's called?
O|Ende|Was hast du gekauft?|Was hast du gekauft?|Zeig mir, was du gekauft hast.||Что ты купил? — Покажи мне, что ты купил.|What did you buy? — Show me what you bought.
T|Ende|Wann kann ich anfangen?|Ich möchte wissen, wann ich anfangen ___.|kann||Я хотел бы знать, когда я могу начать.|I'd like to know when I can start.
O|Ende|Wie viel kostet das?|Wie viel kostet das?|Wissen Sie, wie viel das kostet?||Сколько это стоит? — Вы не знаете, сколько это стоит?|How much is it? — Do you know how much it is?
T|Ende|Wo hast du geparkt?|Weißt du noch, wo du ___? (parken, Perfekt)|geparkt hast||Ты помнишь, где ты припарковался?|Do you remember where you parked?
O|Ende|Was bedeutet das?|Was bedeutet das?|Ich weiß nicht, was das bedeutet.||Что это значит? — Я не знаю, что это значит.|What does it mean? — I don't know what it means.
"""
TAB = lambda h: table(h, [["Wo ist der Drucker?", "Wissen Sie, <b>wo</b> der Drucker <b>ist</b>?"], ["Wann kommt er?", "Ich weiß nicht, <b>wann</b> er <b>kommt</b>."], ["Was hast du gekauft?", "Zeig mir, <b>was</b> du gekauft <b>hast</b>."]])
def B(lang):
    if lang == "ru":
        return ("<p>Чтобы спросить вежливо, вопрос прячут в предложение: <i>Wissen Sie, … / Können Sie mir sagen, … / Ich weiß nicht, …</i>. "
                "Вопросительное слово (<b>wo, wann, wie, was</b>, wer, warum …) остаётся, а изменяемый глагол уходит <b>в конец</b> (Ende). Перед W-словом — запятая.</p>" + TAB(["Вопрос", "Косвенный вопрос"]),
                ["Начни с вежливой фразы: Wissen Sie, … / Können Sie mir sagen, …", "Поставь то же вопросительное слово: <b>wo</b>, <b>wann</b>, <b>wie</b>, <b>was</b> …",
                 "Дальше подлежащее и всё остальное, а глагол — <b>в самый конец</b>: …, wo der Drucker <b>ist</b>.", "Не путай: «где» — wo, «что» — was, «как» — wie, «когда» — wann."],
                [("Wissen Sie, wo der Drucker ist?", "Вы не знаете, где принтер?"), ("Können Sie mir sagen, wann der Kurs beginnt?", "Не подскажете, когда начинается курс?"),
                 ("Ich weiß nicht, wie das funktioniert.", "Я не знаю, как это работает."), ("Weißt du, was passiert ist?", "Ты не знаешь, что случилось?")],
                ["✗ Wissen Sie, wo <b>ist</b> der Drucker? → ✓ wo der Drucker <b>ist</b>", "✗ Wissen Sie, <b>ob</b> die Toilette ist? (о месте) → ✓ <b>wo</b> die Toilette ist",
                 "✗ <b>wann</b> lange → ✓ <b>wie</b> lange", "✗ Ich weiß nicht, <b>was</b> man das schreibt → ✓ <b>wie</b> man das schreibt"])
    if lang == "de":
        return ("<p>Höflich fragt man indirekt: <i>Wissen Sie, … / Können Sie mir sagen, … / Ich weiß nicht, …</i>. "
                "Das Fragewort (<b>wo, wann, wie, was</b>, wer, warum …) bleibt, das konjugierte Verb geht ans <b>Ende</b>. Vor dem Fragewort steht ein Komma.</p>" + TAB(["Frage", "Indirekte Frage"]),
                ["Beginne mit einem höflichen Satz: Wissen Sie, … / Können Sie mir sagen, …", "Dann das Fragewort: <b>wo</b>, <b>wann</b>, <b>wie</b>, <b>was</b> …",
                 "Dann das Subjekt und der Rest, das Verb ganz ans <b>Ende</b>: …, wo der Drucker <b>ist</b>.", "Ort — wo, Sache — was, Art — wie, Zeit — wann."],
                [("Wissen Sie, wo der Drucker ist?", ""), ("Können Sie mir sagen, wann der Kurs beginnt?", ""), ("Ich weiß nicht, wie das funktioniert.", ""), ("Weißt du, was passiert ist?", "")],
                ["✗ Wissen Sie, wo <b>ist</b> der Drucker? → ✓ wo der Drucker <b>ist</b>", "✗ Wissen Sie, <b>ob</b> die Toilette ist? (Ort) → ✓ <b>wo</b> die Toilette ist",
                 "✗ <b>wann</b> lange → ✓ <b>wie</b> lange", "✗ Ich weiß nicht, <b>was</b> man das schreibt → ✓ <b>wie</b> man das schreibt"])
    return ("<p>To ask politely, put the question inside a sentence: <i>Wissen Sie, … / Können Sie mir sagen, … / Ich weiß nicht, …</i>. "
            "The question word (<b>wo, wann, wie, was</b>, wer, warum …) stays and the conjugated verb goes to the <b>end</b> (Ende). A comma goes before the question word.</p>" + TAB(["Question", "Indirect question"]),
            ["Start with a polite phrase: Wissen Sie, … / Können Sie mir sagen, …", "Then the same question word: <b>wo</b>, <b>wann</b>, <b>wie</b>, <b>was</b> …",
             "Then the subject and the rest, the verb right at the <b>end</b>: …, wo der Drucker <b>ist</b>.", "Place — wo, thing — was, manner — wie, time — wann."],
            [("Wissen Sie, wo der Drucker ist?", "Do you know where the printer is?"), ("Können Sie mir sagen, wann der Kurs beginnt?", "Could you tell me when the course starts?"),
             ("Ich weiß nicht, wie das funktioniert.", "I don't know how it works."), ("Weißt du, was passiert ist?", "Do you know what happened?")],
            ["✗ Wissen Sie, wo <b>ist</b> der Drucker? → ✓ wo der Drucker <b>ist</b>", "✗ Wissen Sie, <b>ob</b> die Toilette ist? (a place) → ✓ <b>wo</b> die Toilette ist",
             "✗ <b>wann</b> lange → ✓ <b>wie</b> lange", "✗ Ich weiß nicht, <b>was</b> man das schreibt → ✓ <b>wie</b> man das schreibt"])

RULE = rule(ELS, T, "Wissen Sie, wo der Drucker ist?", {l: B(l) for l in ("ru", "de", "en")})
