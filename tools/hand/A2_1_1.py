# A2.1.1 Partizip II ohne ge-
from _lib import rule, note, table

ELS = {
 "-ieren": note("Глаголы на <b>-ieren</b> → без ge-: studieren → <b>studiert</b>.", "Verben auf <b>-ieren</b> → ohne ge-: studieren → <b>studiert</b>.", "Verbs ending in <b>-ieren</b> → no ge-: studieren → <b>studiert</b>."),
 "be-": note("Неотделяемая приставка <b>be-</b> → без ge-: bezahlen → <b>bezahlt</b>.", "Untrennbares Präfix <b>be-</b> → ohne ge-: bezahlen → <b>bezahlt</b>.", "Inseparable prefix <b>be-</b> → no ge-: bezahlen → <b>bezahlt</b>."),
 "ver-": note("Неотделяемая приставка <b>ver-</b> → без ge-: verlassen → <b>verlassen</b>.", "Untrennbares Präfix <b>ver-</b> → ohne ge-: verlassen → <b>verlassen</b>.", "Inseparable prefix <b>ver-</b> → no ge-: verlassen → <b>verlassen</b>."),
 "er-": note("Приставки <b>er-</b>, ent-, emp-, zer-, ge- → без ge-: erleben → <b>erlebt</b>, entscheiden → <b>entschieden</b>.", "Präfixe <b>er-</b>, ent-, emp-, zer-, ge- → ohne ge-: erleben → <b>erlebt</b>.", "Prefixes <b>er-</b>, ent-, emp-, zer-, ge- → no ge-: erleben → <b>erlebt</b>."),
 "trennbar": note("Отделяемые приставки (ein-, an-, auf- …) — ge- <b>внутри</b>: ein<b>ge</b>kauft. Это не исключение!", "Trennbare Präfixe (ein-, an-, auf- …) — ge- <b>in der Mitte</b>: ein<b>ge</b>kauft.", "Separable prefixes (ein-, an-, auf- …) — ge- goes <b>in the middle</b>: ein<b>ge</b>kauft."),
}
T = """
P|-ieren|studieren|Ich habe Deutsch ___.|studiert|gestudiert;studieren;gestudieren|Я изучал немецкий.|I studied German.
P|-ieren|telefonieren|Wir haben lange ___.|telefoniert|getelefoniert;telefonieren;getelefonieren|Мы долго говорили по телефону.|We talked on the phone for a long time.
T|-ieren|reparieren|Der Mechaniker hat das Auto ___. (reparieren)|repariert||Механик починил машину.|The mechanic repaired the car.
E|-ieren|passieren|Was ist gepassiert?|gepassiert|passiert|Что случилось?|What happened?
P|-ieren|funktionieren|Das Programm hat nicht ___.|funktioniert|gefunktioniert;funktionieren;funktionierte|Программа не сработала.|The program didn't work.
T|-ieren|fotografieren|Im Urlaub haben wir viel ___. (fotografieren)|fotografiert||В отпуске мы много фотографировали.|We took lots of photos on holiday.
P|-ieren|informieren|Hast du dich über den Kurs ___?|informiert|geinformiert;informieren;informierte|Ты узнал подробности о курсе?|Did you find out about the course?
E|-ieren|probieren|Ich habe den Kuchen geprobiert.|geprobiert|probiert|Я попробовал пирог.|I tried the cake.
P|-ieren|organisieren|Wer hat die Party ___?|organisiert|georganisiert;organisieren;organisierte|Кто организовал вечеринку?|Who organised the party?
T|-ieren|diskutieren|Wir haben über das Thema ___. (diskutieren)|diskutiert||Мы обсуждали эту тему.|We discussed the topic.
P|be-|bezahlen|Hast du die Rechnung schon ___?|bezahlt|gebezahlt;bezahlen;bezahlte|Ты уже оплатил счёт?|Have you paid the bill yet?
P|be-|bekommen|Ich habe einen Brief ___.|bekommen|gebekommen;bekommt;gekommen|Я получил письмо.|I got a letter.
T|be-|besuchen|Wir haben unsere Oma ___. (besuchen)|besucht||Мы навестили бабушку.|We visited our grandma.
E|be-|bestellen|Ich habe eine Pizza gebestellt.|gebestellt|bestellt|Я заказал пиццу.|I ordered a pizza.
P|be-|beginnen|Der Kurs hat schon ___.|begonnen|gebeginnt;begint;gebegonnen|Курс уже начался.|The course has already started.
T|be-|bekommen|Hast du meine Nachricht ___? (bekommen)|bekommen||Ты получил моё сообщение?|Did you get my message?
P|be-|beantworten|Er hat alle Fragen ___.|beantwortet|gebeantwortet;beantworten;geantwortet|Он ответил на все вопросы.|He answered all the questions.
E|be-|besuchen|Letztes Jahr haben wir Berlin gebesucht.|gebesucht|besucht|В прошлом году мы побывали в Берлине.|Last year we visited Berlin.
P|be-|bestehen|Sie hat die Prüfung ___!|bestanden|gebestanden;bestehen;gestanden|Она сдала экзамен!|She passed the exam!
T|be-|benutzen|Wer hat mein Handtuch ___? (benutzen)|benutzt||Кто пользовался моим полотенцем?|Who used my towel?
P|ver-|verlassen|Er hat sein Land ___.|verlassen|geverlassen;verlässt;verlasst|Он покинул свою страну.|He left his country.
P|ver-|vergessen|Ich habe meinen Schlüssel ___.|vergessen|gevergessen;vergesst;vergisst|Я забыл ключ.|I've forgotten my key.
T|ver-|verstehen|Hast du alles ___? (verstehen)|verstanden||Ты всё понял?|Did you understand everything?
E|ver-|verkaufen|Wir haben unser Auto geverkauft.|geverkauft|verkauft|Мы продали машину.|We sold our car.
P|ver-|verdienen|Sie hat gut ___.|verdient|geverdient;verdienen;verdiente|Она хорошо зарабатывала.|She earned well.
T|ver-|verlieren|Ich habe mein Portemonnaie ___. (verlieren)|verloren||Я потерял кошелёк.|I've lost my wallet.
P|ver-|verpassen|Wir haben den Bus ___.|verpasst|geverpasst;verpassen;verpasste|Мы опоздали на автобус.|We missed the bus.
E|ver-|vergessen|Hast du die Milch gevergessen?|gevergessen|vergessen|Ты забыл молоко?|Did you forget the milk?
P|ver-|verbringen|Wo habt ihr den Urlaub ___?|verbracht|geverbracht;verbringt;verbringen|Где вы провели отпуск?|Where did you spend your holiday?
T|ver-|versuchen|Ich habe es ___, aber es geht nicht. (versuchen)|versucht||Я пытался, но не получается.|I tried, but it doesn't work.
P|er-|erleben|Ich habe viel ___.|erlebt|geerlebt;erleben;erlebte|Я многое пережил.|I've experienced a lot.
P|er-|erzählen|Sie hat mir alles ___.|erzählt|geerzählt;erzählen;erzählte|Она мне всё рассказала.|She told me everything.
T|er-|erklären|Der Lehrer hat die Regel ___. (erklären)|erklärt||Учитель объяснил правило.|The teacher explained the rule.
E|er-|entscheiden|Hast du dich schon geentschieden?|geentschieden|entschieden|Ты уже решил?|Have you decided yet?
P|er-|empfehlen|Der Arzt hat mir Ruhe ___.|empfohlen|geempfohlen;empfehlt;empfiehlt|Врач посоветовал мне покой.|The doctor recommended rest.
T|er-|erreichen|Wir haben den Zug noch ___. (erreichen)|erreicht||Мы ещё успели на поезд.|We still caught the train.
P|er-|entschuldigen|Hast du dich bei ihr ___?|entschuldigt|geentschuldigt;entschuldigen;entschuldigte|Ты извинился перед ней?|Did you apologise to her?
E|er-|gehören|Das Fahrrad hat mir gegehört.|gegehört|gehört|Велосипед принадлежал мне.|The bike belonged to me.
P|er-|zerstören|Der Sturm hat das Dach ___.|zerstört|gezerstört;zerstören;zerstörte|Буря разрушила крышу.|The storm destroyed the roof.
T|er-|erfahren|Wann hast du das ___? (erfahren)|erfahren||Когда ты это узнал?|When did you find that out?
P|trennbar|einkaufen|Ich habe im Supermarkt ___.|eingekauft|einkauft;geeinkauft;eingekaufen|Я сделал покупки в супермаркете.|I did the shopping at the supermarket.
P|trennbar|anrufen|Hast du deine Mutter ___?|angerufen|anruft;geanrufen;anrufen|Ты позвонил маме?|Did you call your mother?
T|trennbar|aufstehen|Ich bin um sechs ___. (aufstehen)|aufgestanden||Я встал в шесть.|I got up at six.
E|trennbar|abholen|Ich habe dich vom Bahnhof abholt.|abholt|abgeholt|Я встретил тебя на вокзале.|I picked you up from the station.
P|trennbar|ankommen|Wann ist der Zug ___?|angekommen|ankommt;geankommen;ankommen|Когда прибыл поезд?|When did the train arrive?
T|trennbar|fernsehen|Wir haben den ganzen Abend ___. (fernsehen)|ferngesehen||Мы весь вечер смотрели телевизор.|We watched TV all evening.
E|trennbar|aufräumen|Hast du dein Zimmer geaufgeräumt?|geaufgeräumt|aufgeräumt|Ты убрал свою комнату?|Have you tidied your room?
P|trennbar|mitbringen|Was hast du ___?|mitgebracht|mitbracht;gemitbracht;mitgebringt|Что ты принёс?|What did you bring?
O|-ieren|Partizip|Gestern: lange telefonieren|Gestern habe ich lange telefoniert.|Ich habe gestern lange telefoniert.|Вчера: долго говорить по телефону. — Вчера я долго говорил по телефону.|Yesterday: talk on the phone for ages. — Yesterday I talked on the phone for ages.
O|ver-|Partizip|Schlüssel? vergessen!|Ich habe den Schlüssel vergessen.|Den Schlüssel habe ich vergessen.|Ключ? Забыл! — Я забыл ключ.|The key? Forgotten! — I've forgotten the key.
O|be-|Partizip|Rechnung: bezahlen|Ich habe die Rechnung bezahlt.|Die Rechnung habe ich bezahlt.|Счёт: оплатить. — Я оплатил счёт.|The bill: pay. — I've paid the bill.
"""
TAB = lambda h: table(h[:3], [["-ieren", "studieren", "<b>studiert</b>"], ["be-", "bezahlen", "<b>bezahlt</b>"], ["ver-", "verlassen", "<b>verlassen</b>"], ["er- / ent-", "erleben / entscheiden", "<b>erlebt</b> / <b>entschieden</b>"], ["ein- (trennbar)", "einkaufen", "ein<b>ge</b>kauft"]])
def B(lang):
    t = {"ru": ["Признак", "Глагол", "Partizip II"], "de": ["Merkmal", "Verb", "Partizip II"], "en": ["Feature", "Verb", "Partizip II"]}[lang]
    if lang == "ru":
        return ("<p>Partizip II обычно начинается с ge-, но <b>без ge-</b> бывают: глаголы на <b>-ieren</b> (studiert, telefoniert) и глаголы с <b>неотделяемой приставкой</b> "
                "<b>be-</b>, <b>ver-</b>, <b>er-</b>, ent-, emp-, zer-, ge- (bezahlt, verlassen, erlebt, entschieden, gehört). "
                "С отделяемыми приставками (ein-, an-, auf-, ab-, mit- …, тип «trennbar») ge- никуда не девается — оно встаёт <b>внутрь</b>: ein<b>ge</b>kauft.</p>" + TAB(t),
                ["Глагол кончается на -ieren? → без ge-: studiert.", "Начинается с be-, ver-, er-, ent-, emp-, zer-, ge-? → без ge-: bezahlt, vergessen.",
                 "Приставка отделяемая (ich kaufe <b>ein</b>)? → ge- внутрь: ein<b>ge</b>kauft.", "Окончание -t или -en — как у глагола без приставки: (ge)zahlt → bezahlt, (ge)standen → verstanden."],
                [("Ich habe Deutsch studiert.", "Я изучал немецкий."), ("Er hat sein Land verlassen.", "Он покинул свою страну."),
                 ("Ich habe viel erlebt.", "Я многое пережил."), ("Ich habe im Supermarkt eingekauft.", "Я сделал покупки в супермаркете.")],
                ["✗ <b>ge</b>passiert → ✓ passiert", "✗ <b>ge</b>bestellt → ✓ bestellt", "✗ <b>ge</b>vergessen → ✓ vergessen", "✗ <b>ge</b>aufgeräumt / aufräumt → ✓ auf<b>ge</b>räumt"])
    if lang == "de":
        return ("<p>Das Partizip II beginnt meist mit ge-, aber <b>ohne ge-</b> sind: Verben auf <b>-ieren</b> (studiert, telefoniert) und Verben mit <b>untrennbarem Präfix</b> "
                "<b>be-</b>, <b>ver-</b>, <b>er-</b>, ent-, emp-, zer-, ge- (bezahlt, verlassen, erlebt, entschieden, gehört). "
                "Bei trennbaren Präfixen (ein-, an-, auf-, ab-, mit- … — „trennbar“) bleibt ge-, aber in der <b>Mitte</b>: ein<b>ge</b>kauft.</p>" + TAB(t),
                ["Verb auf -ieren? → ohne ge-: studiert.", "Beginnt es mit be-, ver-, er-, ent-, emp-, zer-, ge-? → ohne ge-: bezahlt, vergessen.",
                 "Trennbares Präfix (ich kaufe <b>ein</b>)? → ge- in die Mitte: ein<b>ge</b>kauft.", "Die Endung -t oder -en bleibt wie beim einfachen Verb."],
                [("Ich habe Deutsch studiert.", ""), ("Er hat sein Land verlassen.", ""), ("Ich habe viel erlebt.", ""), ("Ich habe im Supermarkt eingekauft.", "")],
                ["✗ <b>ge</b>passiert → ✓ passiert", "✗ <b>ge</b>bestellt → ✓ bestellt", "✗ <b>ge</b>vergessen → ✓ vergessen", "✗ <b>ge</b>aufgeräumt / aufräumt → ✓ auf<b>ge</b>räumt"])
    return ("<p>The Partizip II usually starts with ge-, but these have <b>no ge-</b>: verbs ending in <b>-ieren</b> (studiert, telefoniert) and verbs with an <b>inseparable prefix</b> "
            "<b>be-</b>, <b>ver-</b>, <b>er-</b>, ent-, emp-, zer-, ge- (bezahlt, verlassen, erlebt, entschieden, gehört). "
            "With separable prefixes (ein-, an-, auf-, ab-, mit- … — \"trennbar\") ge- stays, but goes <b>in the middle</b>: ein<b>ge</b>kauft.</p>" + TAB(t),
            ["Verb ends in -ieren? → no ge-: studiert.", "Starts with be-, ver-, er-, ent-, emp-, zer-, ge-? → no ge-: bezahlt, vergessen.",
             "Separable prefix (ich kaufe <b>ein</b>)? → ge- in the middle: ein<b>ge</b>kauft.", "The -t or -en ending stays as with the plain verb."],
            [("Ich habe Deutsch studiert.", "I studied German."), ("Er hat sein Land verlassen.", "He left his country."),
             ("Ich habe viel erlebt.", "I've experienced a lot."), ("Ich habe im Supermarkt eingekauft.", "I did the shopping at the supermarket.")],
            ["✗ <b>ge</b>passiert → ✓ passiert", "✗ <b>ge</b>bestellt → ✓ bestellt", "✗ <b>ge</b>vergessen → ✓ vergessen", "✗ <b>ge</b>aufgeräumt / aufräumt → ✓ auf<b>ge</b>räumt"])

RULE = rule(ELS, T, "studieren → studiert · verlassen → verlassen", {l: B(l) for l in ("ru", "de", "en")})
