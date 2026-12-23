# A1.13.0 es: es regnet, es gibt
from _lib import rule, note, table

ELS = {
 "Wetter": note("Погода → <b>es</b> + глагол: es regnet, es schneit, es ist kalt.", "Wetter → <b>es</b> + Verb: es regnet, es schneit, es ist kalt.", "Weather → <b>es</b> + verb: es regnet, es schneit, es ist kalt."),
 "Uhr": note("Время → <b>es</b> ist …: Es ist acht Uhr. Es ist spät.", "Uhrzeit → <b>es</b> ist …: Es ist acht Uhr. Es ist spät.", "Time → <b>es</b> ist …: Es ist acht Uhr. Es ist spät."),
 "gibt": note("«Есть, имеется» → <b>es gibt</b> + Akkusativ: Es gibt einen Park.", "„Etwas ist da“ → <b>es gibt</b> + Akkusativ: Es gibt einen Park.", "\"There is / are\" → <b>es gibt</b> + accusative: Es gibt einen Park."),
 "geht": note("Как дела? → Wie <b>geht</b> es dir? — Es geht mir gut.", "Befinden → Wie <b>geht</b> es dir? — Es geht mir gut.", "How are you? → Wie <b>geht</b> es dir? — Es geht mir gut."),
}
T = """
P|Wetter|regnen|Heute ___ es. Nimm einen Schirm mit!|regnet|regne;regnen;regnest|Сегодня идёт дождь. Возьми зонт!|It's raining today. Take an umbrella!
P|Wetter|schneien|Im Winter ___ es oft.|schneit|schneien;schneie;schneist|Зимой часто идёт снег.|It often snows in winter.
T|Wetter|es ist kalt|___ ist heute sehr kalt.|Es||Сегодня очень холодно.|It's very cold today.
E|Wetter|es regnet|Heute regnet er den ganzen Tag.|er|es|Сегодня весь день идёт дождь.|It's raining all day today.
P|Wetter|es ist warm|Im Sommer ist ___ warm.|es|er;sie;das ist|Летом тепло.|It's warm in summer.
T|Wetter|Wie ist das Wetter?|Wie ist das Wetter? — ___ ist sonnig.|Es||Какая погода? — Солнечно.|What's the weather like? — It's sunny.
P|Wetter|es ist windig|Heute ist ___ windig.|es|er;sie;man|Сегодня ветрено.|It's windy today.
O|Wetter|es regnet|Wetter heute: Regen|Heute regnet es.|Es regnet heute.|Погода сегодня: дождь. — Сегодня идёт дождь.|Today's weather: rain. — It's raining today.
P|Wetter|es ist heiß|Im August ___ es sehr heiß.|ist|sind;bin;hat|В августе очень жарко.|It's very hot in August.
T|Wetter|es schneit|Schau mal, es ___! (schneien)|schneit||Смотри, идёт снег!|Look, it's snowing!
E|Wetter|es ist kalt|Heute ist kalt.|ist|ist es|Сегодня холодно.|It's cold today.
P|Wetter|es ist neblig|Am Morgen ist ___ oft neblig.|es|er;man;sie|По утрам часто туманно.|It's often foggy in the morning.
P|Uhr|Es ist … Uhr|Wie spät ist es? — ___ ist acht Uhr.|Es|Er;Das ist;Sie|Который час? — Восемь.|What time is it? — It's eight o'clock.
P|Uhr|es ist spät|Komm, ___ ist schon spät!|es|er;sie;man|Пойдём, уже поздно!|Come on, it's already late!
T|Uhr|Es ist … Uhr|Wie viel Uhr ist ___?|es||Который час?|What time is it?
E|Uhr|Es ist … Uhr|Jetzt ist halb neun.|ist|ist es|Сейчас половина девятого.|It's half past eight now.
P|Uhr|es ist früh|___ ist noch früh, wir haben Zeit.|Es|Er;Sie;Man|Ещё рано, у нас есть время.|It's still early, we have time.
T|Uhr|es ist Mittag|___ ist zwölf Uhr, Mittagspause!|Es||Двенадцать часов, обеденный перерыв!|It's twelve o'clock, lunch break!
P|Uhr|es ist|Wie spät ___ es?|ist|sind;hat;gibt|Который час?|What time is it?
O|Uhr|Es ist … Uhr|Uhrzeit: 7:00|Es ist sieben Uhr.||Время: 7:00. — Семь часов.|Time: 7:00. — It's seven o'clock.
P|Uhr|es ist Zeit|___ ist Zeit fürs Bett, Kinder!|Es|Er;Das;Sie|Пора спать, дети!|It's time for bed, children!
T|Uhr|es ist|Es ___ Viertel nach drei. (sein)|ist||Четверть четвёртого.|It's quarter past three.
O|Uhr|es ist spät|Schon 23 Uhr!|Es ist schon spät.||Уже 23 часа! — Уже поздно.|Already 11 pm! — It's already late.
P|Uhr|es ist|Ist ___ schon zehn Uhr?|es|er;sie;das ist|Уже десять часов?|Is it ten o'clock already?
P|gibt|es gibt + Akk|In Lüneburg gibt es ___ Bahnhof.|einen|ein;eine;einem|В Люнебурге есть вокзал.|There's a station in Lüneburg.
P|gibt|es gibt|Hier ___ es viele Geschäfte.|gibt|sind;hat;ist|Здесь много магазинов.|There are lots of shops here.
T|gibt|es gibt|Gibt ___ hier einen Supermarkt?|es||Здесь есть супермаркет?|Is there a supermarket here?
E|gibt|es gibt|Hier sind es einen schönen Park.|sind|gibt|Здесь есть красивый парк.|There's a lovely park here.
P|gibt|es gibt + Akk|Im Kühlschrank gibt es ___ Milch.|keine|kein;keinen;nicht|В холодильнике нет молока.|There's no milk in the fridge.
T|gibt|es gibt|Was ___ es heute zum Mittagessen? (geben)|gibt||Что сегодня на обед?|What's for lunch today?
P|gibt|es gibt + Akk|Gibt es hier ___ Arzt?|einen|ein;eine;einem|Здесь есть врач?|Is there a doctor here?
E|gibt|es gibt + Akk|In unserer Straße gibt es ein Supermarkt.|ein|einen|На нашей улице есть супермаркет.|There's a supermarket in our street.
P|gibt|es gibt|In der Stadt ___ es zwei Kinos.|gibt|sind;haben;ist|В городе два кинотеатра.|There are two cinemas in town.
O|gibt|es gibt|Im Dorf: eine Schule|Im Dorf gibt es eine Schule.|Es gibt im Dorf eine Schule.;Es gibt eine Schule im Dorf.|В деревне: школа. — В деревне есть школа.|In the village: a school. — There's a school in the village.
T|gibt|es gibt + Akk|Hier gibt es ___ Bank. (kein, die Bank)|keine||Здесь нет банка.|There's no bank here.
P|gibt|es gibt|Was ___ es Neues?|gibt|ist;hat;sind|Что нового?|What's new?
O|gibt|es gibt|Frage: ein Restaurant in der Nähe?|Gibt es hier ein Restaurant?||Вопрос: рядом есть ресторан? — Здесь есть ресторан?|Question: a restaurant nearby? — Is there a restaurant here?
P|geht|Wie geht es …?|Wie ___ es dir?|geht|gehst;ist;gehen|Как у тебя дела?|How are you?
P|geht|es geht mir gut|Danke, es geht ___ gut.|mir|mich;ich;mein|Спасибо, у меня всё хорошо.|Thanks, I'm fine.
T|geht|Wie geht es …?|Wie geht ___ Ihnen?|es||Как у вас дела?|How are you?
E|geht|es geht mir gut|Danke, mir geht gut.|geht|geht es|Спасибо, у меня всё хорошо.|Thanks, I'm fine.
P|geht|Wie geht es …?|Wie geht es ___ Oma?|deiner|deine;dein;deinen|Как дела у твоей бабушки?|How is your grandma?
T|geht|es geht|Es ___ mir nicht so gut. (gehen)|geht||Мне не очень хорошо.|I'm not feeling so good.
P|geht|Wie geht es …?|Hallo Herr Klein, wie geht es ___?|Ihnen|Sie;Ihr;du|Здравствуйте, господин Кляйн, как у вас дела?|Hello Mr Klein, how are you?
O|geht|Wie geht es …?|Begrüßung|Wie geht es dir?||Приветствие. — Как у тебя дела?|Greeting. — How are you?
P|geht|es geht|Und dir? — ___ geht so.|Es|Er;Das ist;Ich|А у тебя? — Так себе.|And you? — So-so.
O|geht|es geht mir gut|Antwort: gut|Es geht mir gut.|Mir geht es gut.|Ответ: хорошо. — У меня всё хорошо.|Answer: fine. — I'm fine.
T|geht|Wie geht es …?|Wie geht es euren ___? (die Kinder, Dativ)|Kindern||Как дела у ваших детей?|How are your children?
T|Wetter|es regnet|Im Herbst regnet ___ viel.|es||Осенью много дождей.|It rains a lot in autumn.
P|gibt|es gibt|Morgen ___ es Regen.|gibt|ist;sind;regnet|Завтра будет дождь.|There will be rain tomorrow.
O|geht|Wie geht es …?|Frage an Frau Berg|Wie geht es Ihnen?||Вопрос госпоже Берг. — Как у вас дела?|Question to Ms Berg. — How are you?
P|geht|Wie geht es …?|Wie geht es ___ Vater?|deinem|dein;deinen;deine|Как дела у твоего папы?|How's your father?
"""
TAB = lambda h: table(h[:2], [["Wetter", "<b>Es</b> regnet. <b>Es</b> ist kalt."], ["Uhr", "<b>Es</b> ist acht Uhr. <b>Es</b> ist spät."], ["es gibt + Akk", "Hier <b>gibt es</b> einen Park."], ["Wie geht es …?", "Wie <b>geht es</b> dir? — <b>Es geht</b> mir gut."]])
def B(lang):
    t = {"ru": ["Когда", "Пример"], "de": ["Wann", "Beispiel"], "en": ["When", "Example"]}[lang]
    if lang == "ru":
        return ("<p>В немецком в предложении всегда есть подлежащее. Там, где по-русски его нет (дождь идёт, холодно, восемь часов, есть парк), стоит формальное <b>es</b>: "
                "погода (Wetter) — <b>es regnet</b>, время (Uhr) — <b>es ist acht Uhr</b>, наличие — <b>es gibt</b> + Akkusativ, самочувствие — <b>Wie geht es dir?</b></p>" + TAB(t),
                ["Погода, время, «как дела» → начни с <b>es</b>: Es regnet. Es ist spät.", "«Здесь есть …» → <b>es gibt</b> + Akkusativ: Es gibt <b>einen</b> Park.",
                 "Если впереди другое слово, es стоит после глагола: Heute regnet <b>es</b>. Hier gibt <b>es</b> …", "es не пропускаем: не «Ist kalt», а «<b>Es</b> ist kalt»."],
                [("Es regnet.", "Идёт дождь."), ("Es ist acht Uhr.", "Восемь часов."), ("Hier gibt es einen Park.", "Здесь есть парк."), ("Wie geht es dir? — Es geht mir gut.", "Как дела? — Хорошо.")],
                ["✗ Ist kalt → ✓ <b>Es</b> ist kalt", "✗ Hier <b>sind</b> es einen Park → ✓ Hier <b>gibt</b> es einen Park", "✗ Es gibt <b>ein</b> Supermarkt → ✓ Es gibt <b>einen</b> Supermarkt (Akk)", "✗ Mir geht gut → ✓ Mir geht <b>es</b> gut"])
    if lang == "de":
        return ("<p>Ein deutscher Satz hat immer ein Subjekt. Wo es keins gibt, steht <b>es</b>: Wetter — <b>es regnet</b>, Uhrzeit — <b>es ist acht Uhr</b>, "
                "etwas ist da — <b>es gibt</b> + Akkusativ, Befinden — <b>Wie geht es dir?</b></p>" + TAB(t),
                ["Wetter, Uhrzeit, Befinden → <b>es</b>: Es regnet. Es ist spät.", "„Hier ist ein …“ → <b>es gibt</b> + Akkusativ: Es gibt <b>einen</b> Park.",
                 "Steht ein anderes Wort vorn, kommt es nach dem Verb: Heute regnet <b>es</b>.", "es nicht weglassen: <b>Es</b> ist kalt."],
                [("Es regnet.", ""), ("Es ist acht Uhr.", ""), ("Hier gibt es einen Park.", ""), ("Wie geht es dir? — Es geht mir gut.", "")],
                ["✗ Ist kalt → ✓ <b>Es</b> ist kalt", "✗ Hier <b>sind</b> es einen Park → ✓ Hier <b>gibt</b> es einen Park", "✗ Es gibt <b>ein</b> Supermarkt → ✓ Es gibt <b>einen</b> Supermarkt (Akk)", "✗ Mir geht gut → ✓ Mir geht <b>es</b> gut"])
    return ("<p>A German sentence always has a subject. Where there's no real one (it's raining, it's cold, it's eight o'clock, there is a park), it uses <b>es</b>: "
            "weather (Wetter) — <b>es regnet</b>, time (Uhr) — <b>es ist acht Uhr</b>, \"there is\" — <b>es gibt</b> + accusative, how someone is — <b>Wie geht es dir?</b></p>" + TAB(t),
            ["Weather, time, how are you → start with <b>es</b>: Es regnet. Es ist spät.", "\"There is …\" → <b>es gibt</b> + accusative: Es gibt <b>einen</b> Park.",
             "If another word comes first, es goes after the verb: Heute regnet <b>es</b>.", "Never drop es: <b>Es</b> ist kalt."],
            [("Es regnet.", "It's raining."), ("Es ist acht Uhr.", "It's eight o'clock."), ("Hier gibt es einen Park.", "There's a park here."), ("Wie geht es dir? — Es geht mir gut.", "How are you? — I'm fine.")],
            ["✗ Ist kalt → ✓ <b>Es</b> ist kalt", "✗ Hier <b>sind</b> es einen Park → ✓ Hier <b>gibt</b> es einen Park", "✗ Es gibt <b>ein</b> Supermarkt → ✓ Es gibt <b>einen</b> Supermarkt (acc.)", "✗ Mir geht gut → ✓ Mir geht <b>es</b> gut"])

RULE = rule(ELS, T, "Es ist kalt. · Es gibt einen Park.", {l: B(l) for l in ("ru", "de", "en")})
