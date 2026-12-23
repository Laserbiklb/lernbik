# A2.10.0 Wünsche: würde gern
from _lib import Bank, table, sections

def body(lang):
    tab = table({"ru": ["Кто", "würde", "… инфинитив"], "de": ["Person", "würde", "… Infinitiv"], "en": ["Person", "würde", "… infinitive"]}[lang], [["ich", "<b>würde</b>", "gern arbeiten"], ["du", "<b>würdest</b>", "gern arbeiten"], ["er / sie / es", "<b>würde</b>", "gern arbeiten"],
                                    ["wir", "<b>würden</b>", "gern arbeiten"], ["ihr", "<b>würdet</b>", "gern arbeiten"], ["sie / Sie", "<b>würden</b>", "gern arbeiten"]])
    if lang == "ru":
        rule = ("<p>Мечту или желание («я бы хотел …») выражают так: <b>würde</b> (на 2-м месте) + <b>gern</b> + … + <b>инфинитив в конце</b>. "
                "würde меняется по лицам, инфинитив — нет. Инфинитив стоит <b>am Ende</b> — в самом конце. "
                "<b>lieber</b> = «лучше, охотнее», <b>am liebsten</b> = «больше всего».</p>" + tab)
        simple = ["Кто хочет? → нужная форма: ich <b>würde</b>, du <b>würdest</b>, wir <b>würden</b>, ihr <b>würdet</b>.",
                  "Сразу после неё (или после подлежащего) — <b>gern</b>.",
                  "Глагол-мечта — в начальной форме и <b>в конец</b>: Ich würde gern im Büro <b>arbeiten</b>.",
                  "В вопросе würde — первым: <b>Würdest</b> du gern im Ausland leben?"]
        ex = [("Ich würde gern im Büro arbeiten.", "Я бы хотел работать в офисе."),
              ("Würdest du gern Koch werden?", "Ты бы хотел стать поваром?"),
              ("Wir würden gern ein Haus kaufen.", "Мы бы хотели купить дом."),
              ("Am liebsten würde ich in Teilzeit arbeiten.", "Больше всего мне хотелось бы работать неполный день.")]
        mist = ["✗ Ich <b>würdest</b> gern … → ✓ Ich <b>würde</b> gern … (-st только с du)",
                "✗ Ich würde gern <b>arbeite</b>. → ✓ Ich würde gern <b>arbeiten</b>. (инфинитив)",
                "✗ Ich würde gern arbeiten im Büro. → ✓ Ich würde gern im Büro <b>arbeiten</b>. (инфинитив в конец)",
                "✗ Ihr <b>würden</b> … → ✓ Ihr <b>würdet</b> …"]
    elif lang == "de":
        rule = ("<p>Einen Traum oder Wunsch drückt man so aus: <b>würde</b> (auf Platz 2) + <b>gern</b> + … + <b>Infinitiv am Ende</b>. "
                "würde ändert sich je nach Person, der Infinitiv nicht. Der Infinitiv steht ganz am <b>Ende</b>. "
                "<b>lieber</b> ist der Komparativ von gern, <b>am liebsten</b> der Superlativ.</p>" + tab)
        simple = ["Wer wünscht sich etwas? → die passende Form: ich <b>würde</b>, du <b>würdest</b>, wir <b>würden</b>, ihr <b>würdet</b>.",
                  "Danach (oder nach dem Subjekt) kommt <b>gern</b>.",
                  "Das Verb für den Wunsch steht im Infinitiv <b>am Ende</b>: Ich würde gern im Büro <b>arbeiten</b>.",
                  "In der Ja/Nein-Frage steht würde vorn: <b>Würdest</b> du gern im Ausland leben?"]
        ex = [("Ich würde gern im Büro arbeiten.", ""), ("Würdest du gern Koch werden?", ""), ("Wir würden gern ein Haus kaufen.", ""),
              ("Am liebsten würde ich in Teilzeit arbeiten.", "")]
        mist = ["✗ Ich <b>würdest</b> gern … → ✓ Ich <b>würde</b> gern … (-st nur bei du)",
                "✗ Ich würde gern <b>arbeite</b>. → ✓ Ich würde gern <b>arbeiten</b>. (Infinitiv)",
                "✗ Ich würde gern arbeiten im Büro. → ✓ Ich würde gern im Büro <b>arbeiten</b>. (Infinitiv ans Ende)",
                "✗ Ihr <b>würden</b> … → ✓ Ihr <b>würdet</b> …"]
    else:
        rule = ("<p>A dream or wish (\"I'd like to …\") is said like this: <b>würde</b> (in position 2) + <b>gern</b> + … + <b>infinitive at the end</b>. "
                "würde changes with the person, the infinitive doesn't. The infinitive goes right at the end (<b>Ende</b>). "
                "<b>lieber</b> = rather, <b>am liebsten</b> = most of all.</p>" + tab)
        simple = ["Who has the wish? → the right form: ich <b>würde</b>, du <b>würdest</b>, wir <b>würden</b>, ihr <b>würdet</b>.",
                  "Then (or after the subject) comes <b>gern</b>.",
                  "The verb of the wish is an infinitive <b>at the end</b>: Ich würde gern im Büro <b>arbeiten</b>.",
                  "In a yes/no question würde comes first: <b>Würdest</b> du gern im Ausland leben?"]
        ex = [("Ich würde gern im Büro arbeiten.", "I'd like to work in an office."), ("Würdest du gern Koch werden?", "Would you like to become a cook?"),
              ("Wir würden gern ein Haus kaufen.", "We'd like to buy a house."), ("Am liebsten würde ich in Teilzeit arbeiten.", "Most of all I'd like to work part-time.")]
        mist = ["✗ Ich <b>würdest</b> gern … → ✓ Ich <b>würde</b> gern … (-st only with du)",
                "✗ Ich würde gern <b>arbeite</b>. → ✓ Ich würde gern <b>arbeiten</b>. (infinitive)",
                "✗ Ich würde gern arbeiten im Büro. → ✓ Ich würde gern im Büro <b>arbeiten</b>. (infinitive to the end)",
                "✗ Ihr <b>würden</b> … → ✓ Ihr <b>würdet</b> …"]
    return sections(lang, rule, simple, ex, mist)

