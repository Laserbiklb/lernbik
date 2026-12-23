# A2.10.1 Indirekte Fragen mit ob
from _lib import Bank, table, sections

def body(lang):
    tab = table({"ru": ["Вопрос", "", "Косвенный вопрос"], "de": ["Frage", "", "Indirekte Frage"], "en": ["Question", "", "Indirect question"]}[lang], [["Ist die Stelle noch frei?", "→", "Wissen Sie, <b>ob</b> die Stelle noch frei <b>ist</b>?"],
                               ["Wann beginnt der Kurs?", "→", "Wissen Sie, <b>wann</b> der Kurs <b>beginnt</b>?"],
                               ["Kann ich morgen anfangen?", "→", "Ich möchte wissen, <b>ob</b> ich morgen anfangen <b>kann</b>."]])
    if lang == "ru":
        rule = ("<p>Косвенный вопрос — это вопрос внутри другого предложения, после <i>Wissen Sie, … / Können Sie mir sagen, … / Ich möchte wissen, … / Ich weiß nicht, …</i>. "
                "Если исходный вопрос — <b>да/нет</b> (без вопросительного слова), начинаем с <b>ob</b> («ли»). "
                "Если в вопросе есть <b>W-Wort</b> (wann, wo, wie, was, warum …), оно и остаётся, ob не нужен. "
                "В обоих случаях изменяемый глагол уходит <b>в конец</b> (Ende).</p>" + tab)
        simple = ["Ответ на вопрос — «да» или «нет»? → <b>ob</b>: Ist die Stelle frei? → …, <b>ob</b> die Stelle frei ist.",
                  "В вопросе есть wann / wo / wie / was …? → оставляем это <b>W-Wort</b>: …, <b>wann</b> der Kurs beginnt.",
                  "Глагол — <b>в конец</b>: …, ob die Stelle frei <b>ist</b>. С модальным: …, ob ich morgen anfangen <b>kann</b>.",
                  "Перед ob — запятая."]
        ex = [("Können Sie mir sagen, ob die Stelle noch frei ist?", "Не подскажете, свободна ли ещё вакансия?"),
              ("Ich weiß nicht, ob ich die Stelle bekomme.", "Я не знаю, получу ли я это место."),
              ("Ich möchte wissen, wann das Gespräch beginnt.", "Я хотел бы узнать, когда начинается собеседование."),
              ("Weißt du, ob er schon angerufen hat?", "Ты не знаешь, звонил ли он уже?")]
        mist = ["✗ Wissen Sie, <b>dass</b> die Stelle frei ist? → ✓ <b>ob</b> (это вопрос «да/нет»)",
                "✗ Wissen Sie, ob <b>ist</b> die Stelle frei? → ✓ ob die Stelle frei <b>ist</b> (глагол в конец)",
                "✗ Wissen Sie, <b>ob wann</b> der Kurs beginnt? → ✓ <b>wann</b> (W-Wort заменяет ob)",
                "✗ <b>wenn</b> вместо ob: «если» ≠ «ли»."]
    elif lang == "de":
        rule = ("<p>Eine indirekte Frage steht in einem anderen Satz, nach <i>Wissen Sie, … / Können Sie mir sagen, … / Ich möchte wissen, … / Ich weiß nicht, …</i>. "
                "War die Frage eine <b>Ja/Nein-Frage</b> (ohne Fragewort), beginnt sie mit <b>ob</b>. "
                "Hat die Frage ein <b>W-Wort</b> (wann, wo, wie, was, warum …), bleibt es, ob braucht man nicht. "
                "In beiden Fällen steht das konjugierte Verb am <b>Ende</b>.</p>" + tab)
        simple = ["Antwortet man mit ja oder nein? → <b>ob</b>: Ist die Stelle frei? → …, <b>ob</b> die Stelle frei ist.",
                  "Hat die Frage wann / wo / wie / was …? → das <b>W-Wort</b> bleibt: …, <b>wann</b> der Kurs beginnt.",
                  "Das Verb ans <b>Ende</b>: …, ob die Stelle frei <b>ist</b>. Mit Modalverb: …, ob ich morgen anfangen <b>kann</b>.",
                  "Vor ob steht ein Komma."]
        ex = [("Können Sie mir sagen, ob die Stelle noch frei ist?", ""), ("Ich weiß nicht, ob ich die Stelle bekomme.", ""),
              ("Ich möchte wissen, wann das Gespräch beginnt.", ""), ("Weißt du, ob er schon angerufen hat?", "")]
        mist = ["✗ Wissen Sie, <b>dass</b> die Stelle frei ist? → ✓ <b>ob</b> (eine Ja/Nein-Frage)",
                "✗ Wissen Sie, ob <b>ist</b> die Stelle frei? → ✓ ob die Stelle frei <b>ist</b> (Verb ans Ende)",
                "✗ Wissen Sie, <b>ob wann</b> der Kurs beginnt? → ✓ <b>wann</b> (das W-Wort ersetzt ob)",
                "✗ <b>wenn</b> statt ob: wenn = falls, ob = Ja oder Nein."]
    else:
        rule = ("<p>An indirect question sits inside another sentence, after <i>Wissen Sie, … / Können Sie mir sagen, … / Ich möchte wissen, … / Ich weiß nicht, …</i>. "
                "If the question was a <b>yes/no question</b> (no question word), it starts with <b>ob</b> (\"whether\"). "
                "If it has a <b>W-Wort</b> (wann, wo, wie, was, warum …), that word stays and ob is not needed. "
                "Either way, the conjugated verb goes to the <b>end</b> (Ende).</p>" + tab)
        simple = ["Is the answer yes or no? → <b>ob</b>: Ist die Stelle frei? → …, <b>ob</b> die Stelle frei ist.",
                  "Does the question have wann / wo / wie / was …? → keep that <b>W-Wort</b>: …, <b>wann</b> der Kurs beginnt.",
                  "Verb to the <b>end</b>: …, ob die Stelle frei <b>ist</b>. With a modal: …, ob ich morgen anfangen <b>kann</b>.",
                  "Put a comma before ob."]
        ex = [("Können Sie mir sagen, ob die Stelle noch frei ist?", "Could you tell me whether the job is still available?"),
              ("Ich weiß nicht, ob ich die Stelle bekomme.", "I don't know whether I'll get the job."),
              ("Ich möchte wissen, wann das Gespräch beginnt.", "I'd like to know when the interview starts."),
              ("Weißt du, ob er schon angerufen hat?", "Do you know whether he has called yet?")]
        mist = ["✗ Wissen Sie, <b>dass</b> die Stelle frei ist? → ✓ <b>ob</b> (a yes/no question)",
                "✗ Wissen Sie, ob <b>ist</b> die Stelle frei? → ✓ ob die Stelle frei <b>ist</b> (verb to the end)",
                "✗ Wissen Sie, <b>ob wann</b> der Kurs beginnt? → ✓ <b>wann</b> (the W-word replaces ob)",
                "✗ <b>wenn</b> instead of ob: wenn = if/when, ob = whether."]
    return sections(lang, rule, simple, ex, mist)

