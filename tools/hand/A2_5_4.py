# A2.5.4 Höfliche Bitten: Könnten Sie …?
from _lib import rule, note, table

ELS = {
 "Könnten": note("Sie (вы, вежливо), wir, sie (они) → <b>Könnten</b>.", "Sie, wir, sie (Plural) → <b>Könnten</b>.", "Sie, wir, sie (they) → <b>Könnten</b>."),
 "Könntest": note("du → <b>Könntest</b>.", "du → <b>Könntest</b>.", "du → <b>Könntest</b>."),
 "Könntet": note("ihr → <b>Könntet</b>.", "ihr → <b>Könntet</b>.", "ihr → <b>Könntet</b>."),
 "könnte": note("ich, er, sie, es → <b>könnte</b>: Ich könnte … / Könnte ich …?", "ich, er, sie, es → <b>könnte</b>: Ich könnte … / Könnte ich …?", "ich, er, sie, es → <b>könnte</b>: Ich könnte … / Könnte ich …?"),
 "Ende": note("Könnten — первым (это вопрос), <b>инфинитив — в конце</b>.", "Könnten steht vorn (Frage), <b>der Infinitiv am Ende</b>.", "Könnten comes first (a question), <b>the infinitive at the end</b>."),
}
K = ["Könnten", "Könntest", "Könntet", "Könnte"]
o = lambda a: ";".join([x for x in K if x != a] + ["Können"])[:]
T = f"""
P|Könnten|Sie|___ Sie mir bitte helfen?|Könnten|Könntest;Könntet;Könnte|Не могли бы вы мне помочь?|Could you help me, please?
P|Könnten|Sie|___ Sie das Fenster schließen?|Könnten|Könntest;Könntet;Könnte|Не могли бы вы закрыть окно?|Could you close the window?
T|Könnten|Sie|___ Sie bitte etwas langsamer sprechen?||Не могли бы вы говорить чуть медленнее?|Could you speak a bit more slowly, please?
E|Könnten|Sie|Könntest Sie mir die Datei schicken?|Könntest|Könnten|Не могли бы вы прислать мне файл?|Could you send me the file?
P|Könnten|Sie|___ Sie mir sagen, wo der Bahnhof ist?|Könnten|Könntest;Könntet;Könnte|Не подскажете, где вокзал?|Could you tell me where the station is?
T|Könnten|Sie|___ Sie das bitte wiederholen?||Не могли бы вы повторить?|Could you repeat that, please?
P|Könnten|wir|___ wir den Termin verschieben?|Könnten|Könntest;Könntet;Könnte|Не могли бы мы перенести встречу?|Could we postpone the appointment?
E|Könnten|Sie|Könnte Sie mich morgen anrufen?|Könnte|Könnten|Не могли бы вы позвонить мне завтра?|Could you call me tomorrow?
P|Könnten|Sie|Frau Klein, ___ Sie mir den Drucker zeigen?|könnten|könntest;könntet;könnte|Госпожа Кляйн, не покажете мне принтер?|Ms Klein, could you show me the printer?
T|Könnten|Sie|___ Sie mir einen Kugelschreiber leihen?||Не могли бы вы одолжить мне ручку?|Could you lend me a pen?
P|Könnten|Sie|___ Sie die Tür aufmachen? Ich habe keine Hand frei.|Könnten|Könntest;Könntet;Könnte|Не могли бы вы открыть дверь? У меня руки заняты.|Could you open the door? My hands are full.
P|Könntest|du|___ du mir das Salz geben?|Könntest|Könnten;Könntet;Könnte|Не мог бы ты дать мне соль?|Could you pass me the salt?
P|Könntest|du|___ du heute einkaufen gehen?|Könntest|Könnten;Könntet;Könnte|Не мог бы ты сегодня сходить за покупками?|Could you go shopping today?
T|Könntest|du|___ du mich vom Bahnhof abholen?||Не мог бы ты встретить меня на вокзале?|Could you pick me up from the station?
E|Könntest|du|Könnten du bitte leiser sein?|Könnten|Könntest|Не мог бы ты потише?|Could you be a bit quieter, please?
P|Könntest|du|___ du mir kurz helfen?|Könntest|Könnten;Könntet;Könnte|Не мог бы ты мне быстро помочь?|Could you give me a quick hand?
T|Könntest|du|___ du mir deine Nummer geben?||Не мог бы ты дать мне свой номер?|Could you give me your number?
P|Könntest|du|Schatz, ___ du den Müll rausbringen?|könntest|könnten;könntet;könnte|Дорогой, не вынесешь мусор?|Darling, could you take the rubbish out?
E|Könntest|du|Könnte du mir das Buch leihen?|Könnte|Könntest|Не мог бы ты одолжить мне книгу?|Could you lend me the book?
T|Könntest|du|___ du das Licht ausmachen?||Не мог бы ты выключить свет?|Could you turn the light off?
P|Könntest|du|___ du morgen etwas früher kommen?|Könntest|Könnten;Könntet;Könnte|Не мог бы ты завтра прийти чуть раньше?|Could you come a bit earlier tomorrow?
P|Könntet|ihr|___ ihr bitte leiser sein?|Könntet|Könnten;Könntest;Könnte|Не могли бы вы быть потише?|Could you be quieter, please?
P|Könntet|ihr|Kinder, ___ ihr den Tisch decken?|könntet|könnten;könntest;könnte|Дети, не накроете на стол?|Children, could you lay the table?
T|Könntet|ihr|___ ihr mir beim Umzug helfen?||Не могли бы вы помочь мне с переездом?|Could you help me with the move?
E|Könntet|ihr|Könnten ihr die Schuhe ausziehen?|Könnten|Könntet|Не могли бы вы снять обувь?|Could you take your shoes off?
P|Könntet|ihr|___ ihr am Samstag auf die Kinder aufpassen?|Könntet|Könnten;Könntest;Könnte|Не могли бы вы в субботу присмотреть за детьми?|Could you look after the children on Saturday?
T|Könntet|ihr|___ ihr das Fenster aufmachen?||Не могли бы вы открыть окно?|Could you open the window?
E|Könntet|ihr|Könntest ihr mich anrufen, wenn ihr da seid?|Könntest|Könntet|Позвоните мне, когда будете на месте?|Could you call me when you get there?
P|Könntet|ihr|___ ihr etwas Brot mitbringen?|Könntet|Könnten;Könntest;Könnte|Не могли бы вы принести хлеба?|Could you bring some bread?
T|Könntet|ihr|___ ihr bitte pünktlich sein?||Не могли бы вы прийти вовремя?|Could you be on time, please?
P|könnte|ich|___ ich bitte ein Glas Wasser haben?|Könnte|Könnten;Könntest;Könntet|Можно мне стакан воды?|Could I have a glass of water, please?
P|könnte|ich|___ ich kurz Ihr Telefon benutzen?|Könnte|Könnten;Könntest;Könntet|Можно мне ненадолго воспользоваться вашим телефоном?|Could I use your phone for a moment?
T|könnte|ich|___ ich morgen früher gehen?||Можно мне завтра уйти пораньше?|Could I leave earlier tomorrow?
E|könnte|ich|Könnten ich mit Frau Weber sprechen?|Könnten|Könnte|Можно мне поговорить с госпожой Вебер?|Could I speak to Ms Weber?
P|könnte|er|___ er bitte zurückrufen?|Könnte|Könnten;Könntest;Könntet|Не мог бы он перезвонить?|Could he call back, please?
T|könnte|ich|Ich ___ dir helfen, wenn du willst.||Я мог бы тебе помочь, если хочешь.|I could help you if you like.
P|könnte|sie (Sg.)|Meine Kollegin ___ den Bericht schreiben.|könnte|könnten;könntest;könntet|Моя коллега могла бы написать отчёт.|My colleague could write the report.
E|könnte|ich|Könntest ich bitte zahlen?|Könntest|Könnte|Можно мне рассчитаться?|Could I pay, please?
P|könnte|ich|___ ich einen Termin bei Dr. Schmidt bekommen?|Könnte|Könnten;Könntest;Könntet|Можно мне записаться к доктору Шмидту?|Could I get an appointment with Dr Schmidt?
O|Ende|Könnten … Infinitiv|Bitte: Fenster schließen|Könnten Sie bitte das Fenster schließen?|Könnten Sie das Fenster bitte schließen?|Просьба: закрыть окно. — Не могли бы вы закрыть окно?|Request: close the window. — Could you close the window, please?
O|Ende|Könntest … Infinitiv|Bitte: mir helfen|Könntest du mir kurz helfen?||Просьба: помочь. — Не мог бы ты мне быстро помочь?|Request: help me. — Could you give me a quick hand?
O|Ende|Könnten … Infinitiv|Bitte: langsamer sprechen|Könnten Sie etwas langsamer sprechen?||Просьба: медленнее. — Не могли бы вы говорить помедленнее?|Request: slower. — Could you speak a bit more slowly?
O|Ende|Könntet … Infinitiv|Bitte an die Kinder: leiser sein|Könntet ihr bitte leiser sein?||Просьба к детям: тише. — Не могли бы вы быть потише?|Request to the children: quieter. — Could you be quieter, please?
O|Ende|Könnte ich … ?|Bitte: zahlen|Könnte ich bitte zahlen?||Просьба: счёт. — Можно мне рассчитаться?|Request: the bill. — Could I pay, please?
T|Ende|Könnten … Infinitiv|Könnten Sie mir bitte die Adresse ___? (schicken)|schicken||Не могли бы вы прислать мне адрес?|Could you send me the address, please?
T|Ende|Könntest … Infinitiv|Könntest du das Paket zur Post ___? (bringen)|bringen||Не мог бы ты отнести посылку на почту?|Could you take the parcel to the post office?
P|Ende|Könnten … Infinitiv|Könnten Sie mir bitte ___?|helfen|helfen Sie;hilfst;geholfen|Не могли бы вы мне помочь?|Could you help me, please?
O|Ende|Könnten … Infinitiv|Bitte: die Datei schicken|Könnten Sie mir die Datei schicken?||Просьба: прислать файл. — Не могли бы вы прислать мне файл?|Request: send the file. — Could you send me the file?
T|Ende|Könnten … Infinitiv|Könnten wir uns morgen ___? (treffen)|treffen||Не могли бы мы встретиться завтра?|Could we meet tomorrow?
O|Ende|Könntest … Infinitiv|Bitte: früher kommen|Könntest du morgen früher kommen?||Просьба: прийти раньше. — Не мог бы ты завтра прийти раньше?|Request: come earlier. — Could you come earlier tomorrow?
"""
TAB = lambda h: table(h, [["ich / er / sie / es", "<b>könnte</b>"], ["du", "<b>könntest</b>"], ["wir / sie / Sie", "<b>könnten</b>"], ["ihr", "<b>könntet</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p>Вежливая просьба: <b>Könnten Sie</b> / <b>Könntest du</b> / <b>Könntet ihr</b> + … + <b>инфинитив в конце</b> (Ende). Это вежливее, чем Können Sie …? "
                "Попросить для себя: <b>Könnte ich</b> …? (Можно мне …?) Форма — как Präteritum от können, но с умлаутом.</p>" + TAB(["Кто", "Форма"]),
                ["К кому просьба? Sie → <b>Könnten</b>, du → <b>Könntest</b>, ihr → <b>Könntet</b>.", "Для себя → <b>Könnte</b> ich …?",
                 "Форма — первым словом (это вопрос), что сделать — инфинитив в конце: Könnten Sie das Fenster <b>schließen</b>?", "bitte обычно ставят после подлежащего: Könnten Sie <b>bitte</b> …"],
                [("Könnten Sie mir bitte helfen?", "Не могли бы вы мне помочь?"), ("Könntest du mir das Salz geben?", "Не мог бы ты дать мне соль?"),
                 ("Könntet ihr leiser sein?", "Не могли бы вы быть потише?"), ("Könnte ich bitte zahlen?", "Можно мне рассчитаться?")],
                ["✗ <b>Könntest</b> Sie …? → ✓ <b>Könnten</b> Sie …?", "✗ <b>Könnten</b> du …? → ✓ <b>Könntest</b> du …?", "✗ <b>Könnten</b> ich …? → ✓ <b>Könnte</b> ich …?", "✗ Könnten Sie helfen mir? → ✓ Könnten Sie mir <b>helfen</b>?"])
    if lang == "de":
        return ("<p>Höfliche Bitte: <b>Könnten Sie</b> / <b>Könntest du</b> / <b>Könntet ihr</b> + … + <b>Infinitiv am Ende</b>. Das ist höflicher als Können Sie …? "
                "Für sich selbst: <b>Könnte ich</b> …? Die Form ist wie das Präteritum von können, aber mit Umlaut.</p>" + TAB(["Person", "Form"]),
                ["Wen bittest du? Sie → <b>Könnten</b>, du → <b>Könntest</b>, ihr → <b>Könntet</b>.", "Für dich selbst → <b>Könnte</b> ich …?",
                 "Die Form steht vorn, der Infinitiv am Ende: Könnten Sie das Fenster <b>schließen</b>?", "bitte steht meist nach dem Subjekt: Könnten Sie <b>bitte</b> …"],
                [("Könnten Sie mir bitte helfen?", ""), ("Könntest du mir das Salz geben?", ""), ("Könntet ihr leiser sein?", ""), ("Könnte ich bitte zahlen?", "")],
                ["✗ <b>Könntest</b> Sie …? → ✓ <b>Könnten</b> Sie …?", "✗ <b>Könnten</b> du …? → ✓ <b>Könntest</b> du …?", "✗ <b>Könnten</b> ich …? → ✓ <b>Könnte</b> ich …?", "✗ Könnten Sie helfen mir? → ✓ Könnten Sie mir <b>helfen</b>?"])
    return ("<p>Polite request: <b>Könnten Sie</b> / <b>Könntest du</b> / <b>Könntet ihr</b> + … + <b>infinitive at the end</b> (Ende). It's more polite than Können Sie …? "
            "For yourself: <b>Könnte ich</b> …? (Could I …?) The form is the past of können plus an umlaut.</p>" + TAB(["Person", "Form"]),
            ["Who are you asking? Sie → <b>Könnten</b>, du → <b>Könntest</b>, ihr → <b>Könntet</b>.", "For yourself → <b>Könnte</b> ich …?",
             "The form comes first, the infinitive at the end: Könnten Sie das Fenster <b>schließen</b>?", "bitte usually goes after the subject: Könnten Sie <b>bitte</b> …"],
            [("Könnten Sie mir bitte helfen?", "Could you help me, please?"), ("Könntest du mir das Salz geben?", "Could you pass me the salt?"),
             ("Könntet ihr leiser sein?", "Could you be quieter?"), ("Könnte ich bitte zahlen?", "Could I pay, please?")],
            ["✗ <b>Könntest</b> Sie …? → ✓ <b>Könnten</b> Sie …?", "✗ <b>Könnten</b> du …? → ✓ <b>Könntest</b> du …?", "✗ <b>Könnten</b> ich …? → ✓ <b>Könnte</b> ich …?", "✗ Könnten Sie helfen mir? → ✓ Könnten Sie mir <b>helfen</b>?"])

RULE = rule(ELS, T, "Könnten Sie mir helfen? · Könntest du …?", {l: B(l) for l in ("ru", "de", "en")})