def form(w, who_ru, who_de, who_en):
    return {"ru": f"{who_ru} → <b>{w}</b>.", "de": f"{who_de} → <b>{w}</b>.", "en": f"{who_en} → <b>{w}</b>."}

ELS = {
    "würde": form("würde", "ich, er, sie, es", "ich, er, sie, es", "ich, er, sie, es"),
    "würdest": form("würdest", "du", "du", "du"),
    "würden": form("würden", "wir, sie (они), Sie (вы)", "wir, sie (Plural), Sie", "wir, sie (they), Sie (you)"),
    "würdet": form("würdet", "ihr", "ihr", "ihr"),
    "Ende": {"ru": "würde — на 2-м месте (в вопросе первым), <b>инфинитив — в конце</b>.", "de": "würde auf Platz 2 (in der Ja/Nein-Frage vorn), <b>der Infinitiv am Ende</b>.", "en": "würde in position 2 (first in a yes/no question), <b>the infinitive at the end</b>."},
}
b = Bank()
# würde
b.pick("würde", "ich", "Ich ___ gern im Büro arbeiten.", "würde", ["würdest", "würden", "wurde"], "Я бы хотел работать в офисе.", "I'd like to work in an office.")
b.pick("würde", "er", "Mein Sohn ___ gern Koch werden.", "würde", ["würden", "würdest", "wurde"], "Мой сын хотел бы стать поваром.", "My son would like to become a cook.")
b.typ("würde", "ich", "Ich ___ gern in Teilzeit arbeiten.", "würde", "Я бы хотел работать неполный день.", "I'd like to work part-time.")
b.err("würde", "sie (Sg.)", "Meine Schwester würden gern im Tourismus arbeiten.", "würden", "würde", "Моя сестра хотела бы работать в туризме.", "My sister would like to work in tourism.")
b.pick("würde", "er", "Was ___ er gern machen? — Er würde gern reisen.", "würde", ["würdest", "würden", "wurde"], "Чем бы он хотел заниматься? — Путешествовать.", "What would he like to do? — Travel.")
b.typ("würde", "sie (Sg.)", "Meine Frau ___ gern ein Praktikum machen.", "würde", "Моя жена хотела бы пройти практику.", "My wife would like to do an internship.")
b.err("würde", "ich", "Ich würdest gern eine Ausbildung machen.", "würdest", "würde", "Я бы хотел пройти профобучение.", "I'd like to do vocational training.")
b.pick("würde", "ich", "Ich ___ gern mehr Geld verdienen.", "würde", ["würdest", "wurde", "würden"], "Я бы хотел больше зарабатывать.", "I'd like to earn more money.")
b.typ("würde", "er", "Er ___ gern in einem Team arbeiten.", "würde", "Он хотел бы работать в команде.", "He'd like to work in a team.")
b.pick("würde", "ich", "Die Personalberaterin sagt: „Ich ___ Ihnen gern helfen.“", "würde", ["würden", "würdest", "wird"], "Консультант по персоналу говорит: «Я бы с удовольствием вам помогла».", "The HR adviser says: \"I'd be glad to help you.\"")
b.pick("würde", "es", "Das Kind ___ am liebsten den ganzen Tag spielen.", "würde", ["würden", "würdest", "wurde"], "Ребёнок больше всего хотел бы играть весь день.", "The child would most like to play all day.")
# würdest
b.pick("würdest", "du", "Was ___ du gern beruflich machen?", "würdest", ["würde", "würden", "würdet"], "Кем бы ты хотел работать?", "What would you like to do for a living?")
b.typ("würdest", "du", "___ du gern im Ausland arbeiten?", "Würdest", "Ты бы хотел работать за границей?", "Would you like to work abroad?")
b.err("würdest", "du", "Würde du gern Lehrerin werden?", "Würde", "Würdest", "Ты бы хотела стать учительницей?", "Would you like to become a teacher?")
b.pick("würdest", "du", "Du ___ gern mehr Freizeit haben, oder?", "würdest", ["würde", "würdet", "wurdest"], "Ты бы хотел больше свободного времени, да?", "You'd like more free time, wouldn't you?")
b.typ("würdest", "du", "Wo ___ du am liebsten wohnen?", "würdest", "Где бы ты больше всего хотел жить?", "Where would you most like to live?")
b.pick("würdest", "du", "___ du gern mit Kindern arbeiten?", "Würdest", ["Würde", "Würden", "Würdet"], "Ты бы хотел работать с детьми?", "Would you like to work with children?")
b.err("würdest", "du", "Was würdet du gern lernen?", "würdet", "würdest", "Что бы ты хотел выучить?", "What would you like to learn?")
b.typ("würdest", "du", "Du ___ gern eine feste Stelle finden, oder?", "würdest", "Ты бы хотел найти постоянную работу, да?", "You'd like to find a permanent job, wouldn't you?")
b.pick("würdest", "du", "Welchen Beruf ___ du gern lernen?", "würdest", ["würde", "würden", "würdet"], "Какую профессию ты бы хотел освоить?", "Which trade would you like to learn?")
# würden
b.pick("würden", "wir", "Wir ___ gern ein Haus kaufen.", "würden", ["würde", "würdet", "wurden"], "Мы бы хотели купить дом.", "We'd like to buy a house.")
b.pick("würden", "sie (Pl.)", "Viele Leute ___ gern weniger arbeiten.", "würden", ["würde", "würdest", "würdet"], "Многие хотели бы меньше работать.", "Many people would like to work less.")
b.typ("würden", "Sie", "___ Sie gern in Vollzeit arbeiten?", "Würden", "Вы бы хотели работать полный день?", "Would you like to work full-time?")
b.err("würden", "sie (Pl.)", "Meine Eltern würde gern in Deutschland leben.", "würde", "würden", "Мои родители хотели бы жить в Германии.", "My parents would like to live in Germany.")
b.pick("würden", "Sie", "Was ___ Sie gern verdienen?", "würden", ["würde", "würdet", "wurden"], "Сколько бы вы хотели зарабатывать?", "What would you like to earn?")
b.typ("würden", "wir", "Wir ___ gern zusammenarbeiten.", "würden", "Мы бы хотели работать вместе.", "We'd like to work together.")
b.pick("würden", "sie (Pl.)", "Die Kinder ___ gern einen Hund haben.", "würden", ["würde", "würdet", "wurden"], "Дети хотели бы собаку.", "The children would like to have a dog.")
b.err("würden", "wir", "Wir würdet gern im Sommer an die Küste fahren.", "würdet", "würden", "Летом мы бы хотели поехать на побережье.", "In summer we'd like to go to the coast.")
b.typ("würden", "sie (Pl.)", "Meine Kollegen ___ gern früher nach Hause gehen.", "würden", "Мои коллеги хотели бы уходить домой пораньше.", "My colleagues would like to go home earlier.")
b.pick("würden", "Sie", "___ Sie lieber am Fenster oder am Gang sitzen?", "Würden", ["Würde", "Würdet", "Wurden"], "Вы бы предпочли сидеть у окна или у прохода?", "Would you rather sit by the window or the aisle?")
# würdet
b.pick("würdet", "ihr", "Was ___ ihr gern am Wochenende machen?", "würdet", ["würden", "würdest", "wurdet"], "Что бы вы хотели делать на выходных?", "What would you like to do at the weekend?")
b.typ("würdet", "ihr", "___ ihr gern mitkommen?", "Würdet", "Вы бы хотели пойти с нами?", "Would you like to come along?")
b.err("würdet", "ihr", "Ihr würden gern Urlaub machen, oder?", "würden", "würdet", "Вы бы хотели в отпуск, да?", "You'd like to go on holiday, wouldn't you?")
b.pick("würdet", "ihr", "Ihr ___ gern in einer großen Stadt wohnen, nicht wahr?", "würdet", ["würden", "würde", "würdest"], "Вы бы хотели жить в большом городе, правда?", "You'd like to live in a big city, wouldn't you?")
b.typ("würdet", "ihr", "Wo ___ ihr gern Urlaub machen?", "würdet", "Где бы вы хотели провести отпуск?", "Where would you like to go on holiday?")
b.pick("würdet", "ihr", "___ ihr gern ein Praktikum machen?", "Würdet", ["Würden", "Würdest", "Wurdet"], "Вы бы хотели пройти практику?", "Would you like to do an internship?")
b.err("würdet", "ihr", "Würdest ihr gern Deutsch studieren?", "Würdest", "Würdet", "Вы бы хотели изучать немецкий в университете?", "Would you like to study German at university?")
b.typ("würdet", "ihr", "Was ___ ihr gern essen?", "würdet", "Что бы вы хотели поесть?", "What would you like to eat?")
b.pick("würdet", "ihr", "Ihr ___ am liebsten jeden Tag schwimmen gehen.", "würdet", ["würden", "würde", "würdest"], "Вы бы больше всего хотели каждый день ходить плавать.", "You'd most like to go swimming every day.")
# Ende
b.order("Ende", "würde … Infinitiv", "Mein Traum: im Büro arbeiten.", "Ich würde gern im Büro arbeiten.", "Моя мечта — работать в офисе. — Я бы хотел работать в офисе.", "My dream: working in an office. — I'd like to work in an office.", ["Im Büro würde ich gern arbeiten."])
b.order("Ende", "würde … Infinitiv", "Ihr Wunsch: eine Ausbildung machen.", "Sie würde gern eine Ausbildung machen.", "Её желание — пройти обучение. — Она хотела бы пройти профобучение.", "Her wish: doing vocational training. — She'd like to do vocational training.")
b.order("Ende", "Würdest … Infinitiv?", "Im Ausland leben?", "Würdest du gern im Ausland leben?", "Жить за границей? — Ты бы хотел жить за границей?", "Living abroad? — Would you like to live abroad?")
b.order("Ende", "würde … Infinitiv", "Unser Traum: ein Haus.", "Wir würden gern ein Haus kaufen.", "Наша мечта — дом. — Мы бы хотели купить дом.", "Our dream: a house. — We'd like to buy a house.")
b.order("Ende", "würde … Infinitiv", "Sein Wunsch: weniger arbeiten.", "Er würde gern in Teilzeit arbeiten.", "Его желание — меньше работать. — Он хотел бы работать неполный день.", "His wish: working less. — He'd like to work part-time.")
b.order("Ende", "W-Frage + würde", "Frag nach dem Wunsch.", "Was würdest du gern machen?", "Спроси о желании. — Что бы ты хотел делать?", "Ask about the wish. — What would you like to do?")
b.order("Ende", "würde lieber", "Kino? — Nein, …", "Ich würde lieber zu Hause bleiben.", "В кино? — Нет, я бы лучше остался дома.", "Cinema? — No, I'd rather stay at home.", ["Lieber würde ich zu Hause bleiben."])
b.order("Ende", "Würden Sie … ?", "Im Vorstellungsgespräch:", "Würden Sie gern bei uns arbeiten?", "На собеседовании: — Вы бы хотели у нас работать?", "In the job interview: — Would you like to work for us?")
b.order("Ende", "am liebsten", "Dein Traumberuf?", "Am liebsten würde ich Koch werden.", "Профессия твоей мечты? — Больше всего мне хотелось бы стать поваром.", "Your dream job? — Most of all I'd like to become a cook.", ["Ich würde am liebsten Koch werden."])
b.typ("Ende", "würde … Infinitiv", "Ich würde gern eine Stelle als Verkäufer ___. (finden)", "finden", "Я бы хотел найти место продавца.", "I'd like to find a job as a sales assistant.")
b.typ("Ende", "würde … Infinitiv", "Sie würde gern mehr Zeit mit ihrer Familie ___. (verbringen)", "verbringen", "Она хотела бы проводить больше времени с семьёй.", "She'd like to spend more time with her family.")

RULE = {"b": {l: body(l) for l in ("ru", "de", "en")}, "ex": "Ich würde gern im Büro arbeiten. · Würdest du gern …?", "els": ELS, "tasks": b.tasks}
