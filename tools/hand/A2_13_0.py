# A2.13.0 Fragen: worauf? / auf wen?
from _lib import Bank, table, sections

ROWS = [["auf", "<b>worauf?</b>", "auf wen?"], ["über", "<b>worüber?</b>", "über wen?"], ["an", "<b>woran?</b>", "an wen?"],
        ["um", "<b>worum?</b>", "um wen?"], ["für", "<b>wofür?</b>", "für wen?"], ["von", "<b>wovon?</b>", "von wem?"], ["mit", "<b>womit?</b>", "mit wem?"]]

def body(lang):
    if lang == "ru":
        rule = ("<p>Если глагол требует предлог (warten <b>auf</b>, sprechen <b>über</b>), то и вопрос строится с этим предлогом. "
                "Спрашиваем о <b>вещи или событии</b> — <b>wo + предлог</b>; если предлог начинается с гласной, вставляем <b>r</b>: wo<b>r</b>auf, wo<b>r</b>über, wo<b>r</b>an, wo<b>r</b>um. "
                "Спрашиваем о <b>человеке</b> — <b>предлог + wen</b> (после auf, über, an, um, für) или <b>предлог + wem</b> (после von, mit). Глагол — на втором месте.</p>"
                + table(["Предлог", "О вещи", "О человеке"], ROWS))
        simple = ["Найди предлог глагола: sich freuen <b>auf</b>, denken <b>an</b>.",
                  "Ответ — вещь, событие? → <b>wo(r) + предлог</b>: <b>Worauf</b> freust du dich? — Auf die Ferien.",
                  "Ответ — человек? → <b>предлог + wen / wem</b>: <b>Auf wen</b> wartest du? — Auf meinen Bruder.",
                  "<b>r</b> — только перед гласной: wo<b>r</b>an, но wo<b>f</b>ür, wo<b>m</b>it, wo<b>v</b>on."]
        ex = [("Worauf wartest du? — Auf den Bus.", "Чего ты ждёшь? — Автобус."),
              ("Auf wen wartest du? — Auf meinen Bruder.", "Кого ты ждёшь? — Брата."),
              ("Worüber sprecht ihr? — Über die Arbeit.", "О чём вы говорите? — О работе."),
              ("Mit wem sprichst du? — Mit meiner Chefin.", "С кем ты говоришь? — С начальницей.")]
        mist = ["✗ <b>Worauf</b> wartest du? — Auf meine Schwester. → ✓ <b>Auf wen</b> wartest du? (это человек)",
                "✗ <b>Warum</b> geht es? → ✓ <b>Worum</b> geht es? (worum = о чём, warum = почему)",
                "✗ <b>Worfür</b> …? → ✓ <b>Wofür</b> …? (r только перед гласной)",
                "«Auf was wartest du?» говорят в разговоре, но правильно — <b>Worauf</b>."]
    elif lang == "de":
        rule = ("<p>Braucht ein Verb eine Präposition (warten <b>auf</b>, sprechen <b>über</b>), steht sie auch in der Frage. "
                "Fragen wir nach einer <b>Sache oder einem Ereignis</b>: <b>wo + Präposition</b>; beginnt die Präposition mit einem Vokal, kommt ein <b>r</b> dazwischen: wo<b>r</b>auf, wo<b>r</b>über, wo<b>r</b>an, wo<b>r</b>um. "
                "Fragen wir nach einer <b>Person</b>: <b>Präposition + wen</b> (nach auf, über, an, um, für) oder <b>Präposition + wem</b> (nach von, mit). Das Verb steht auf Platz 2.</p>"
                + table(["Präposition", "Sache", "Person"], ROWS))
        simple = ["Finde die Präposition des Verbs: sich freuen <b>auf</b>, denken <b>an</b>.",
                  "Die Antwort ist eine Sache, ein Ereignis? → <b>wo(r) + Präposition</b>: <b>Worauf</b> freust du dich? — Auf die Ferien.",
                  "Die Antwort ist eine Person? → <b>Präposition + wen / wem</b>: <b>Auf wen</b> wartest du? — Auf meinen Bruder.",
                  "Das <b>r</b> nur vor Vokal: wo<b>r</b>an, aber wo<b>f</b>ür, wo<b>m</b>it, wo<b>v</b>on."]
        ex = [("Worauf wartest du? — Auf den Bus.", ""), ("Auf wen wartest du? — Auf meinen Bruder.", ""),
              ("Worüber sprecht ihr? — Über die Arbeit.", ""), ("Mit wem sprichst du? — Mit meiner Chefin.", "")]
        mist = ["✗ <b>Worauf</b> wartest du? — Auf meine Schwester. → ✓ <b>Auf wen</b> wartest du? (eine Person)",
                "✗ <b>Warum</b> geht es? → ✓ <b>Worum</b> geht es? (worum = um was, warum = aus welchem Grund)",
                "✗ <b>Worfür</b> …? → ✓ <b>Wofür</b> …? (r nur vor Vokal)",
                "„Auf was wartest du?“ sagt man umgangssprachlich, richtig ist <b>Worauf</b>."]
    else:
        rule = ("<p>If a verb needs a preposition (warten <b>auf</b>, sprechen <b>über</b>), the question uses it too. "
                "Asking about a <b>thing or event</b>: <b>wo + preposition</b>; if the preposition starts with a vowel, an <b>r</b> goes in between: wo<b>r</b>auf, wo<b>r</b>über, wo<b>r</b>an, wo<b>r</b>um. "
                "Asking about a <b>person</b>: <b>preposition + wen</b> (after auf, über, an, um, für) or <b>preposition + wem</b> (after von, mit). The verb is in position 2.</p>"
                + table(["Preposition", "Thing", "Person"], ROWS))
        simple = ["Find the verb's preposition: sich freuen <b>auf</b>, denken <b>an</b>.",
                  "The answer is a thing or event? → <b>wo(r) + preposition</b>: <b>Worauf</b> freust du dich? — Auf die Ferien.",
                  "The answer is a person? → <b>preposition + wen / wem</b>: <b>Auf wen</b> wartest du? — Auf meinen Bruder.",
                  "The <b>r</b> only before a vowel: wo<b>r</b>an, but wo<b>f</b>ür, wo<b>m</b>it, wo<b>v</b>on."]
        ex = [("Worauf wartest du? — Auf den Bus.", "What are you waiting for? — The bus."),
              ("Auf wen wartest du? — Auf meinen Bruder.", "Who are you waiting for? — My brother."),
              ("Worüber sprecht ihr? — Über die Arbeit.", "What are you talking about? — Work."),
              ("Mit wem sprichst du? — Mit meiner Chefin.", "Who are you talking to? — My boss.")]
        mist = ["✗ <b>Worauf</b> wartest du? — Auf meine Schwester. → ✓ <b>Auf wen</b> wartest du? (a person)",
                "✗ <b>Warum</b> geht es? → ✓ <b>Worum</b> geht es? (worum = about what, warum = why)",
                "✗ <b>Worfür</b> …? → ✓ <b>Wofür</b> …? (r only before a vowel)",
                "People say \"Auf was wartest du?\" in speech, but correct is <b>Worauf</b>."]
    return sections(lang, rule, simple, ex, mist)

