# A1.1.3 Präsens: ich, du, wir, ihr, Sie
from _lib import rule, note, table

ELS = {
 "ich komme": note("ich → основа + <b>-e</b>: kommen → <b>ich komme</b>, wohnen → ich wohne.", "ich → Stamm + <b>-e</b>: ich komme.", "ich → stem + <b>-e</b>: kommen → <b>ich komme</b>, wohnen → ich wohne."),
 "du kommst": note("du → <b>-st</b>: <b>du kommst</b>. Основа на -t/-d → -est (du arbeitest); на -s/-ß/-z → только -t (du heißt).", "du → <b>-st</b>: du kommst, du arbeitest, du heißt.", "du → <b>-st</b>: <b>du kommst</b>. Stem in -t/-d → -est (du arbeitest); in -s/-ß/-z → just -t (du heißt)."),
 "wir kommen": note("wir, sie (они), Sie → <b>-en</b>, как инфинитив: <b>wir kommen</b>, Sie kommen.", "wir / sie / Sie → <b>-en</b>: wir kommen.", "wir, sie (they), Sie → <b>-en</b>, like the infinitive: <b>wir kommen</b>, Sie kommen."),
 "ihr kommt": note("ihr (вы, несколько друзей) → <b>-t</b>: <b>ihr kommt</b>, ihr arbeitet.", "ihr → <b>-t</b>: ihr kommt, ihr arbeitet.", "ihr (you, several friends) → <b>-t</b>: <b>ihr kommt</b>, ihr arbeitet."),
}
T = """
P|ich komme|-e|Ich ___ aus Polen.|komme|kommst;kommt;kommen|Я из Польши.|I'm from Poland.
P|ich komme|-e|Ich ___ in Adendorf.|wohne|wohnst;wohnt;wohnen|Я живу в Адендорфе.|I live in Adendorf.
T|ich komme|-e|Ich ___ Deutsch. (lernen)|lerne||Я учу немецкий.|I'm learning German.
E|ich komme|-e|Ich trinkt gern Tee.|trinkt|trinke|Я люблю пить чай.|I like drinking tea.
O|ich komme|-e|ich — bei Edeka — arbeiten|Ich arbeite bei Edeka.|Bei Edeka arbeite ich.|Я — в Edeka — работать. — Я работаю в Edeka.|I — at Edeka — work. — I work at Edeka.
P|ich komme|-e|Ich ___ gern Fußball.|spiele|spielst;spielt;spielen|Я люблю играть в футбол.|I like playing football.
T|ich komme|-e|Ich ___ Ukrainisch und Russisch. (sprechen)|spreche||Я говорю по-украински и по-русски.|I speak Ukrainian and Russian.
E|ich komme|-e|Ich kochen heute Suppe.|kochen|koche|Я сегодня варю суп.|I'm making soup today.
P|ich komme|-e|Ich ___ dich nicht.|verstehe|verstehst;versteht;verstehen|Я тебя не понимаю.|I don't understand you.
O|ich komme|-e|ich — jeden Tag — Deutsch — üben|Ich übe jeden Tag Deutsch.|Jeden Tag übe ich Deutsch.;Deutsch übe ich jeden Tag.|Я — каждый день — немецкий — практиковать. — Я каждый день практикую немецкий.|I — every day — German — practise. — I practise German every day.
T|ich komme|-e|Ich ___ Musik. (hören)|höre||Я слушаю музыку.|I'm listening to music.
P|ich komme|-e|Ich ___ einen Kaffee.|trinke|trinkst;trinkt;trinken|Я пью кофе.|I'm drinking a coffee.
P|du kommst|-st|Woher ___ du?|kommst|kommt;komme;kommen|Откуда ты?|Where are you from?
P|du kommst|-st|Wo ___ du?|wohnst|wohnt;wohne;wohnen|Где ты живёшь?|Where do you live?
T|du kommst|-est|Wo ___ du? (arbeiten)|arbeitest||Где ты работаешь?|Where do you work?
E|du kommst|-st|Du lernt sehr schnell.|lernt|lernst|Ты очень быстро учишься.|You learn very fast.
O|du kommst|-st|du — gut — tanzen|Du tanzt gut.||Ты — хорошо — танцевать. — Ты хорошо танцуешь.|You — well — dance. — You dance well.
P|du kommst|-s → -t|Wie ___ du?|heißt|heißst;heißest;heiße|Как тебя зовут?|What's your name?
T|du kommst|-st|___ du Kinder? (haben)|Hast||У тебя есть дети?|Do you have children?
E|du kommst|-est|Was arbeitst du?|arbeitst|arbeitest|Кем ты работаешь?|What's your job?
P|du kommst|-st|___ du heute?|Kommst|Kommt;Komme;Kommen|Ты сегодня придёшь?|Are you coming today?
O|du kommst|-st|du — schon — Deutsch — lernen?|Lernst du schon Deutsch?||Ты — уже — немецкий — учить? — Ты уже учишь немецкий?|You — already — German — learn? — Are you learning German already?
T|du kommst|-st|Was ___ du gern? (kochen)|kochst||Что ты любишь готовить?|What do you like cooking?
P|du kommst|-st|Du ___ sehr gut Deutsch.|sprichst|sprechst;spricht;sprechen|Ты очень хорошо говоришь по-немецки.|You speak German very well.
T|du kommst|-st|Was ___ du da? (machen)|machst||Что ты там делаешь?|What are you doing there?
P|wir kommen|-en|Wir ___ aus Syrien.|kommen|kommt;komme;kommst|Мы из Сирии.|We're from Syria.
P|wir kommen|-en|Wir ___ seit Mai in Lüneburg.|wohnen|wohnt;wohnst;wohne|Мы живём в Люнебурге с мая.|We've lived in Lüneburg since May.
T|wir kommen|-en|Wir ___ zusammen. (lernen)|lernen||Мы учимся вместе.|We study together.
E|wir kommen|-en|Wir spielt heute Karten.|spielt|spielen|Сегодня мы играем в карты.|We're playing cards today.
O|wir kommen|-en|wir — am Montag — Deutschkurs — haben|Wir haben am Montag Deutschkurs.|Am Montag haben wir Deutschkurs.|Мы — в понедельник — курс немецкого — иметь. — В понедельник у нас курс немецкого.|We — on Monday — German class — have. — We have German class on Monday.
P|wir kommen|Sie -en|Woher ___ Sie, Frau Kaya?|kommen|kommt;kommst;komme|Откуда вы, госпожа Кая?|Where are you from, Mrs Kaya?
T|wir kommen|Sie -en|Wie ___ Sie? (heißen)|heißen||Как вас зовут?|What's your name?
E|wir kommen|Sie -en|Wo wohnt Sie, Herr Lang?|wohnt|wohnen|Где вы живёте, господин Ланг?|Where do you live, Mr Lang?
O|wir kommen|-en|wir — viel — Tee — trinken|Wir trinken viel Tee.||Мы — много — чая — пить. — Мы пьём много чая.|We — a lot — tea — drink. — We drink a lot of tea.
P|wir kommen|Sie -en|___ Sie Englisch?|Sprechen|Sprecht;Sprichst;Spricht|Вы говорите по-английски?|Do you speak English?
T|wir kommen|-en|Wir ___ morgen. (arbeiten)|arbeiten||Мы завтра работаем.|We're working tomorrow.
P|wir kommen|-en|Wir ___ das nicht.|verstehen|versteht;verstehst;verstehe|Мы этого не понимаем.|We don't understand that.
P|ihr kommt|-t|Woher ___ ihr?|kommt|kommen;kommst;komme|Откуда вы (ребята)?|Where are you (all) from?
P|ihr kommt|-t|Wo ___ ihr?|wohnt|wohnen;wohnst;wohne|Где вы живёте?|Where do you (all) live?
T|ihr kommt|-et|___ ihr heute? (arbeiten)|Arbeitet||Вы сегодня работаете?|Are you (all) working today?
E|ihr kommt|-t|Ihr lernen sehr gut.|lernen|lernt|Вы очень хорошо учитесь.|You (all) learn very well.
O|ihr kommt|-t|ihr — gern — singen?|Singt ihr gern?||Вы — охотно — петь? — Вы любите петь?|You (all) — gladly — sing? — Do you like singing?
P|ihr kommt|-t|Was ___ ihr am Wochenende?|macht|machen;machst;mache|Что вы делаете на выходных?|What are you (all) doing at the weekend?
T|ihr kommt|-t|Wie ___ ihr? (heißen)|heißt||Как вас зовут (ребята)?|What are your names?
E|ihr kommt|-t|Habst ihr Zeit?|Habst|Habt|У вас есть время?|Do you (all) have time?
O|ihr kommt|-t|ihr — Deutsch — sprechen|Ihr sprecht Deutsch.||Вы — немецкий — говорить. — Вы говорите по-немецки.|You (all) — German — speak. — You speak German.
P|ihr kommt|-t|Kinder, ___ ihr Hunger?|habt|haben;hast;hat|Дети, вы голодны?|Kids, are you hungry?
T|ihr kommt|-t|___ ihr mit? (kommen)|Kommt||Вы пойдёте с нами?|Are you (all) coming along?
P|ihr kommt|-et|Ihr ___ zu viel!|arbeitet|arbeitt;arbeiten;arbeitest|Вы слишком много работаете!|You (all) work too much!
P|ihr kommt|-t|Was ___ ihr? Kaffee oder Tee?|trinkt|trinken;trinkst;trinke|Что вы будете пить? Кофе или чай?|What are you (all) having? Coffee or tea?
"""
TAB = lambda h: table(["", "kommen", "arbeiten", "heißen"], [["ich", "<b>ich komme</b>", "arbeite", "heiße"], ["du", "<b>du kommst</b>", "arbeit<b>est</b>", "heiß<b>t</b>"], ["wir / sie / Sie", "<b>wir kommen</b>", "arbeiten", "heißen"], ["ihr", "<b>ihr kommt</b>", "arbeit<b>et</b>", "heißt"]])
def B(lang):
    if lang == "ru":
        return ("<p>Глагол в настоящем времени: берём основу (kommen → komm-) и добавляем окончание: ich <b>-e</b>, du <b>-st</b>, wir / sie / Sie <b>-en</b>, ihr <b>-t</b>. "
                "Если основа на -t или -d (arbeiten), перед -st и -t вставляем <b>e</b>: du arbeitest, ihr arbeitet. Если на -s, -ß, -z (heißen, tanzen) — у du только <b>-t</b>: du heißt.</p>" + TAB(None),
                ["ich → <b>-e</b>, du → <b>-st</b>, wir/Sie → <b>-en</b>, ihr → <b>-t</b>.", "arbeiten, finden, warten → du arbeit<b>est</b>, ihr arbeit<b>et</b>.", "heißen, tanzen → du heiß<b>t</b>, du tanz<b>t</b>.", "Вежливое Sie — как wir: Sie kommen."],
                [("Ich komme aus Polen.", "Я из Польши."), ("Woher kommst du?", "Откуда ты?"), ("Wir wohnen in Lüneburg.", "Мы живём в Люнебурге."), ("Ihr arbeitet zu viel.", "Вы слишком много работаете.")],
                ["✗ Ich <b>trinkt</b> → ✓ Ich <b>trinke</b>", "✗ Du <b>lernt</b> → ✓ Du <b>lernst</b>", "✗ du <b>arbeitst</b> → ✓ du <b>arbeitest</b>", "✗ Wo <b>wohnt</b> Sie? → ✓ Wo <b>wohnen</b> Sie?"])
    if lang == "de":
        return ("<p>Präsens: Stamm + Endung: ich <b>-e</b>, du <b>-st</b>, wir / sie / Sie <b>-en</b>, ihr <b>-t</b>. Stamm auf -t / -d → du arbeitest, ihr arbeitet. Stamm auf -s / -ß / -z → du heißt.</p>" + TAB(None),
                ["ich -e, du -st, wir/Sie -en, ihr -t.", "du arbeit<b>est</b>, ihr arbeit<b>et</b>.", "du heiß<b>t</b>, du tanz<b>t</b>.", "Sie = wie wir."],
                [("Ich komme aus Polen.", ""), ("Woher kommst du?", ""), ("Wir wohnen in Lüneburg.", ""), ("Ihr arbeitet zu viel.", "")],
                ["✗ Ich <b>trinkt</b> → ✓ Ich <b>trinke</b>", "✗ Du <b>lernt</b> → ✓ Du <b>lernst</b>", "✗ du <b>arbeitst</b> → ✓ du <b>arbeitest</b>", "✗ Wo <b>wohnt</b> Sie? → ✓ Wo <b>wohnen</b> Sie?"])
    return ("<p>Present tense: take the stem (kommen → komm-) and add the ending: ich <b>-e</b>, du <b>-st</b>, wir / sie / Sie <b>-en</b>, ihr <b>-t</b>. "
            "If the stem ends in -t or -d (arbeiten), put an <b>e</b> before -st and -t: du arbeitest, ihr arbeitet. If it ends in -s, -ß, -z (heißen, tanzen), du takes just <b>-t</b>: du heißt.</p>" + TAB(None),
            ["ich → <b>-e</b>, du → <b>-st</b>, wir/Sie → <b>-en</b>, ihr → <b>-t</b>.", "arbeiten, finden, warten → du arbeit<b>est</b>, ihr arbeit<b>et</b>.", "heißen, tanzen → du heiß<b>t</b>, du tanz<b>t</b>.", "Polite Sie works like wir: Sie kommen."],
            [("Ich komme aus Polen.", "I'm from Poland."), ("Woher kommst du?", "Where are you from?"), ("Wir wohnen in Lüneburg.", "We live in Lüneburg."), ("Ihr arbeitet zu viel.", "You (all) work too much.")],
            ["✗ Ich <b>trinkt</b> → ✓ Ich <b>trinke</b>", "✗ Du <b>lernt</b> → ✓ Du <b>lernst</b>", "✗ du <b>arbeitst</b> → ✓ du <b>arbeitest</b>", "✗ Wo <b>wohnt</b> Sie? → ✓ Wo <b>wohnen</b> Sie?"])

RULE = rule(ELS, T, "ich komme · du kommst · wir kommen", {l: B(l) for l in ("ru", "de", "en")})