ELS = {
    "ob": {"ru": "Вопрос «да/нет» → <b>ob</b> (не dass, не wenn).", "de": "Ja/Nein-Frage → <b>ob</b> (nicht dass, nicht wenn).", "en": "Yes/no question → <b>ob</b> (not dass, not wenn)."},
    "W-Wort": {"ru": "В вопросе есть вопросительное слово → оно остаётся, <b>ob не нужен</b>.", "de": "Die Frage hat ein Fragewort → es bleibt, <b>kein ob</b>.", "en": "The question has a question word → it stays, <b>no ob</b>."},
    "Ende": {"ru": "В косвенном вопросе изменяемый глагол — <b>в конце</b>.", "de": "In der indirekten Frage steht das konjugierte Verb <b>am Ende</b>.", "en": "In an indirect question the conjugated verb goes <b>at the end</b>."},
}
CONJ = ["dass", "wenn", "weil"]
b = Bank()
# ob
b.pick("ob", "Ist die Stelle noch frei?", "Können Sie mir sagen, ___ die Stelle noch frei ist?", "ob", CONJ, "Не подскажете, свободна ли ещё вакансия?", "Could you tell me whether the job is still available?")
b.pick("ob", "Bekomme ich die Stelle?", "Ich weiß nicht, ___ ich die Stelle bekomme.", "ob", CONJ, "Я не знаю, получу ли я это место.", "I don't know whether I'll get the job.")
b.typ("ob", "Brauche ich einen Lebenslauf?", "Ich möchte wissen, ___ ich einen Lebenslauf brauche.", "ob", "Я хотел бы узнать, нужно ли мне резюме.", "I'd like to know whether I need a CV.")
b.err("ob", "Gibt es Schichtarbeit?", "Wissen Sie, wenn es in der Firma Schichtarbeit gibt?", "wenn", "ob", "Вы не знаете, есть ли на фирме сменная работа?", "Do you know whether the company has shift work?")
b.pick("ob", "Muss ich am Wochenende arbeiten?", "Darf ich fragen, ___ ich am Wochenende arbeiten muss?", "ob", CONJ, "Можно спросить, придётся ли мне работать в выходные?", "May I ask whether I have to work at weekends?")
b.typ("ob", "Kann ich in Teilzeit arbeiten?", "Können Sie mir sagen, ___ ich in Teilzeit arbeiten kann?", "ob", "Не подскажете, можно ли работать неполный день?", "Could you tell me whether I can work part-time?")
b.err("ob", "Hat er Berufserfahrung?", "Ich weiß nicht, wenn er Berufserfahrung hat.", "wenn", "ob", "Я не знаю, есть ли у него опыт работы.", "I don't know whether he has work experience.")
b.pick("ob", "Ist das Praktikum bezahlt?", "Weißt du, ___ das Praktikum bezahlt ist?", "ob", ["was", "wenn", "weil"], "Ты не знаешь, оплачивается ли практика?", "Do you know whether the internship is paid?")
b.typ("ob", "Gibt es Überstunden?", "Ich frage mich, ___ es viele Überstunden gibt.", "ob", "Мне интересно, много ли сверхурочных.", "I wonder whether there's a lot of overtime.")
b.pick("ob", "Ist der Arbeitsvertrag unbefristet?", "Sie fragt, ___ der Arbeitsvertrag unbefristet ist.", "ob", CONJ, "Она спрашивает, бессрочный ли трудовой договор.", "She's asking whether the employment contract is permanent.")
b.err("ob", "Kommt sie mit?", "Ich weiß noch nicht, dass sie mitkommt.", "dass", "ob", "Я ещё не знаю, пойдёт ли она с нами.", "I don't know yet whether she's coming along.")
b.pick("ob", "Gefällt dir die neue Stelle?", "Ich möchte gern wissen, ___ dir die neue Stelle gefällt.", "ob", CONJ, "Мне хотелось бы знать, нравится ли тебе новая работа.", "I'd like to know whether you like the new job.")
b.typ("ob", "Hat die Firma eine Kantine?", "Wissen Sie, ___ die Firma eine Kantine hat?", "ob", "Вы не знаете, есть ли в фирме столовая?", "Do you know whether the company has a canteen?")
b.pick("ob", "Bist du teamfähig?", "Der Chef fragt, ___ ich teamfähig bin.", "ob", CONJ, "Начальник спрашивает, умею ли я работать в команде.", "The boss is asking whether I'm a team player.")
# W-Wort
b.pick("W-Wort", "Wann beginnt das Gespräch?", "Können Sie mir sagen, ___ das Vorstellungsgespräch beginnt? — Um zehn Uhr.", "wann", ["ob", "dass", "wenn"], "Не подскажете, когда начинается собеседование? — В десять часов.", "Could you tell me when the job interview starts? — At ten o'clock.")
b.pick("W-Wort", "Wie viel verdient man?", "Ich möchte wissen, ___ man in dieser Stelle verdient.", "wie viel", ["ob", "dass", "was viel"], "Я хотел бы узнать, сколько платят на этой должности.", "I'd like to know how much you earn in this job.")
b.typ("W-Wort", "Wo ist das Personalbüro?", "Wissen Sie, ___ das Personalbüro ist?", "wo", "Вы не знаете, где отдел кадров?", "Do you know where the HR office is?")
b.pick("W-Wort", "Was macht eine Aushilfe?", "Kannst du mir erklären, ___ eine Aushilfe macht?", "was", ["ob", "dass", "wie"], "Можешь объяснить, чем занимается подсобный работник?", "Can you explain what a temp does?")
b.typ("W-Wort", "Warum hast du gekündigt?", "Ich verstehe nicht, ___ du gekündigt hast.", "warum", "Я не понимаю, почему ты уволился.", "I don't understand why you quit.", alt=["wieso", "weshalb"])
b.pick("W-Wort", "Wie lange dauert die Ausbildung?", "Wissen Sie, ___ die Ausbildung dauert?", "wie lange", ["ob", "dass", "wann lange"], "Вы не знаете, сколько длится обучение?", "Do you know how long the training lasts?")
b.pick("W-Wort", "Wer ist für die Bewerbungen zuständig?", "Können Sie mir sagen, ___ für die Bewerbungen zuständig ist?", "wer", ["ob", "wen", "dass"], "Не подскажете, кто отвечает за заявления?", "Could you tell me who is responsible for applications?")
b.typ("W-Wort", "Wann bekomme ich eine Antwort?", "Ich möchte wissen, ___ ich eine Antwort bekomme: diese Woche oder nächste Woche?", "wann", "Я хотел бы знать, когда получу ответ: на этой неделе или на следующей?", "I'd like to know when I'll get an answer: this week or next week?")
b.pick("W-Wort", "Welche Unterlagen brauche ich?", "Wissen Sie, ___ Unterlagen ich brauche?", "welche", ["ob", "was", "dass"], "Вы не знаете, какие документы мне нужны?", "Do you know which documents I need?")
b.pick("W-Wort", "Wo ist das Büro?", "Weißt du, ___ das Büro ist? — Im dritten Stock.", "wo", ["ob", "wann", "dass"], "Ты не знаешь, где офис? — На четвёртом этаже.", "Do you know where the office is? — On the third floor.")
b.pick("ob", "Hat die Firma noch Stellen?", "Ich frage, ___ die Firma noch Stellen hat. — Ja, sie hat noch zwei.", "ob", ["wie viele", "dass", "wann"], "Я спрашиваю, есть ли у фирмы ещё вакансии. — Да, ещё две.", "I'm asking whether the company still has jobs. — Yes, it still has two.")
# Ende
b.typ("Ende", "Ist die Stelle frei?", "Wissen Sie, ob die Stelle noch frei ___?", "ist", "Вы не знаете, свободна ли ещё вакансия?", "Do you know whether the job is still available?")
b.typ("Ende", "Kann ich morgen anfangen?", "Ich möchte wissen, ob ich morgen anfangen ___.", "kann", "Я хотел бы узнать, могу ли я начать завтра.", "I'd like to know whether I can start tomorrow.")
b.typ("Ende", "Hat er schon angerufen?", "Weißt du, ob er schon angerufen ___?", "hat", "Ты не знаешь, звонил ли он уже?", "Do you know whether he has called yet?")
b.order("Ende", "Ist die Bezahlung gut?", "Ist die Bezahlung gut?", "Ich weiß nicht, ob die Bezahlung gut ist.", "Хорошая ли оплата? — Я не знаю, хорошая ли оплата.", "Is the pay good? — I don't know whether the pay is good.")
b.order("Ende", "Muss ich Überstunden machen?", "Muss ich Überstunden machen?", "Darf ich fragen, ob ich Überstunden machen muss?", "Мне нужно работать сверхурочно? — Можно спросить, нужно ли мне работать сверхурочно?", "Do I have to work overtime? — May I ask whether I have to work overtime?")
b.order("Ende", "Wann beginnt der Kurs?", "Wann beginnt der Kurs?", "Wissen Sie, wann der Kurs beginnt?", "Когда начинается курс? — Вы не знаете, когда начинается курс?", "When does the course start? — Do you know when the course starts?")
b.order("Ende", "Habe ich die Stelle bekommen?", "Habe ich die Stelle bekommen?", "Ich frage mich, ob ich die Stelle bekommen habe.", "Получил ли я место? — Мне интересно, получил ли я место.", "Did I get the job? — I wonder whether I got the job.")
b.typ("Ende", "Arbeitet sie gern im Team?", "Der Chef möchte wissen, ob sie gern im Team ___.", "arbeitet", "Начальник хочет знать, любит ли она работать в команде.", "The boss wants to know whether she likes working in a team.")
b.order("Ende", "Wo wohnt Herr Klein?", "Wo wohnt Herr Klein?", "Weißt du, wo Herr Klein wohnt?", "Где живёт господин Кляйн? — Ты не знаешь, где живёт господин Кляйн?", "Where does Mr Klein live? — Do you know where Mr Klein lives?")
b.typ("Ende", "Darf ich hier rauchen?", "Können Sie mir sagen, ob ich hier rauchen ___?", "darf", "Не подскажете, можно ли здесь курить?", "Could you tell me whether I'm allowed to smoke here?")
b.order("Ende", "Ist das Gehalt fest?", "Ist das Gehalt fest?", "Ich möchte wissen, ob das Gehalt fest ist.", "Зарплата фиксированная? — Я хотел бы знать, фиксированная ли зарплата.", "Is the salary fixed? — I'd like to know whether the salary is fixed.")
b.typ("Ende", "Spricht er Englisch?", "Weißt du, ob er gut Englisch ___?", "spricht", "Ты не знаешь, хорошо ли он говорит по-английски?", "Do you know whether he speaks good English?")
b.order("Ende", "Hat die Firma eine Kantine?", "Hat die Firma eine Kantine?", "Wissen Sie, ob die Firma eine Kantine hat?", "Есть ли в фирме столовая? — Вы не знаете, есть ли в фирме столовая?", "Does the company have a canteen? — Do you know whether the company has a canteen?")

