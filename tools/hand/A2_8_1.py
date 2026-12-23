# A2.8.1 Verben mit Präpositionen (1)
from _lib import rule, note, table

ELS = {
 "über": note("sprechen / sich ärgern / sich freuen / sich informieren <b>über</b> + Akk.", "sprechen / sich ärgern / sich freuen / sich informieren <b>über</b> + Akk.", "sprechen / sich ärgern / sich freuen / sich informieren <b>über</b> + acc."),
 "auf": note("warten / sich freuen (на будущее) <b>auf</b> + Akk.", "warten / sich freuen (auf Zukünftiges) <b>auf</b> + Akk.", "warten / sich freuen (looking forward) <b>auf</b> + acc."),
 "für": note("sich interessieren <b>für</b> + Akk.", "sich interessieren <b>für</b> + Akk.", "sich interessieren <b>für</b> + acc."),
 "an": note("denken <b>an</b> + Akk, teilnehmen <b>an</b> + Dat.", "denken <b>an</b> + Akk, teilnehmen <b>an</b> + Dat.", "denken <b>an</b> + acc., teilnehmen <b>an</b> + dat."),
 "um": note("sich bewerben <b>um</b> + Akk. (но на объявление: sich auf eine Stelle / Anzeige bewerben).", "sich bewerben <b>um</b> + Akk. (auch: sich auf eine Stelle / Anzeige bewerben).", "sich bewerben <b>um</b> + acc. (also: sich auf eine Stelle / Anzeige bewerben)."),
 "mit": note("sprechen / telefonieren / sich treffen <b>mit</b> + Dat.", "sprechen / telefonieren / sich treffen <b>mit</b> + Dat.", "sprechen / telefonieren / sich treffen <b>mit</b> + dat."),
 "von": note("träumen <b>von</b> + Dat.", "träumen <b>von</b> + Dat.", "träumen <b>von</b> + dat."),
}
T = """
P|über|sprechen über|Wir sprechen ___ das Wetter.|über|von;auf;mit|Мы говорим о погоде.|We're talking about the weather.
P|über|sich ärgern über|Ich ärgere mich ___ den Stau.|über|auf;für;mit|Я злюсь из-за пробки.|I'm annoyed about the traffic jam.
T|über|sich freuen über|Sie freut sich ___ das Geschenk.|über||Она радуется подарку.|She's happy about the present.
E|über|sich informieren über|Ich möchte mich für den Kurs informieren.|für|über|Я хочу узнать подробности о курсе.|I'd like to find out about the course.
P|über|sich freuen über|Die Kinder freuen sich ___ den Schnee.|über|für;an;mit|Дети радуются снегу.|The children are happy about the snow.
T|über|sprechen über|Worüber sprecht ihr? — ___ die Arbeit.|Über||О чём вы говорите? — О работе.|What are you talking about? — Work.
P|über|sich informieren über|Im Internet informiere ich mich ___ Versicherungen.|über|für;von;an|В интернете я узнаю о страховках.|I look up information about insurance online.
E|über|sich ärgern über|Er ärgert sich immer an das Wetter.|an|über|Он всегда злится из-за погоды.|He's always annoyed about the weather.
P|auf|warten auf|Ich warte ___ den Bus.|auf|für;an;über|Я жду автобус.|I'm waiting for the bus.
P|auf|sich freuen auf|Wir freuen uns ___ die Ferien.|auf|von;für;an|Мы с нетерпением ждём каникул.|We're looking forward to the holidays.
T|auf|warten auf|Warte bitte ___ mich!|auf||Подожди меня, пожалуйста!|Please wait for me!
E|auf|warten auf|Wir warten schon lange für das Essen.|für|auf|Мы уже давно ждём еду.|We've been waiting for the food for a long time.
P|auf|sich freuen auf|Freust du dich ___ das Wochenende?|auf|von;für;mit|Ты ждёшь выходных?|Are you looking forward to the weekend?
T|auf|sich freuen auf|Ich freue mich schon ___ deinen Besuch.|auf||Я уже жду твоего приезда.|I'm already looking forward to your visit.
P|auf|warten auf|Er wartet ___ eine Antwort von der Firma.|auf|für;von;an|Он ждёт ответа от фирмы.|He's waiting for an answer from the company.
E|auf|sich freuen auf|Ich freue mich über den Urlaub nächste Woche.|über|auf|Я жду отпуска на следующей неделе.|I'm looking forward to the holiday next week.
P|für|sich interessieren für|Ich interessiere mich ___ Musik.|für|über;an;auf|Я интересуюсь музыкой.|I'm interested in music.
T|für|sich interessieren für|Interessierst du dich ___ Fußball?|für||Ты интересуешься футболом?|Are you interested in football?
P|für|sich interessieren für|Sie interessiert sich sehr ___ Politik.|für|über;von;an|Она очень интересуется политикой.|She's very interested in politics.
E|für|sich interessieren für|Er interessiert sich nicht an Mode.|an|für|Он не интересуется модой.|He isn't interested in fashion.
P|für|sich interessieren für|Viele Jugendliche interessieren sich ___ Computerspiele.|für|über;auf;mit|Многие подростки интересуются компьютерными играми.|Many young people are interested in computer games.
T|für|sich interessieren für|Wir interessieren uns ___ die Wohnung.|für||Нас интересует эта квартира.|We're interested in the flat.
P|für|sich interessieren für|Wofür interessierst du dich? — ___ Geschichte.|Für|Über;An;Von|Чем ты интересуешься? — Историей.|What are you interested in? — History.
P|an|denken an|Ich denke oft ___ meine Familie.|an|über;auf;von|Я часто думаю о своей семье.|I often think of my family.
P|an|teilnehmen an|Nimmst du ___ dem Kurs teil?|an|in;bei;mit|Ты участвуешь в курсе?|Are you taking part in the course?
T|an|denken an|Denk bitte ___ den Termin!|an||Не забудь, пожалуйста, о встрече!|Please remember the appointment!
E|an|teilnehmen an|Wir nehmen in einem Deutschkurs teil.|in|an|Мы участвуем в курсе немецкого.|We're taking part in a German course.
P|an|denken an|Er denkt nur ___ seine Arbeit.|an|über;von;für|Он думает только о своей работе.|He only thinks about his work.
T|an|teilnehmen an|Viele Leute nehmen ___ der Veranstaltung teil.|an||Многие участвуют в мероприятии.|Many people are taking part in the event.
E|an|denken an|Ich denke jeden Tag über dich.|über|an|Я думаю о тебе каждый день.|I think of you every day.
P|an|teilnehmen an|Sie möchte ___ einem Integrationskurs teilnehmen.|an|in;bei;zu|Она хочет участвовать в интеграционном курсе.|She'd like to take part in an integration course.
P|um|sich bewerben um|Ich bewerbe mich ___ eine Stelle als Koch.|um|an;über;mit|Я подаю заявку на место повара.|I'm applying for a job as a cook.
T|um|sich bewerben um|Er hat sich ___ einen Ausbildungsplatz beworben.|um||Он подал заявку на место профобучения.|He's applied for a training place.
E|um|sich bewerben um|Sie bewirbt sich an ein Praktikum.|an|um|Она подаёт заявку на практику.|She's applying for an internship.
P|um|sich bewerben um|Hast du dich schon ___ die Wohnung beworben?|um|an;über;mit|Ты уже подал заявку на квартиру?|Have you already applied for the flat?
T|um|sich bewerben um|Wir bewerben uns ___ einen Platz im Kindergarten.|um||Мы подаём заявку на место в детском саду.|We're applying for a place at the nursery.
P|um|sich bewerben um|Viele Leute bewerben sich ___ diese Stelle.|um|an;über;von|Многие подают заявки на это место.|Many people are applying for this job.
P|mit|sprechen mit|Ich spreche ___ meiner Chefin.|mit|an;bei;auf|Я говорю со своей начальницей.|I'm talking to my boss.
P|mit|telefonieren mit|Sie telefoniert jeden Abend ___ ihrer Mutter.|mit|an;zu;von|Она каждый вечер говорит по телефону с мамой.|She talks to her mother on the phone every evening.
T|mit|sich treffen mit|Ich treffe mich heute ___ Freunden.|mit||Сегодня я встречаюсь с друзьями.|I'm meeting friends today.
E|mit|sprechen mit|Kann ich bitte zu Herrn Weber sprechen?|zu|mit|Можно поговорить с господином Вебером?|Can I speak to Mr Weber, please?
P|mit|sich treffen mit|Wann triffst du dich ___ deinem Bruder?|mit|an;bei;zu|Когда ты встречаешься с братом?|When are you meeting your brother?
T|mit|telefonieren mit|Mit wem telefonierst du? — ___ meinem Vater.|Mit||С кем ты говоришь по телефону? — С папой.|Who are you on the phone to? — My father.
E|mit|telefonieren mit|Er telefoniert oft an seiner Freundin.|an|mit|Он часто созванивается со своей девушкой.|He often talks to his girlfriend on the phone.
P|mit|sprechen mit|Ich muss ___ dem Vermieter sprechen.|mit|an;zu;auf|Мне нужно поговорить с арендодателем.|I need to talk to the landlord.
P|von|träumen von|Ich träume ___ einem eigenen Haus.|von|über;an;auf|Я мечтаю о своём доме.|I dream of a house of my own.
T|von|träumen von|Sie träumt ___ einer Reise nach Japan.|von||Она мечтает о поездке в Японию.|She dreams of a trip to Japan.
E|von|träumen von|Mein Sohn träumt über einem Hund.|über|von|Мой сын мечтает о собаке.|My son dreams of having a dog.
P|von|träumen von|Wovon träumst du? — ___ einem Urlaub am Meer.|Von|Über;Auf;An|О чём ты мечтаешь? — Об отпуске на море.|What do you dream of? — A holiday by the sea.
T|von|träumen von|Viele Kinder träumen ___ einem Haustier.|von||Многие дети мечтают о домашнем животном.|Many children dream of having a pet.
P|von|träumen von|Er träumt ___ einer festen Stelle.|von|an;über;für|Он мечтает о постоянной работе.|He dreams of a permanent job.
O|von|träumen von|Ihr Traum: ein Haus|Sie träumt von einem Haus.||Её мечта — дом. — Она мечтает о доме.|Her dream: a house. — She dreams of a house.
O|auf|warten auf|Der Bus kommt nicht.|Wir warten auf den Bus.||Автобус не приходит. — Мы ждём автобус.|The bus isn't coming. — We're waiting for the bus.
O|mit|sprechen mit|Ein Gespräch mit dem Chef|Ich spreche mit dem Chef.||Разговор с начальником. — Я говорю с начальником.|A talk with the boss. — I'm talking to the boss.
O|für|sich interessieren für|Hobby: Kunst|Ich interessiere mich für Kunst.||Хобби: искусство. — Я интересуюсь искусством.|Hobby: art. — I'm interested in art.
"""
TAB = lambda h: table(h, [["sich ärgern <b>über</b>", "Akk"], ["sich freuen <b>über</b> / <b>auf</b>", "Akk"], ["sich informieren <b>über</b>", "Akk"], ["sprechen <b>über</b>", "Akk"],
                          ["warten <b>auf</b>", "Akk"], ["sich interessieren <b>für</b>", "Akk"], ["denken <b>an</b>", "Akk"], ["sich bewerben <b>um</b>", "Akk"],
                          ["teilnehmen <b>an</b>", "Dat"], ["sprechen / telefonieren / sich treffen <b>mit</b>", "Dat"], ["träumen <b>von</b>", "Dat"]])