def note(prep, w, r):
    return {"ru": f"Вопрос о вещи: {prep} → <b>{w}</b>" + (" (r перед гласной)." if r else "."),
            "de": f"Frage nach einer Sache: {prep} → <b>{w}</b>" + (" (r vor Vokal)." if r else "."),
            "en": f"Question about a thing: {prep} → <b>{w}</b>" + (" (r before a vowel)." if r else ".")}

P = "wen · Person"
ELS = {"worauf": note("auf", "worauf", 1), "worüber": note("über", "worüber", 1), "woran": note("an", "woran", 1), "worum": note("um", "worum", 1),
       "wofür": note("für", "wofür", 0), "wovon": note("von", "wovon", 0), "womit": note("mit", "womit", 0),
       P: {"ru": "Вопрос о человеке: <b>предлог + wen</b> (auf, über, an, um, für) или <b>предлог + wem</b> (von, mit).",
           "de": "Frage nach einer Person: <b>Präposition + wen</b> (auf, über, an, um, für) oder <b>Präposition + wem</b> (von, mit).",
           "en": "Question about a person: <b>preposition + wen</b> (auf, über, an, um, für) or <b>preposition + wem</b> (von, mit)."}}

b = Bank()
# worauf
b.pick("worauf", "warten auf", "___ wartest du? — Auf den Bus.", "Worauf", ["Auf wen", "Wofür", "Wo"], "Чего ты ждёшь? — Автобус.", "What are you waiting for? — The bus.")
b.pick("worauf", "sich freuen auf", "___ freust du dich? — Auf die Ferien.", "Worauf", ["Worüber", "Auf wen", "Woran"], "Чего ты с радостью ждёшь? — Каникул.", "What are you looking forward to? — The holidays.")
b.typ("worauf", "Lust haben auf", "___ hast du Lust? — Auf ein Eis.", "Worauf", "Чего тебе хочется? — Мороженого.", "What do you feel like? — An ice cream.")
b.order("worauf", "sich vorbereiten auf", "Ich bereite mich auf die Prüfung vor.", "Worauf bereitest du dich vor?", "Я готовлюсь к экзамену. — К чему ты готовишься?", "I'm preparing for the exam. — What are you preparing for?")
b.err("worauf", "sich freuen auf", "Wofür freut ihr euch? — Auf das Wochenende.", "Wofür", "Worauf", "Чего вы ждёте? — Выходных.", "What are you looking forward to? — The weekend.")
b.pick("worauf", "achten auf", "___ muss ich beim Vertrag achten? — Auf die Kündigungsfrist.", "Worauf", ["Woran", "Wofür", "Auf wen"], "На что мне обратить внимание в договоре? — На срок расторжения.", "What should I pay attention to in the contract? — The notice period.")
b.typ("worauf", "warten auf", "___ wartet ihr? — Auf das Essen.", "Worauf", "Чего вы ждёте? — Еду.", "What are you waiting for? — The food.")
b.order("worauf", "Lust haben auf", "Ich habe Lust auf Kino.", "Worauf hast du Lust?", "Я хочу в кино. — Чего тебе хочется?", "I feel like going to the cinema. — What do you feel like?")
# worüber
b.pick("worüber", "sprechen über", "___ sprecht ihr? — Über das Wetter.", "Worüber", ["Über wen", "Woran", "Wofür"], "О чём вы говорите? — О погоде.", "What are you talking about? — The weather.")
b.pick("worüber", "sich ärgern über", "___ ärgerst du dich? — Über den Stau.", "Worüber", ["Über wen", "Woran", "Worauf"], "Из-за чего ты злишься? — Из-за пробки.", "What are you annoyed about? — The traffic jam.")
b.typ("worüber", "sich freuen über", "___ hast du dich so gefreut? — Über dein Geschenk.", "Worüber", "Чему ты так обрадовался? — Твоему подарку.", "What were you so happy about? — Your present.")
b.order("worüber", "diskutieren über", "Wir diskutieren über die Miete.", "Worüber diskutiert ihr?", "Мы спорим об аренде. — О чём вы спорите?", "We're discussing the rent. — What are you discussing?")
b.err("worüber", "sich beschweren über", "Worauf beschwert sich der Kunde? — Über den Staubsauger.", "Worauf", "Worüber", "На что жалуется клиент? — На пылесос.", "What is the customer complaining about? — The vacuum cleaner.")
b.pick("worüber", "sich informieren über", "___ möchten Sie sich informieren? — Über die Krankenversicherung.", "Worüber", ["Wofür", "Worauf", "Über wen"], "О чём вы хотите узнать? — О медицинской страховке.", "What would you like information about? — Health insurance.")
b.typ("worüber", "lachen über", "___ lacht ihr? — Über den Film.", "Worüber", "Над чем вы смеётесь? — Над фильмом.", "What are you laughing about? — The film.")
b.order("worüber", "nachdenken über", "Ich denke über das Angebot nach.", "Worüber denkst du nach?", "Я думаю над предложением. — О чём ты думаешь?", "I'm thinking about the offer. — What are you thinking about?")
# woran
b.pick("woran", "denken an", "___ denkst du? — An meinen Urlaub.", "Woran", ["An wen", "Worauf", "Wo"], "О чём ты думаешь? — Об отпуске.", "What are you thinking about? — My holiday.")
b.pick("woran", "sich erinnern an", "___ erinnerst du dich noch? — An unsere erste Wohnung.", "Woran", ["An wen", "Wovon", "Worüber"], "Что ты ещё помнишь? — Нашу первую квартиру.", "What do you still remember? — Our first flat.")
b.typ("woran", "teilnehmen an", "___ nimmst du teil? — An einem Deutschkurs.", "Woran", "В чём ты участвуешь? — В курсе немецкого.", "What are you taking part in? — A German course.")
b.order("woran", "arbeiten an", "Ich arbeite an einem Projekt.", "Woran arbeitest du?", "Я работаю над проектом. — Над чем ты работаешь?", "I'm working on a project. — What are you working on?")
b.err("woran", "denken an", "Worauf denkst du? — An die Prüfung.", "Worauf", "Woran", "О чём ты думаешь? — Об экзамене.", "What are you thinking about? — The exam.")
b.pick("woran", "sich gewöhnen an", "___ hast du dich in Deutschland noch nicht gewöhnt? — An das Wetter.", "Woran", ["Worauf", "An wen", "Womit"], "К чему ты ещё не привык в Германии? — К погоде.", "What haven't you got used to in Germany yet? — The weather.")
b.typ("woran", "arbeiten an", "___ arbeitet ihr gerade? — An einer Präsentation.", "Woran", "Над чем вы сейчас работаете? — Над презентацией.", "What are you working on at the moment? — A presentation.")
b.order("woran", "sich erinnern an", "Ich erinnere mich an den Termin.", "Woran erinnerst du dich?", "Я помню о встрече. — О чём ты помнишь?", "I remember the appointment. — What do you remember?")
# worum
b.pick("worum", "es geht um", "___ geht es im Brief? — Um die Miete.", "Worum", ["Warum", "Um wen", "Wovon"], "О чём письмо? — Об аренде.", "What is the letter about? — The rent.")
b.pick("worum", "sich kümmern um", "___ kümmerst du dich? — Um die Versicherung.", "Worum", ["Warum", "Um wen", "Wofür"], "Чем ты занимаешься? — Страховкой.", "What are you taking care of? — The insurance.")
b.typ("worum", "sich bewerben um", "___ hast du dich beworben? — Um eine Stelle als Koch.", "Worum", "На что ты подавал заявку? — На место повара.", "What did you apply for? — A job as a cook.")
b.order("worum", "es geht um", "Es geht um meine Bewerbung.", "Worum geht es?", "Речь о моём заявлении. — О чём речь?", "It's about my application. — What is it about?")
b.err("worum", "es geht um", "Warum geht es im Film? — Um eine Familie.", "Warum", "Worum", "О чём фильм? — О семье.", "What is the film about? — A family.")
b.pick("worum", "bitten um", "___ bittest du mich? — Um etwas Geduld.", "Worum", ["Warum", "Um wen", "Worauf"], "О чём ты меня просишь? — О терпении.", "What are you asking me for? — A little patience.")
b.typ("worum", "sich streiten um", "___ streiten sich die Kinder? — Um das Spielzeug.", "Worum", "Из-за чего ссорятся дети? — Из-за игрушки.", "What are the children fighting over? — The toy.")
b.order("worum", "sich kümmern um", "Der Bankberater kümmert sich um mein Konto.", "Worum kümmert sich der Bankberater?", "Банковский консультант занимается моим счётом. — Чем занимается консультант?", "The bank adviser takes care of my account. — What does the adviser take care of?")
# wofür
b.pick("wofür", "sich interessieren für", "___ interessierst du dich? — Für Fußball.", "Wofür", ["Für wen", "Worüber", "Worfür"], "Чем ты интересуешься? — Футболом.", "What are you interested in? — Football.")
b.pick("wofür", "bezahlen für", "___ hast du so viel Geld bezahlt? — Für die Reparatur.", "Wofür", ["Für wen", "Wovon", "Worum"], "За что ты столько заплатил? — За ремонт.", "What did you pay so much money for? — The repair.")
b.typ("wofür", "sich bedanken für", "___ bedankst du dich? — Für die Hilfe.", "Wofür", "За что ты благодаришь? — За помощь.", "What are you thanking them for? — The help.")
b.order("wofür", "sich entscheiden für", "Ich habe mich für den Tarif entschieden.", "Wofür hast du dich entschieden?", "Я выбрал этот тариф. — Что ты выбрал?", "I've decided on the tariff. — What have you decided on?")
b.err("wofür", "brauchen für", "Worfür brauchst du die Quittung? — Für die Reklamation.", "Worfür", "Wofür", "Для чего тебе чек? — Для рекламации.", "What do you need the receipt for? — For the complaint.")
b.pick("wofür", "Geld ausgeben für", "___ gibst du am meisten Geld aus? — Für die Miete.", "Wofür", ["Für wen", "Worauf", "Wovon"], "На что ты тратишь больше всего денег? — На аренду.", "What do you spend most money on? — The rent.")
b.typ("wofür", "sich entschuldigen für", "___ entschuldigst du dich? — Für die Verspätung.", "Wofür", "За что ты извиняешься? — За опоздание.", "What are you apologising for? — Being late.")
b.order("wofür", "brauchen für", "Ich brauche das Geld für einen Gebrauchtwagen.", "Wofür brauchst du das Geld?", "Мне нужны деньги на подержанную машину. — Для чего тебе деньги?", "I need the money for a used car. — What do you need the money for?")
# wovon
b.pick("wovon", "träumen von", "___ träumst du? — Von einem eigenen Haus.", "Wovon", ["Von wem", "Woran", "Worauf"], "О чём ты мечтаешь? — О своём доме.", "What do you dream of? — A house of my own.")
b.pick("wovon", "erzählen von", "___ hat er erzählt? — Von seiner Reise.", "Wovon", ["Von wem", "Woran", "Worum"], "О чём он рассказал? — О своей поездке.", "What did he tell you about? — His trip.")
b.typ("wovon", "halten von", "___ hältst du nicht viel? — Von Online-Banking.", "Wovon", "Что ты не очень ценишь? — Онлайн-банкинг.", "What don't you think much of? — Online banking.")
b.order("wovon", "abhängen von", "Das hängt vom Wetter ab.", "Wovon hängt das ab?", "Это зависит от погоды. — От чего это зависит?", "That depends on the weather. — What does it depend on?")
b.err("wovon", "träumen von", "Womit träumt deine Tochter? — Von einem Hund.", "Womit", "Wovon", "О чём мечтает твоя дочь? — О собаке.", "What does your daughter dream of? — A dog.")
b.pick("wovon", "leben von", "___ lebt die Familie? — Von einem Gehalt.", "Wovon", ["Von wem", "Womit", "Woran"], "На что живёт семья? — На одну зарплату.", "What does the family live on? — One salary.")
b.typ("wovon", "hören von", "___ hast du gehört? — Von dem Unfall auf der Autobahn.", "Wovon", "О чём ты слышал? — Об аварии на автобане.", "What did you hear about? — The accident on the motorway.")
b.order("wovon", "erzählen von", "Sie erzählt von ihrem Urlaub.", "Wovon erzählt sie?", "Она рассказывает об отпуске. — О чём она рассказывает?", "She's telling us about her holiday. — What is she telling us about?")
# womit
b.pick("womit", "fahren mit", "___ fährst du zur Arbeit? — Mit dem Bus.", "Womit", ["Mit wem", "Wovon", "Wo"], "На чём ты ездишь на работу? — На автобусе.", "How do you get to work? — By bus.")
b.pick("womit", "bezahlen mit", "___ bezahlen Sie? — Mit Karte.", "Womit", ["Mit wem", "Wofür", "Wovon"], "Чем вы платите? — Картой.", "How are you paying? — By card.")
b.typ("womit", "zufrieden sein mit", "___ bist du nicht zufrieden? — Mit meinem Tarif.", "Womit", "Чем ты недоволен? — Своим тарифом.", "What aren't you happy with? — My tariff.")
b.order("womit", "anfangen mit", "Wir fangen mit der Übung an.", "Womit fangen wir an?", "Начнём с упражнения. — С чего начнём?", "We'll start with the exercise. — What do we start with?")
b.err("womit", "spielen mit", "Wovon spielen die Kinder? — Mit dem Ball.", "Wovon", "Womit", "Чем играют дети? — Мячом.", "What are the children playing with? — The ball.")
b.pick("womit", "aufhören mit", "___ hast du aufgehört? — Mit dem Rauchen.", "Womit", ["Mit wem", "Wovon", "Worauf"], "Что ты бросил? — Курить.", "What did you give up? — Smoking.")
b.typ("womit", "reparieren mit", "___ reparierst du das Fahrrad? — Mit meinem Werkzeug.", "Womit", "Чем ты чинишь велосипед? — Своими инструментами.", "What are you fixing the bike with? — My tools.")
b.order("womit", "sich beschäftigen mit", "Ich beschäftige mich mit Online-Banking.", "Womit beschäftigst du dich?", "Я разбираюсь с онлайн-банкингом. — Чем ты занимаешься?", "I'm dealing with online banking. — What are you dealing with?")
# Person
b.pick(P, "warten auf", "___ wartest du? — Auf meinen Bruder.", "Auf wen", ["Worauf", "Auf wem", "Wen"], "Кого ты ждёшь? — Брата.", "Who are you waiting for? — My brother.")
b.pick(P, "sprechen mit", "___ sprichst du? — Mit meiner Chefin.", "Mit wem", ["Womit", "Mit wen", "Wem"], "С кем ты говоришь? — С начальницей.", "Who are you talking to? — My boss.")
b.typ(P, "denken an", "___ denkst du? — An meine Mutter.", "An wen", "О ком ты думаешь? — О маме.", "Who are you thinking of? — My mother.")
b.order(P, "sich ärgern über", "Ich habe mich über meinen Kollegen geärgert.", "Über wen hast du dich geärgert?", "Я разозлился на коллегу. — На кого ты разозлился?", "I was annoyed with my colleague. — Who were you annoyed with?")
b.err(P, "sich kümmern um", "Worum kümmerst du dich? — Um meine Oma.", "Worum", "Um wen", "О ком ты заботишься? — О бабушке.", "Who are you looking after? — My grandma.")
b.pick(P, "hören von", "___ hast du das gehört? — Von meiner Nachbarin.", "Von wem", ["Wovon", "Von wen", "Wem"], "От кого ты это слышал? — От соседки.", "Who did you hear that from? — My neighbour.")
b.typ(P, "sein für", "___ ist das Geschenk? — Für meinen Vater.", "Für wen", "Для кого подарок? — Для папы.", "Who is the present for? — My father.")
b.pick(P, "sich freuen über", "___ freust du dich so? — Über meine Kinder, sie sind so lieb.", "Über wen", ["Worüber", "Über wem", "Wen"], "Кому ты так радуешься? — Своим детям, они такие милые.", "Who are you so happy about? — My children, they're so sweet.")
b.order(P, "sein von", "Der Brief ist von meinem Anwalt.", "Von wem ist der Brief?", "Письмо от моего адвоката. — От кого письмо?", "The letter is from my lawyer. — Who is the letter from?")

RULE = {"b": {l: body(l) for l in ("ru", "de", "en")}, "ex": "Worauf wartest du? · Auf wen wartest du?", "els": ELS, "tasks": b.tasks}
