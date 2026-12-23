# A1.9.2 Modalverb dürfen
from _lib import rule, note, table

ELS = {
 "darf": note("Формы: ich / er / sie / man <b>darf</b>, du <b>darfst</b>, wir / sie / Sie <b>dürfen</b>, ihr <b>dürft</b>. У ich и er нет -t!", "ich / er / man <b>darf</b>, du darfst, wir dürfen, ihr dürft.", "Forms: ich / er / sie / man <b>darf</b>, du <b>darfst</b>, wir / sie / Sie <b>dürfen</b>, ihr <b>dürft</b>. No -t for ich and er!"),
 "Infinitiv": note("dürfen на 2-м месте, второй глагол — <b>Infinitiv</b> в конце: Hier darf man nicht <b>parken</b>.", "dürfen auf Position 2, <b>Infinitiv</b> am Ende.", "dürfen in position 2, the second verb (<b>Infinitiv</b>) at the end: Hier darf man nicht <b>parken</b>."),
 "nicht": note("Запрет → <b>nicht</b> dürfen / kein … dürfen: Hier darf man <b>nicht</b> rauchen.", "Verbot → <b>nicht</b> dürfen: Hier darf man nicht rauchen.", "A ban → dürfen <b>nicht</b>: Hier darf man <b>nicht</b> rauchen."),
 "Darf ich": note("Вежливо спросить разрешения → <b>Darf ich</b> …? Darf ich das Fenster öffnen?", "Um Erlaubnis bitten → <b>Darf ich</b> …?", "Asking permission politely → <b>Darf ich</b> …? Darf ich das Fenster öffnen?"),
}
T = """
P|darf|ich darf|Ich ___ heute früher gehen.|darf|darfe;dürft;darft|Мне можно сегодня уйти раньше.|I'm allowed to leave earlier today.
P|darf|du darfst|___ du am Abend fernsehen?|Darfst|Darf;Dürfst;Darft|Тебе можно вечером смотреть телевизор?|Are you allowed to watch TV in the evening?
T|darf|er darf|Mein Sohn ___ noch nicht Auto fahren. (dürfen)|darf||Моему сыну ещё нельзя водить машину.|My son isn't allowed to drive yet.
E|darf|wir dürfen|Wir darfen hier nicht spielen.|darfen|dürfen|Нам нельзя здесь играть.|We're not allowed to play here.
P|darf|ihr dürft|Kinder, ihr ___ jetzt rausgehen.|dürft|darft;dürfen;darfst|Дети, теперь вам можно выйти на улицу.|Children, you can go outside now.
T|darf|man darf|Hier ___ man parken. (dürfen)|darf||Здесь можно парковаться.|You can park here.
O|darf|sie darf|Anna — heute — länger bleiben|Anna darf heute länger bleiben.|Heute darf Anna länger bleiben.|Анна — сегодня — дольше остаться. — Анне сегодня можно остаться подольше.|Anna — today — stay longer. — Anna is allowed to stay longer today.
E|darf|er darf|Er darft am Wochenende lange schlafen.|darft|darf|Ему можно на выходных долго спать.|He's allowed to sleep in at the weekend.
P|darf|Sie dürfen|Sie ___ hier warten.|dürfen|darfst;darfen;dürft|Вы можете подождать здесь.|You may wait here.
T|darf|du darfst|Du ___ das Eis essen. (dürfen)|darfst||Тебе можно съесть мороженое.|You can have the ice cream.
P|darf|sie dürfen|Die Schüler ___ das Handy nicht benutzen.|dürfen|darf;darfen;dürft|Ученикам нельзя пользоваться телефоном.|The pupils aren't allowed to use their phones.
O|darf|ich darf|ich — am Sonntag — ausschlafen|Ich darf am Sonntag ausschlafen.|Am Sonntag darf ich ausschlafen.|Я — в воскресенье — выспаться. — В воскресенье мне можно выспаться.|I — on Sunday — sleep in. — I'm allowed to sleep in on Sunday.
T|darf|ihr dürft|___ ihr Hunde mitbringen? (dürfen)|Dürft||Вам можно приводить собак?|Are you (all) allowed to bring dogs?
P|darf|er darf|Der Hund ___ nicht ins Schlafzimmer.|darf|darft;dürft;darfst|Собаке нельзя в спальню.|The dog isn't allowed in the bedroom.
E|nicht|nicht dürfen|Am Steuer darf man nichts telefonieren.|nichts|nicht|За рулём нельзя говорить по телефону.|You mustn't make phone calls while driving.
P|Infinitiv|Infinitiv am Ende|Hier darf man nicht ___.|rauchen|raucht;geraucht;rauchst|Здесь нельзя курить.|You're not allowed to smoke here.
P|Infinitiv|Infinitiv am Ende|Darf ich hier ___?|sitzen|sitze;sitzt;gesessen|Можно мне здесь посидеть?|May I sit here?
T|Infinitiv|Infinitiv am Ende|Im Kurs dürfen wir Wörterbücher ___. (benutzen)|benutzen||На курсе нам можно пользоваться словарями.|We're allowed to use dictionaries in the course.
E|Infinitiv|Infinitiv am Ende|Du darfst mit uns kommst.|kommst|kommen|Тебе можно пойти с нами.|You can come with us.
O|Infinitiv|Infinitiv am Ende|dürfen — man — im Park — grillen|Man darf im Park grillen.|Im Park darf man grillen.|Можно — человек — в парке — жарить гриль. — В парке можно жарить на гриле.|Be allowed — one — in the park — barbecue. — You can barbecue in the park.
P|Infinitiv|Infinitiv am Ende|Mit 18 darf man ___.|wählen|wählt;gewählt;wählst|С 18 лет можно голосовать.|At 18 you're allowed to vote.
T|Infinitiv|Infinitiv am Ende|Die Kinder dürfen heute lange ___. (aufbleiben)|aufbleiben||Детям сегодня можно долго не ложиться.|The children can stay up late today.
E|Infinitiv|Infinitiv am Ende|Wir dürfen hier schwimmt.|schwimmt|schwimmen|Нам здесь можно плавать.|We're allowed to swim here.
O|Infinitiv|Infinitiv am Ende|dürfen — ihr — jetzt — spielen|Ihr dürft jetzt spielen.|Jetzt dürft ihr spielen.|Можно — вы — сейчас — играть. — Теперь вам можно играть.|Be allowed — you (all) — now — play. — You can play now.
P|Infinitiv|Infinitiv am Ende|Im Museum darf man nicht ___.|fotografieren|fotografiert;fotografierst;fotografiere|В музее нельзя фотографировать.|You're not allowed to take photos in the museum.
T|Infinitiv|Infinitiv am Ende|Du darfst morgen mit dem Auto ___. (fahren)|fahren||Завтра тебе можно поехать на машине.|You can take the car tomorrow.
P|Infinitiv|Infinitiv am Ende|Er darf noch kein Bier ___.|trinken|trinkt;getrunken;trinke|Ему ещё нельзя пить пиво.|He's not allowed to drink beer yet.
P|nicht|nicht dürfen|Hier darf man ___ parken. (Verbot)|nicht|kein;nichts;keine|Здесь нельзя парковаться.|You can't park here.
P|nicht|kein … dürfen|Im Bus darf man ___ Eis essen.|kein|nicht;keine;keinen|В автобусе нельзя есть мороженое.|You're not allowed to eat ice cream on the bus.
T|nicht|nicht dürfen|Du darfst das ___ machen! (Verbot)|nicht||Тебе нельзя это делать!|You're not allowed to do that!
E|nicht|nicht dürfen|Hier darf man keine laut sein.|keine|nicht|Здесь нельзя шуметь.|You mustn't be loud here.
O|nicht|nicht dürfen|Schild: Rauchen verboten|Hier darf man nicht rauchen.|Man darf hier nicht rauchen.|Табличка: курить запрещено. — Здесь нельзя курить.|Sign: no smoking. — You're not allowed to smoke here.
P|nicht|nicht dürfen|Mit Fieber darfst du ___ zur Schule gehen.|nicht|kein;keine;nichts|С температурой тебе нельзя идти в школу.|You can't go to school with a temperature.
T|nicht|kein … dürfen|In der Bibliothek dürfen wir ___ Handys benutzen. (kein)|keine||В библиотеке нам нельзя пользоваться телефонами.|We're not allowed to use phones in the library.
O|nicht|nicht dürfen|Schild: Hunde verboten — in den Laden|Hunde dürfen nicht in den Laden.||Табличка: собаки запрещены — в магазин. — Собакам нельзя в магазин.|Sign: no dogs — into the shop. — Dogs aren't allowed in the shop.
E|nicht|nicht dürfen|Der Patient darf nichts aufstehen.|nichts|nicht|Пациенту нельзя вставать.|The patient isn't allowed to get up.
P|nicht|nicht dürfen|Du darfst den Hund ___ füttern.|nicht|kein;keinen;nichts|Тебе нельзя кормить собаку.|You mustn't feed the dog.
T|nicht|nicht dürfen|Hier dürfen Sie ___ telefonieren. (Verbot)|nicht||Здесь нельзя говорить по телефону.|You're not allowed to make phone calls here.
O|nicht|nicht dürfen|Schild: Baden verboten — im See|Im See darf man nicht baden.|Man darf im See nicht baden.;Man darf nicht im See baden.|Табличка: купаться запрещено — в озере. — В озере нельзя купаться.|Sign: no swimming — in the lake. — You're not allowed to swim in the lake.
P|Darf ich|Darf ich …?|___ ich das Fenster öffnen?|Darf|Darfst;Dürfe;Dürfen|Можно мне открыть окно?|May I open the window?
P|Darf ich|Darf ich …?|Darf ich Sie etwas ___?|fragen|frage;fragst;gefragt|Можно вас кое-что спросить?|May I ask you something?
T|Darf ich|Darf ich …?|___ ich kurz Ihren Stift benutzen? (dürfen)|Darf||Можно мне ненадолго взять вашу ручку?|May I borrow your pen for a moment?
E|Darf ich|Darf ich …?|Darfst ich hereinkommen?|Darfst|Darf|Можно войти?|May I come in?
O|Darf ich|Darf ich …?|Bitte — ich — mich setzen|Darf ich mich setzen?||Просьба — я — сесть. — Можно мне сесть?|Request — I — sit down. — May I sit down?
P|Darf ich|Darf ich …?|Darf ich Ihnen meine Frau ___?|vorstellen|stelle vor;vorgestellt;stellst vor|Позвольте представить вам мою жену.|May I introduce my wife to you?
T|Darf ich|Darf ich …?|Darf ich noch ein Stück Kuchen ___? (nehmen)|nehmen||Можно мне ещё кусочек пирога?|May I have another piece of cake?
O|Darf ich|Darf ich …?|Bitte im Restaurant — die Speisekarte — haben|Darf ich die Speisekarte haben?||Просьба в ресторане — меню — получить. — Можно мне меню?|Request in a restaurant — the menu — have. — May I have the menu?
P|Darf ich|Darf ich …?|___ wir hier fotografieren?|Dürfen|Darf;Darfen;Dürft|Нам можно здесь фотографировать?|Are we allowed to take photos here?
E|Darf ich|Darf ich …?|Darf ich Sie helfen?|Sie|Ihnen|Могу я вам помочь?|May I help you?
P|Darf ich|Darf ich …?|Entschuldigung, ___ ich mal vorbei?|darf|darfst;dürfe;dürfen|Извините, можно пройти?|Excuse me, may I get past?
T|Darf ich|Darf ich …?|___ ich heute Abend zu Lisa gehen, Mama? (dürfen)|Darf||Мама, можно мне сегодня вечером к Лизе?|Mum, may I go to Lisa's this evening?
"""
TAB = lambda h: table(["", "dürfen"], [["ich / er / sie / es / man", "<b>darf</b>"], ["du", "<b>darfst</b>"], ["wir / sie / Sie", "<b>dürfen</b>"], ["ihr", "<b>dürft</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p><b>dürfen</b> = «можно, разрешено». Как у всех модальных: dürfen на 2-м месте, второй глагол — <b>Infinitiv</b> в конце. У ich и er форма одинаковая: <b>darf</b> (без -t). "
                "Запрет: <b>nicht</b> dürfen («нельзя»). Вежливая просьба: <b>Darf ich</b> …?</p>" + TAB(None),
                ["Можно → darf, нельзя → darf <b>nicht</b>.", "ich darf, er darf — без окончания.", "Второй глагол в конце без изменений: Hier darf man nicht <b>parken</b>.", "Попросить разрешения: <b>Darf ich</b> das Fenster öffnen?"],
                [("Hier darf man nicht parken.", "Здесь нельзя парковаться."), ("Darf ich das Fenster öffnen?", "Можно открыть окно?"), ("Du darfst heute länger bleiben.", "Тебе сегодня можно остаться подольше."), ("Wir dürfen im Kurs Wörterbücher benutzen.", "На курсе нам можно пользоваться словарями.")],
                ["✗ er <b>darft</b> → ✓ er <b>darf</b>", "✗ wir <b>darfen</b> → ✓ wir <b>dürfen</b>", "✗ Du darfst mit uns <b>kommst</b> → ✓ … <b>kommen</b>", "✗ <b>Darfst</b> ich …? → ✓ <b>Darf</b> ich …?"])
    if lang == "de":
        return ("<p><b>dürfen</b> = Erlaubnis. Modalverb auf Position 2, <b>Infinitiv</b> am Ende. ich / er <b>darf</b> (ohne -t). Verbot: <b>nicht</b> dürfen. Höfliche Frage: <b>Darf ich</b> …?</p>" + TAB(None),
                ["Erlaubt → darf, verboten → darf <b>nicht</b>.", "ich darf, er darf — ohne Endung.", "Infinitiv am Ende.", "<b>Darf ich</b> …?"],
                [("Hier darf man nicht parken.", ""), ("Darf ich das Fenster öffnen?", ""), ("Du darfst heute länger bleiben.", ""), ("Wir dürfen im Kurs Wörterbücher benutzen.", "")],
                ["✗ er <b>darft</b> → ✓ er <b>darf</b>", "✗ wir <b>darfen</b> → ✓ wir <b>dürfen</b>", "✗ Du darfst mit uns <b>kommst</b> → ✓ … <b>kommen</b>", "✗ <b>Darfst</b> ich …? → ✓ <b>Darf</b> ich …?"])
    return ("<p><b>dürfen</b> = \"may, be allowed to\". Like every modal verb: dürfen in position 2, the second verb (<b>Infinitiv</b>) at the end. ich and er share one form: <b>darf</b> (no -t). "
            "A ban: <b>nicht</b> dürfen (\"mustn't\"). A polite request: <b>Darf ich</b> …?</p>" + TAB(None),
            ["Allowed → darf, not allowed → darf <b>nicht</b>.", "ich darf, er darf — no ending.", "The second verb goes to the end unchanged: Hier darf man nicht <b>parken</b>.", "Asking permission: <b>Darf ich</b> das Fenster öffnen?"],
            [("Hier darf man nicht parken.", "You can't park here."), ("Darf ich das Fenster öffnen?", "May I open the window?"), ("Du darfst heute länger bleiben.", "You can stay longer today."), ("Wir dürfen im Kurs Wörterbücher benutzen.", "We're allowed to use dictionaries in the course.")],
            ["✗ er <b>darft</b> → ✓ er <b>darf</b>", "✗ wir <b>darfen</b> → ✓ wir <b>dürfen</b>", "✗ Du darfst mit uns <b>kommst</b> → ✓ … <b>kommen</b>", "✗ <b>Darfst</b> ich …? → ✓ <b>Darf</b> ich …?"])

RULE = rule(ELS, T, "Hier darf man nicht parken.", {l: B(l) for l in ("ru", "de", "en")})