# more
b.pick("ob", "Hat der Laden am Samstag geöffnet?", "Der Kunde fragt, ___ der Laden am Samstag geöffnet hat.", "ob", CONJ, "Покупатель спрашивает, открыт ли магазин в субботу.", "The customer is asking whether the shop is open on Saturday.")
b.typ("ob", "Schaffe ich das?", "Ich bin nicht sicher, ___ ich das schaffe.", "ob", "Я не уверен, справлюсь ли я.", "I'm not sure whether I'll manage it.")
b.err("ob", "Hast du morgen Zeit?", "Weißt du schon, wann du morgen Zeit hast? — Ja, ich habe Zeit.", "wann", "ob", "Ты уже знаешь, будет ли у тебя завтра время? — Да, будет.", "Do you know yet whether you'll have time tomorrow? — Yes, I will.")
b.pick("ob", "Dürfen wir hier parken?", "Frag doch mal, ___ wir hier parken dürfen.", "ob", CONJ, "Спроси-ка, можно ли нам здесь парковаться.", "Why don't you ask whether we're allowed to park here.")
b.typ("W-Wort", "Wie spät ist es?", "Wissen Sie, ___ spät es ist? — Kurz nach drei.", "wie", "Вы не знаете, который час? — Начало четвёртого.", "Do you know what time it is? — Just after three.")
b.err("W-Wort", "Wann fährt der Zug ab?", "Können Sie mir sagen, ob der Zug abfährt? — Um 14:10 Uhr.", "ob", "wann", "Не подскажете, когда отправляется поезд? — В 14:10.", "Could you tell me when the train leaves? — At 14:10.")
b.pick("W-Wort", "Wann ist der Termin?", "Ich habe vergessen, ___ der Termin ist. — Am Dienstag.", "wann", ["ob", "dass", "wenn"], "Я забыл, когда встреча. — Во вторник.", "I've forgotten when the appointment is. — On Tuesday.")
b.err("W-Wort", "Wo wohnt er?", "Weißt du, ob er wohnt? — In Lüneburg.", "ob", "wo", "Ты не знаешь, где он живёт? — В Люнебурге.", "Do you know where he lives? — In Lüneburg.")
b.pick("W-Wort", "Was essen wir heute?", "Er fragt, ___ wir heute essen. — Pizza!", "was", ["ob", "dass", "wie"], "Он спрашивает, что мы сегодня едим. — Пиццу!", "He's asking what we're eating today. — Pizza!")
b.order("Ende", "Kommt der Bus pünktlich?", "Kommt der Bus pünktlich?", "Ich weiß nicht, ob der Bus pünktlich kommt.", "Придёт ли автобус вовремя? — Я не знаю, придёт ли он вовремя.", "Will the bus be on time? — I don't know whether the bus will be on time.")
b.typ("Ende", "Wann fängt die Schicht an?", "Weißt du, wann die Schicht ___? (anfangen)", "anfängt", "Ты не знаешь, когда начинается смена?", "Do you know when the shift starts?")
b.order("Ende", "Wie viel kostet das Ticket?", "Wie viel kostet das Ticket?", "Wissen Sie, wie viel das Ticket kostet?", "Сколько стоит билет? — Вы не знаете, сколько стоит билет?", "How much is the ticket? — Do you know how much the ticket is?")
b.typ("Ende", "Kann ich morgen kommen?", "Ich weiß nicht, ob ich morgen kommen ___. (können)", "kann", "Я не знаю, смогу ли я прийти завтра.", "I don't know whether I can come tomorrow.")
b.order("Ende", "Fährt der Zug nach Hamburg?", "Fährt der Zug nach Hamburg?", "Wissen Sie, ob der Zug nach Hamburg fährt?", "Этот поезд едет в Гамбург? — Вы не знаете, едет ли поезд в Гамбург?", "Does the train go to Hamburg? — Do you know whether the train goes to Hamburg?")
b.typ("Ende", "Wann kommt sie zurück?", "Weißt du, wann sie aus dem Urlaub ___? (zurückkommen)", "zurückkommt", "Ты не знаешь, когда она вернётся из отпуска?", "Do you know when she's coming back from holiday?")

RULE = {"b": {l: body(l) for l in ("ru", "de", "en")}, "ex": "Ich möchte wissen, ob die Stelle frei ist.", "els": ELS, "tasks": b.tasks}
