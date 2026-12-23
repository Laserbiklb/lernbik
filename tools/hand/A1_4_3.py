# A1.4.3 Präteritum: war, hatte
from _lib import rule, note, table

ELS = {
 "war": note("sein в прошлом: ich / er / sie / es <b>war</b> (без окончания!): Ich <b>war</b> gestern krank.", "ich / er <b>war</b>: Ich war gestern krank.", "sein in the past: ich / er / sie / es <b>war</b> (no ending!): Ich <b>war</b> gestern krank."),
 "waren": note("du <b>warst</b>, wir / sie / Sie <b>waren</b>, ihr <b>wart</b>.", "du warst, wir / sie / Sie <b>waren</b>, ihr wart.", "du <b>warst</b>, wir / sie / Sie <b>waren</b>, ihr <b>wart</b>."),
 "hatte": note("haben в прошлом: ich / er / sie / es <b>hatte</b>: Ich <b>hatte</b> keine Zeit.", "ich / er <b>hatte</b>: Ich hatte keine Zeit.", "haben in the past: ich / er / sie / es <b>hatte</b>: Ich <b>hatte</b> keine Zeit."),
 "hatten": note("du <b>hattest</b>, wir / sie / Sie <b>hatten</b>, ihr <b>hattet</b>.", "du hattest, wir / sie / Sie <b>hatten</b>, ihr hattet.", "du <b>hattest</b>, wir / sie / Sie <b>hatten</b>, ihr <b>hattet</b>."),
}
T = """
P|war|ich war|Ich ___ gestern krank.|war|bin;warst;wart|Я вчера болел.|I was ill yesterday.
P|war|er war|Er ___ letzte Woche in Berlin.|war|wart;waren;warst|Он на прошлой неделе был в Берлине.|He was in Berlin last week.
T|war|sie war|Das Wetter ___ gestern schön. (sein)|war||Погода вчера была хорошая.|The weather was nice yesterday.
E|war|ich war|Ich warte gestern beim Arzt.|warte|war|Я вчера был у врача.|I was at the doctor's yesterday.
P|war|es war|Wie ___ der Urlaub?|war|wart;waren;warst|Как прошёл отпуск?|How was the holiday?
T|war|ich war|Letztes Jahr ___ ich in Spanien. (sein)|war||В прошлом году я был в Испании.|Last year I was in Spain.
O|war|er war|der Film — gestern — langweilig — sein|Der Film war gestern langweilig.|Gestern war der Film langweilig.|Фильм — вчера — скучный — быть. — Фильм вчера был скучным.|The film — yesterday — boring — be. — The film was boring yesterday.
E|war|es war|Das Essen waren sehr lecker.|waren|war|Еда была очень вкусная.|The food was very tasty.
P|war|ich war|Gestern ___ ich müde.|war|wart;waren;warst|Вчера я был уставшим.|Yesterday I was tired.
T|war|er war|Wo ___ Tom gestern? (sein)|war||Где был Том вчера?|Where was Tom yesterday?
O|war|es war|die Party — toll — sein|Die Party war toll.||Вечеринка — классная — быть. — Вечеринка была классной.|The party — great — be. — The party was great.
P|war|ich war|Früher ___ ich Lehrerin.|war|warst;waren;wart|Раньше я была учительницей.|I used to be a teacher.
T|war|sie war|Anna ___ gestern nicht im Kurs. (sein)|war||Анны вчера не было на курсе.|Anna wasn't in class yesterday.
P|waren|du warst|Wo ___ du gestern?|warst|war;wart;waren|Где ты был вчера?|Where were you yesterday?
P|waren|wir waren|Wir ___ im Kino.|waren|war;wart;warst|Мы были в кино.|We were at the cinema.
T|waren|ihr wart|___ ihr schon einmal in Hamburg? (sein)|Wart||Вы уже бывали в Гамбурге?|Have you (all) ever been to Hamburg?
E|waren|wir waren|Wir war am Wochenende am Meer.|war|waren|На выходных мы были на море.|We were at the seaside at the weekend.
O|waren|sie waren|die Kinder — gestern — im Zoo — sein|Die Kinder waren gestern im Zoo.|Gestern waren die Kinder im Zoo.|Дети — вчера — в зоопарке — быть. — Вчера дети были в зоопарке.|The children — yesterday — at the zoo — be. — The children were at the zoo yesterday.
P|waren|Sie waren|___ Sie schon einmal in Deutschland?|Waren|War;Wart;Warst|Вы уже бывали в Германии?|Have you ever been to Germany?
T|waren|du warst|___ du gestern beim Arzt? (sein)|Warst||Ты вчера был у врача?|Were you at the doctor's yesterday?
E|waren|du warst|Du wart gestern nicht zu Hause.|wart|warst|Тебя вчера не было дома.|You weren't at home yesterday.
O|waren|wir waren|wir — letzte Woche — krank — sein|Wir waren letzte Woche krank.|Letzte Woche waren wir krank.|Мы — на прошлой неделе — больные — быть. — На прошлой неделе мы болели.|We — last week — ill — be. — We were ill last week.
P|waren|ihr wart|Kinder, wo ___ ihr so lange?|wart|wart ihr;warst;waren|Дети, где вы так долго были?|Kids, where were you so long?
T|waren|sie waren|Meine Eltern ___ letzte Woche im Urlaub. (sein)|waren||Мои родители на прошлой неделе были в отпуске.|My parents were on holiday last week.
P|waren|sie waren|Die Schuhe ___ sehr teuer.|waren|war;wart;warst|Туфли были очень дорогие.|The shoes were very expensive.
T|waren|wir waren|Gestern ___ wir müde. (sein)|waren||Вчера мы были уставшими.|We were tired yesterday.
P|hatte|ich hatte|Ich ___ gestern keine Zeit.|hatte|habe;hattest;hatten|Вчера у меня не было времени.|I didn't have time yesterday.
P|hatte|er hatte|Er ___ letzte Woche Geburtstag.|hatte|hat;hattet;hatten|На прошлой неделе у него был день рождения.|It was his birthday last week.
T|hatte|sie hatte|Lisa ___ gestern Kopfschmerzen. (haben)|hatte||Вчера у Лизы болела голова.|Lisa had a headache yesterday.
E|hatte|ich hatte|Ich hattet am Montag einen Termin.|hattet|hatte|В понедельник у меня была встреча.|I had an appointment on Monday.
O|hatte|ich hatte|ich — gestern — viel Arbeit — haben|Ich hatte gestern viel Arbeit.|Gestern hatte ich viel Arbeit.|Я — вчера — много работы — иметь. — Вчера у меня было много работы.|I — yesterday — a lot of work — have. — I had a lot of work yesterday.
P|hatte|es hatte|Das Hotel ___ einen Pool.|hatte|hatten;hattet;hattest|В отеле был бассейн.|The hotel had a pool.
T|hatte|er hatte|Früher ___ mein Opa einen Hund. (haben)|hatte||Раньше у моего дедушки была собака.|My grandad used to have a dog.
E|hatte|sie hatte|Maria haben gestern Fieber.|haben|hatte|У Марии вчера была температура.|Maria had a temperature yesterday.
O|hatte|er hatte|Tom — keinen Hunger — haben|Tom hatte keinen Hunger.||Том — не голоден — иметь. — Том не был голоден.|Tom — no hunger — have. — Tom wasn't hungry.
P|hatte|ich hatte|Als Kind ___ ich eine Katze.|hatte|hattest;hatten;hattet|В детстве у меня была кошка.|As a child I had a cat.
T|hatte|ich hatte|Gestern ___ ich frei. (haben)|hatte||Вчера у меня был выходной.|I had the day off yesterday.
P|hatte|sie hatte|Die Wohnung ___ einen Balkon.|hatte|hatten;hattet;hast|У квартиры был балкон.|The flat had a balcony.
P|hatten|du hattest|___ du gestern Zeit?|Hattest|Hatte;Hattet;Hatten|У тебя вчера было время?|Did you have time yesterday?
P|hatten|wir hatten|Wir ___ viel Spaß.|hatten|hatte;hattet;hattest|Нам было очень весело.|We had a lot of fun.
T|hatten|ihr hattet|Willkommen zurück! ___ ihr einen schönen Urlaub? (haben)|Hattet||С возвращением! У вас был хороший отпуск?|Welcome back! Did you (all) have a nice holiday?
E|hatten|wir hatten|Wir hattet gestern Besuch.|hattet|hatten|Вчера у нас были гости.|We had visitors yesterday.
O|hatten|sie hatten|die Kinder — Ferien — haben|Die Kinder hatten Ferien.||Дети — каникулы — иметь. — У детей были каникулы.|The children — holidays — have. — The children had their holidays.
P|hatten|Sie hatten|___ Sie eine gute Reise?|Hatten|Hatte;Hattet;Hattest|Хорошо доехали?|Did you have a good journey?
T|hatten|du hattest|Gestern ___ du Geburtstag, oder? (haben)|hattest||Вчера у тебя был день рождения, да?|It was your birthday yesterday, wasn't it?
E|hatten|du hattest|Hatte du am Wochenende Besuch?|Hatte|Hattest|У тебя на выходных были гости?|Did you have visitors at the weekend?
O|hatten|wir hatten|wir — gestern — keinen Strom — haben|Wir hatten gestern keinen Strom.|Gestern hatten wir keinen Strom.|Мы — вчера — без электричества — иметь. — Вчера у нас не было электричества.|We — yesterday — no electricity — have. — We had no electricity yesterday.
P|hatten|ihr hattet|Ihr ___ Glück!|hattet|hattest;hatten;hatte|Вам повезло!|You (all) were lucky!
T|hatten|sie hatten|Früher ___ meine Eltern ein kleines Haus. (haben)|hatten||Раньше у моих родителей был маленький дом.|My parents used to have a small house.
P|hatten|wir hatten|Letzten Sommer ___ wir schönes Wetter.|hatten|hattet;hatte;hattest|Прошлым летом у нас была хорошая погода.|Last summer we had nice weather.
"""
TAB = lambda h: table(["", "sein", "haben"], [["ich", "<b>war</b>", "<b>hatte</b>"], ["du", "warst", "hattest"], ["er / sie / es", "<b>war</b>", "<b>hatte</b>"], ["wir / sie / Sie", "<b>waren</b>", "<b>hatten</b>"], ["ihr", "wart", "hattet"]])
def B(lang):
    if lang == "ru":
        return ("<p>О прошлом у <b>sein</b> и <b>haben</b> обычно говорят в Präteritum, а не в Perfekt: <b>war</b> (был), <b>hatte</b> (имел, «у меня было»). "
                "ich и er/sie/es — одинаковые, без окончания: ich war, er war; ich hatte, er hatte.</p>" + TAB(None),
                ["Был / была → <b>war</b>. Было (у меня) → <b>hatte</b>.", "ich = er: ich <b>war</b>, er <b>war</b>; ich <b>hatte</b>, er <b>hatte</b>.", "wir / sie / Sie → <b>waren</b>, <b>hatten</b>.", "du → warst, hattest; ihr → wart, hattet."],
                [("Ich war gestern krank.", "Я вчера болел."), ("Wo warst du?", "Где ты был?"), ("Ich hatte keine Zeit.", "У меня не было времени."), ("Wir hatten viel Spaß.", "Нам было очень весело.")],
                ["✗ Ich <b>warte</b> gestern beim Arzt → ✓ Ich <b>war</b> …", "✗ Das Essen <b>waren</b> lecker → ✓ Das Essen <b>war</b> lecker", "✗ Wir <b>war</b> am Meer → ✓ Wir <b>waren</b> am Meer", "✗ Maria <b>haben</b> gestern Fieber → ✓ Maria <b>hatte</b> …"])
    if lang == "de":
        return ("<p>Für die Vergangenheit von <b>sein</b> und <b>haben</b> benutzt man meist das Präteritum: <b>war</b>, <b>hatte</b>. ich und er/sie/es sind gleich und ohne Endung.</p>" + TAB(None),
                ["<b>war</b> / <b>hatte</b>.", "ich = er.", "wir / sie / Sie → waren, hatten.", "du → warst, hattest; ihr → wart, hattet."],
                [("Ich war gestern krank.", ""), ("Wo warst du?", ""), ("Ich hatte keine Zeit.", ""), ("Wir hatten viel Spaß.", "")],
                ["✗ Ich <b>warte</b> gestern beim Arzt → ✓ Ich <b>war</b> …", "✗ Das Essen <b>waren</b> lecker → ✓ Das Essen <b>war</b> lecker", "✗ Wir <b>war</b> am Meer → ✓ Wir <b>waren</b> am Meer", "✗ Maria <b>haben</b> gestern Fieber → ✓ Maria <b>hatte</b> …"])
    return ("<p>For the past of <b>sein</b> and <b>haben</b> German usually uses the Präteritum, not the Perfekt: <b>war</b> (was), <b>hatte</b> (had). "
            "ich and er/sie/es are the same, with no ending: ich war, er war; ich hatte, er hatte.</p>" + TAB(None),
            ["Was → <b>war</b>. Had → <b>hatte</b>.", "ich = er: ich <b>war</b>, er <b>war</b>; ich <b>hatte</b>, er <b>hatte</b>.", "wir / sie / Sie → <b>waren</b>, <b>hatten</b>.", "du → warst, hattest; ihr → wart, hattet."],
            [("Ich war gestern krank.", "I was ill yesterday."), ("Wo warst du?", "Where were you?"), ("Ich hatte keine Zeit.", "I didn't have time."), ("Wir hatten viel Spaß.", "We had a lot of fun.")],
            ["✗ Ich <b>warte</b> gestern beim Arzt → ✓ Ich <b>war</b> …", "✗ Das Essen <b>waren</b> lecker → ✓ Das Essen <b>war</b> lecker", "✗ Wir <b>war</b> am Meer → ✓ Wir <b>waren</b> am Meer", "✗ Maria <b>haben</b> gestern Fieber → ✓ Maria <b>hatte</b> …"])

RULE = rule(ELS, T, "Ich war in Berlin. · Ich hatte Zeit.", {l: B(l) for l in ("ru", "de", "en")})
