# A1.6.3 man
from _lib import rule, note, table

ELS = {
 "er-Form": note("<b>man</b> = «люди вообще». Глагол — как у er: man <b>isst</b>, man <b>spricht</b>, man <b>arbeitet</b> (er-Form).", "<b>man</b> + Verb in der <b>er-Form</b>: man isst, man spricht.", "<b>man</b> = \"people in general / you\". The verb takes the er form (<b>er-Form</b>): man <b>isst</b>, man <b>spricht</b>."),
 "Modalverb": note("man + <b>Modalverb</b> + Infinitiv: man <b>kann</b> / <b>muss</b> / <b>darf</b> / <b>soll</b> …", "man + <b>Modalverb</b> + Infinitiv: man kann, man muss, man darf.", "man + <b>Modalverb</b> (modal verb) + infinitive: man <b>kann</b> / <b>muss</b> / <b>darf</b> / <b>soll</b> …"),
 "Frage": note("Вопросы: Wie sagt man …? Wo kann man …? Was macht man …? (<b>Frage</b>)", "<b>Frage</b>: Wie sagt man …? Wo kann man …?", "Questions (<b>Frage</b>): Wie sagt man …? Wo kann man …? Was macht man …?"),
 "Mann": note("<b>man</b> (с маленькой, одна n) ≠ der <b>Mann</b> (мужчина).", "<b>man</b> (klein, ein n) ≠ der <b>Mann</b>.", "<b>man</b> (lower case, one n) ≠ der <b>Mann</b> (the man)."),
}
T = """
P|er-Form|man + er-Form|In Deutschland ___ man viel Brot.|isst|essen;esst;isse|В Германии едят много хлеба.|In Germany people eat a lot of bread.
P|er-Form|man + er-Form|In Österreich ___ man Deutsch.|spricht|sprechen;sprecht;sprich|В Австрии говорят по-немецки.|In Austria they speak German.
T|er-Form|man + er-Form|Zum Geburtstag ___ man „Alles Gute!“. (sagen)|sagt||На день рождения говорят «Всего хорошего!».|On birthdays you say "Alles Gute!".
E|er-Form|man + er-Form|In Spanien essen man spät zu Abend.|essen|isst|В Испании поздно ужинают.|In Spain people have dinner late.
P|er-Form|man + er-Form|Am Sonntag ___ man in Deutschland nicht einkaufen.|geht|gehen;geht man;gehst|В воскресенье в Германии не ходят за покупками.|On Sundays people don't go shopping in Germany.
T|er-Form|man + er-Form|Im Sommer ___ man oft Eis. (essen)|isst||Летом часто едят мороженое.|In summer people often eat ice cream.
O|er-Form|man + er-Form|Weihnachten: einen Baum — schmücken — man|Man schmückt einen Baum.||Рождество: ёлка — украшать — люди. — Наряжают ёлку.|Christmas: a tree — decorate — people. — You decorate a tree.
E|er-Form|man + er-Form|Hier trinken man gern Tee.|trinken|trinkt|Здесь любят пить чай.|People here like drinking tea.
P|er-Form|man + er-Form|In der Schweiz ___ man mit Franken.|bezahlt|bezahlen;bezahlst;bezahle|В Швейцарии платят франками.|In Switzerland you pay in francs.
T|er-Form|man + er-Form|In Deutschland ___ man den Müll. (trennen)|trennt||В Германии сортируют мусор.|In Germany people separate their rubbish.
P|er-Form|man + er-Form|Wie ___ man das? — Mit „ie“.|schreibt|schreiben;schreibst;schreib|Как это пишется? — С «ie».|How do you spell that? — With "ie".
O|er-Form|man + er-Form|Silvester: um 12 Uhr — anstoßen — man|Man stößt um 12 Uhr an.|Um 12 Uhr stößt man an.|Новый год: в 12 часов — чокаться — люди. — В 12 часов чокаются.|New Year's Eve: at 12 o'clock — clink glasses — people. — You clink glasses at midnight.
P|er-Form|man + er-Form|Bei Rot ___ man stehen.|bleibt|bleiben;bleibst;bleib|На красный стоят.|You stop at a red light.
P|Modalverb|man kann|Hier ___ man gut essen.|kann|können;kannst;könnt|Здесь можно хорошо поесть.|You can eat well here.
P|Modalverb|man muss|In Deutschland ___ man Steuern zahlen.|muss|müssen;musst;müsst|В Германии нужно платить налоги.|In Germany you have to pay taxes.
T|Modalverb|man darf|Hier ___ man nicht rauchen. (dürfen)|darf||Здесь нельзя курить.|You can't smoke here.
E|Modalverb|man kann|Im Park können man grillen.|können|kann|В парке можно жарить на гриле.|You can barbecue in the park.
P|Modalverb|man soll|Man ___ viel Wasser trinken.|soll|sollen;sollst;sollt|Нужно пить много воды.|You should drink lots of water.
T|Modalverb|man muss|Im Bus ___ man eine Fahrkarte haben. (müssen)|muss||В автобусе нужно иметь билет.|You have to have a ticket on the bus.
O|Modalverb|man darf|man — hier — nicht — parken — dürfen|Man darf hier nicht parken.|Hier darf man nicht parken.|Люди — здесь — не — парковаться — можно. — Здесь нельзя парковаться.|One — here — not — park — be allowed. — You're not allowed to park here.
E|Modalverb|man muss|Man musst den Pass mitbringen.|musst|muss|Нужно взять с собой паспорт.|You have to bring your passport.
P|Modalverb|man kann|In Lüneburg ___ man gut Rad fahren.|kann|können;kannst;könnt|В Люнебурге хорошо ездить на велосипеде.|You can cycle well in Lüneburg.
T|Modalverb|man darf|Mit 16 ___ man in Deutschland Bier trinken. (dürfen)|darf||В Германии с 16 лет можно пить пиво.|In Germany you can drink beer at 16.
O|Modalverb|man kann|man — hier — Fahrkarten — kaufen — können|Man kann hier Fahrkarten kaufen.|Hier kann man Fahrkarten kaufen.|Люди — здесь — билеты — покупать — можно. — Здесь можно купить билеты.|One — here — tickets — buy — can. — You can buy tickets here.
P|Modalverb|man soll|Vor dem Essen ___ man die Hände waschen.|soll|sollen;sollst;sollt|Перед едой нужно мыть руки.|You should wash your hands before eating.
P|Modalverb|man + Infinitiv|Hier kann man gut ___.|schwimmen|schwimmt;schwimme;geschwommen|Здесь хорошо плавать.|You can swim well here.
P|Frage|Wie sagt man …?|Wie ___ man „thank you“ auf Deutsch?|sagt|sagen;sagst;sag|Как сказать «thank you» по-немецки?|How do you say "thank you" in German?
P|Frage|Wo kann man …?|Wo ___ man hier Brot kaufen?|kann|können;kannst;könnt|Где здесь можно купить хлеб?|Where can you buy bread around here?
T|Frage|Wie schreibt man …?|Wie ___ man das Wort? (schreiben)|schreibt||Как пишется это слово?|How do you spell the word?
E|Frage|Was macht man …?|Was machen man am Wochenende in Lüneburg?|machen|macht|Чем можно заняться на выходных в Люнебурге?|What do people do at the weekend in Lüneburg?
O|Frage|Wie sagt man …?|Frage: „Brot“ — auf Russisch — wie|Wie sagt man „Brot“ auf Russisch?|Wie sagt man auf Russisch „Brot“?|Вопрос: «Brot» — по-русски — как. — Как сказать «Brot» по-русски?|Question: "Brot" — in Russian — how. — How do you say "Brot" in Russian?
P|Frage|Wo kann man …?|Wo kann man hier ___?|parken|parkt;parke;geparkt|Где здесь можно припарковаться?|Where can you park around here?
T|Frage|Was macht man …?|Was ___ man bei Fieber? (machen)|macht||Что делают при температуре?|What do you do when you have a temperature?
O|Frage|Wo kann man …?|Frage: Geld — wechseln — wo — können|Wo kann man Geld wechseln?||Вопрос: деньги — обменять — где — можно. — Где можно обменять деньги?|Question: money — change — where — can. — Where can you change money?
E|Frage|Wie sagt man …?|Wie sagst man „Guten Appetit“ auf Englisch?|sagst|sagt|Как сказать «Guten Appetit» по-английски?|How do you say "Guten Appetit" in English?
P|Frage|Wie spricht man …?|Wie ___ man das aus?|spricht|sprechen;sprichst;sprecht|Как это произносится?|How do you pronounce that?
T|Frage|Darf man …?|___ man hier fotografieren? (dürfen)|Darf||Здесь можно фотографировать?|Are you allowed to take photos here?
O|Frage|Was isst man …?|Frage: in Polen — Weihnachten — was — essen|Was isst man in Polen an Weihnachten?|Was isst man an Weihnachten in Polen?|Вопрос: в Польше — Рождество — что — есть. — Что едят в Польше на Рождество?|Question: in Poland — Christmas — what — eat. — What do people eat in Poland at Christmas?
P|Frage|Wie kommt man …?|Wie ___ man zum Bahnhof?|kommt|kommen;kommst;komm|Как добраться до вокзала?|How do you get to the station?
P|Mann|man ≠ Mann|In Deutschland trinkt ___ viel Kaffee.|man|Mann;men;Man|В Германии пьют много кофе.|People in Germany drink a lot of coffee.
P|Mann|man ≠ Mann|Der ___ dort ist mein Lehrer.|Mann|man;Men;Man|Тот мужчина — мой учитель.|That man over there is my teacher.
T|Mann|man ≠ Mann|Hier darf ___ nicht schwimmen. (man / Mann?)|man||Здесь нельзя плавать.|You're not allowed to swim here.
E|Mann|man ≠ Mann|Im Kino darf Mann nicht telefonieren.|Mann|man|В кинотеатре нельзя говорить по телефону.|You're not allowed to make phone calls in the cinema.
P|Mann|man ≠ Mann|Mein ___ arbeitet bei der Post.|Mann|man;men;Man|Мой муж работает на почте.|My husband works at the post office.
T|Mann|man ≠ Mann|Wie sagt ___ das auf Deutsch? (man / Mann?)|man||Как это сказать по-немецки?|How do you say that in German?
E|Mann|man ≠ Mann|Der man mit dem Hut ist mein Opa.|man|Mann|Мужчина в шляпе — мой дедушка.|The man with the hat is my grandad.
O|Mann|man ≠ Mann|Regel: hier — nicht — essen|Hier isst man nicht.|Man isst hier nicht.|Правило: здесь — не — есть. — Здесь не едят.|Rule: here — not — eat. — You don't eat here.
P|Mann|man ≠ Mann|Am Abend sieht ___ hier viele Sterne.|man|Mann;men;Man|Вечером здесь видно много звёзд.|In the evening you can see lots of stars here.
T|Mann|man ≠ Mann|Ein ___ fragt nach dem Weg. (man / Mann?)|Mann||Мужчина спрашивает дорогу.|A man is asking for directions.
E|Mann|man ≠ Mann|Was macht Mann in Hamburg am Sonntag?|Mann|man|Чем заняться в Гамбурге в воскресенье?|What do people do in Hamburg on Sundays?
"""
TAB = lambda h: table(h[:2], [["man + er-Form", "In Deutschland <b>isst man</b> viel Brot."], ["man + Modalverb", "Hier <b>darf man</b> nicht rauchen."], ["Frage", "Wie <b>sagt man</b> das auf Deutsch?"], ["man ≠ Mann", "<b>man</b> = люди / Leute / people · der <b>Mann</b> = мужчина / man"]])
def B(lang):
    t = {"ru": ["Что", "Пример"], "de": ["Was", "Beispiel"], "en": ["What", "Example"]}[lang]
    if lang == "ru":
        return ("<p><b>man</b> — «люди вообще», «все», безличное: В Германии <i>едят</i> много хлеба = In Deutschland <b>isst man</b> viel Brot. "
                "Глагол стоит в форме <b>er</b> (er-Form): man isst, man spricht, man kann. Пишется с маленькой буквы и с одной n — не путать с der <b>Mann</b> (мужчина).</p>" + TAB(t),
                ["По-русски «едят, говорят, можно, нельзя» → <b>man</b>.", "Глагол как с er: man <b>isst</b>, man <b>muss</b>.", "Частые вопросы: Wie sagt man …? Wo kann man …?", "man ≠ Mann."],
                [("In Deutschland isst man viel Brot.", "В Германии едят много хлеба."), ("Hier darf man nicht rauchen.", "Здесь нельзя курить."), ("Wie sagt man das auf Deutsch?", "Как это сказать по-немецки?"), ("Wo kann man hier parken?", "Где здесь можно припарковаться?")],
                ["✗ man <b>essen</b> → ✓ man <b>isst</b>", "✗ man <b>können</b> → ✓ man <b>kann</b>", "✗ darf <b>Mann</b> nicht → ✓ darf <b>man</b> nicht", "✗ Der <b>man</b> mit dem Hut → ✓ Der <b>Mann</b> …"])
    if lang == "de":
        return ("<p><b>man</b> = alle Leute, allgemein. Verb in der <b>er-Form</b>: man isst, man spricht, man kann. Klein und mit einem n — nicht der <b>Mann</b>.</p>" + TAB(t),
                ["Allgemein → <b>man</b>.", "er-Form: man <b>isst</b>, man <b>muss</b>.", "Wie sagt man …? Wo kann man …?", "man ≠ Mann."],
                [("In Deutschland isst man viel Brot.", ""), ("Hier darf man nicht rauchen.", ""), ("Wie sagt man das auf Deutsch?", ""), ("Wo kann man hier parken?", "")],
                ["✗ man <b>essen</b> → ✓ man <b>isst</b>", "✗ man <b>können</b> → ✓ man <b>kann</b>", "✗ darf <b>Mann</b> nicht → ✓ darf <b>man</b> nicht", "✗ Der <b>man</b> mit dem Hut → ✓ Der <b>Mann</b> …"])
    return ("<p><b>man</b> = \"people in general\", \"you\", \"one\": In Deutschland <b>isst man</b> viel Brot = In Germany people eat a lot of bread. "
            "The verb takes the <b>er</b> form (er-Form): man isst, man spricht, man kann. It's written lower case with one n — not der <b>Mann</b> (the man).</p>" + TAB(t),
            ["\"People / you (in general)\" → <b>man</b>.", "The verb as with er: man <b>isst</b>, man <b>muss</b>.", "Common questions: Wie sagt man …? Wo kann man …?", "man ≠ Mann."],
            [("In Deutschland isst man viel Brot.", "In Germany people eat a lot of bread."), ("Hier darf man nicht rauchen.", "You can't smoke here."), ("Wie sagt man das auf Deutsch?", "How do you say that in German?"), ("Wo kann man hier parken?", "Where can you park around here?")],
            ["✗ man <b>essen</b> → ✓ man <b>isst</b>", "✗ man <b>können</b> → ✓ man <b>kann</b>", "✗ darf <b>Mann</b> nicht → ✓ darf <b>man</b> nicht", "✗ Der <b>man</b> mit dem Hut → ✓ Der <b>Mann</b> …"])

RULE = rule(ELS, T, "In Deutschland isst man …", {l: B(l) for l in ("ru", "de", "en")})