def B(lang):
    if lang == "ru":
        return ("<p>Многие глаголы требуют определённого предлога, и он часто <b>не совпадает с русским</b>: «ждать <i>что</i>» — warten <b>auf</b>, «интересоваться <i>чем</i>» — sich interessieren <b>für</b>. "
                "Предлог и падеж нужно учить вместе с глаголом.</p>" + TAB(["Глагол + предлог", "Падеж"]),
                ["Учи глагол сразу с предлогом: не «warten», а «warten <b>auf</b>».", "sich freuen <b>über</b> — радоваться тому, что уже есть; sich freuen <b>auf</b> — ждать с радостью.",
                 "После über, auf, für, an (denken), um — Akkusativ; после mit, von, an (teilnehmen) — Dativ.", "Не переводи предлог с русского: «думать о» — denken <b>an</b>, не über."],
                [("Ich warte auf den Bus.", "Я жду автобус."), ("Sie interessiert sich für Musik.", "Она интересуется музыкой."),
                 ("Wir freuen uns auf die Ferien.", "Мы ждём каникул."), ("Ich träume von einem Haus.", "Я мечтаю о доме.")],
                ["✗ warten <b>für</b> → ✓ warten <b>auf</b>", "✗ denken <b>über</b> dich → ✓ denken <b>an</b> dich", "✗ teilnehmen <b>in</b> → ✓ teilnehmen <b>an</b>", "✗ sprechen <b>zu</b> Herrn Weber → ✓ sprechen <b>mit</b>"])
    if lang == "de":
        return ("<p>Viele Verben brauchen eine feste Präposition: warten <b>auf</b>, sich interessieren <b>für</b>. Die Präposition und den Kasus lernt man mit dem Verb zusammen.</p>" + TAB(["Verb + Präposition", "Kasus"]),
                ["Lerne das Verb mit Präposition: nicht „warten“, sondern „warten <b>auf</b>“.", "sich freuen <b>über</b> — über etwas, das schon da ist; sich freuen <b>auf</b> — auf etwas in der Zukunft.",
                 "Nach über, auf, für, an (denken), um — Akkusativ; nach mit, von, an (teilnehmen) — Dativ.", "Übersetze die Präposition nicht aus deiner Sprache: denken <b>an</b>."],
                [("Ich warte auf den Bus.", ""), ("Sie interessiert sich für Musik.", ""), ("Wir freuen uns auf die Ferien.", ""), ("Ich träume von einem Haus.", "")],
                ["✗ warten <b>für</b> → ✓ warten <b>auf</b>", "✗ denken <b>über</b> dich → ✓ denken <b>an</b> dich", "✗ teilnehmen <b>in</b> → ✓ teilnehmen <b>an</b>", "✗ sprechen <b>zu</b> Herrn Weber → ✓ sprechen <b>mit</b>"])
    return ("<p>Many verbs need a fixed preposition, often <b>not the one you'd expect</b> from English: warten <b>auf</b> (wait <i>for</i>), sich interessieren <b>für</b> (be interested <i>in</i>). "
            "Learn the preposition and the case together with the verb.</p>" + TAB(["Verb + preposition", "Case"]),
            ["Learn the verb with its preposition: not \"warten\" but \"warten <b>auf</b>\".", "sich freuen <b>über</b> — about something you already have; sich freuen <b>auf</b> — looking forward to something.",
             "After über, auf, für, an (denken), um — accusative; after mit, von, an (teilnehmen) — dative.", "Don't translate the preposition from English: think <i>of</i> = denken <b>an</b>."],
            [("Ich warte auf den Bus.", "I'm waiting for the bus."), ("Sie interessiert sich für Musik.", "She's interested in music."),
             ("Wir freuen uns auf die Ferien.", "We're looking forward to the holidays."), ("Ich träume von einem Haus.", "I dream of a house.")],
            ["✗ warten <b>für</b> → ✓ warten <b>auf</b>", "✗ denken <b>über</b> dich → ✓ denken <b>an</b> dich", "✗ teilnehmen <b>in</b> → ✓ teilnehmen <b>an</b>", "✗ sprechen <b>zu</b> Herrn Weber → ✓ sprechen <b>mit</b>"])

RULE = rule(ELS, T, "sich interessieren für · teilnehmen an", {l: B(l) for l in ("ru", "de", "en")})
