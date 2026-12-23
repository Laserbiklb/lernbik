# A1.8.0 Modalverb sollen
from _lib import rule, note, table

ELS = {
 "soll": note("Формы: ich / er / sie / man <b>soll</b>, du <b>sollst</b>, wir / sie / Sie <b>sollen</b>, ihr <b>sollt</b>.", "ich / er <b>soll</b>, du sollst, wir sollen, ihr sollt.", "Forms: ich / er / sie / man <b>soll</b>, du <b>sollst</b>, wir / sie / Sie <b>sollen</b>, ihr <b>sollt</b>."),
 "Infinitiv": note("sollen на 2-м месте, <b>Infinitiv</b> — в конце: Sie sollen viel <b>trinken</b>.", "sollen auf Position 2, <b>Infinitiv</b> am Ende.", "sollen in position 2, the <b>Infinitiv</b> at the end: Sie sollen viel <b>trinken</b>."),
 "sagt": note("Чужое указание или совет (врач, начальник, мама): Der Arzt <b>sagt</b>, ich soll im Bett bleiben.", "Auftrag oder Rat von einer anderen Person: Der Arzt <b>sagt</b>, ich soll …", "Someone else's instruction or advice (doctor, boss, mum): Der Arzt <b>sagt</b>, ich soll im Bett bleiben."),
 "Soll ich": note("Предложить помощь / спросить, что делать → <b>Soll ich</b> …? Soll ich dir helfen?", "Angebot / Frage nach einem Auftrag → <b>Soll ich</b> …?", "Offering help / asking what to do → <b>Soll ich</b> …? Soll ich dir helfen?"),
}
T = """
P|soll|ich soll|Ich ___ heute zum Arzt gehen.|soll|sollt;sollen;sollst|Мне нужно (велено) сегодня пойти к врачу.|I'm supposed to go to the doctor today.
P|soll|du sollst|Du ___ mehr Obst essen.|sollst|soll;sollt;sollen|Тебе следует есть больше фруктов.|You should eat more fruit.
T|soll|er soll|Mein Mann ___ weniger arbeiten. (sollen)|soll||Моему мужу нужно меньше работать.|My husband is supposed to work less.
E|soll|wir sollen|Wir sollt um acht Uhr da sein.|sollt|sollen|Нам надо быть там в восемь.|We're supposed to be there at eight.
P|soll|ihr sollt|Kinder, ihr ___ leise sein!|sollt|sollen;soll;sollst|Дети, ведите себя тихо!|Kids, you're supposed to be quiet!
T|soll|Sie sollen|Sie ___ dreimal am Tag eine Tablette nehmen. (sollen)|sollen||Вам нужно принимать таблетку три раза в день.|You should take one tablet three times a day.
O|soll|sie soll|Anna — morgen — früher kommen|Anna soll morgen früher kommen.|Morgen soll Anna früher kommen.|Анна — завтра — прийти раньше. — Анне нужно прийти завтра пораньше.|Anna — tomorrow — come earlier. — Anna is supposed to come earlier tomorrow.
E|soll|er soll|Der Patient sollt viel schlafen.|sollt|soll|Пациенту нужно много спать.|The patient should sleep a lot.
P|soll|man soll|Man ___ nicht so viel Zucker essen.|soll|sollt;sollst;sollen|Не стоит есть так много сахара.|You shouldn't eat so much sugar.
T|soll|du sollst|Du ___ deine Mutter anrufen. (sollen)|sollst||Тебе нужно позвонить маме.|You're supposed to call your mother.
P|soll|sie sollen|Die Schüler ___ die Hausaufgaben machen.|sollen|soll;sollt;sollst|Ученикам нужно сделать домашнее задание.|The pupils are supposed to do their homework.
O|soll|wir sollen|wir — morgen — das Buch mitbringen|Wir sollen morgen das Buch mitbringen.|Morgen sollen wir das Buch mitbringen.;Wir sollen das Buch morgen mitbringen.|Мы — завтра — принести книгу. — Нам нужно завтра принести книгу.|We — tomorrow — bring the book. — We're supposed to bring the book tomorrow.
T|soll|ich soll|Was ___ ich jetzt machen? (sollen)|soll||Что мне теперь делать?|What am I supposed to do now?
P|Infinitiv|Infinitiv am Ende|Sie sollen viel Wasser ___.|trinken|trinkt;getrunken;trinke|Вам нужно пить много воды.|You should drink a lot of water.
P|Infinitiv|Infinitiv am Ende|Du sollst nicht so spät ___.|schlafen gehen|gehst schlafen;schläfst;geschlafen|Тебе не стоит так поздно ложиться.|You shouldn't go to bed so late.
T|Infinitiv|Infinitiv am Ende|Ihr sollt das Zimmer ___. (aufräumen)|aufräumen||Вам нужно убрать комнату.|You're supposed to tidy the room.
E|Infinitiv|Infinitiv am Ende|Er soll morgen um sieben aufsteht.|aufsteht|aufstehen|Ему нужно завтра встать в семь.|He's supposed to get up at seven tomorrow.
O|Infinitiv|Infinitiv am Ende|sollen — du — mehr — Sport machen|Du sollst mehr Sport machen.||Следует — ты — больше — заниматься спортом. — Тебе следует больше заниматься спортом.|Should — you — more — do sport. — You should do more sport.
P|Infinitiv|Infinitiv am Ende|Wir sollen den Text ___.|lesen|lest;liest;gelesen|Нам нужно прочитать текст.|We're supposed to read the text.
T|Infinitiv|Infinitiv am Ende|Sie sollen nicht ___. (rauchen)|rauchen||Вам не следует курить.|You shouldn't smoke.
E|Infinitiv|Infinitiv am Ende|Ich soll die Tabletten vor dem Essen nimmt.|nimmt|nehmen|Мне нужно принимать таблетки перед едой.|I'm supposed to take the tablets before meals.
O|Infinitiv|Infinitiv am Ende|sollen — wir — leise — sprechen|Wir sollen leise sprechen.||Следует — мы — тихо — говорить. — Нам нужно говорить тихо.|Should — we — quietly — speak. — We're supposed to speak quietly.
P|Infinitiv|Infinitiv am Ende|Du sollst im Bett ___.|bleiben|bleibst;geblieben;bleibe|Тебе нужно оставаться в постели.|You're supposed to stay in bed.
T|Infinitiv|Infinitiv am Ende|Ihr sollt die Tür ___. (zumachen)|zumachen||Вам нужно закрыть дверь.|You're supposed to close the door.
P|Infinitiv|Infinitiv am Ende|Er soll seine Mutter ___.|besuchen|besucht;besuchst;besuche|Ему нужно навестить маму.|He's supposed to visit his mother.
P|sagt|Auftrag|Der Arzt sagt, ich ___ viel schlafen.|soll|sollst;sollt;sollen|Врач говорит, мне нужно много спать.|The doctor says I should sleep a lot.
P|sagt|Auftrag|Die Chefin sagt, wir ___ heute länger bleiben.|sollen|sollt;soll;sollst|Начальница говорит, нам нужно сегодня задержаться.|The boss says we're supposed to stay later today.
T|sagt|Auftrag|Mama sagt, du ___ dein Zimmer aufräumen. (sollen)|sollst||Мама говорит, тебе нужно убрать комнату.|Mum says you're supposed to tidy your room.
E|sagt|Auftrag|Der Lehrer sagt, ihr sollen die Seite 20 lesen.|sollen|sollt|Учитель говорит, вам нужно прочитать страницу 20.|The teacher says you're supposed to read page 20.
O|sagt|Auftrag|Der Arzt: „Bleiben Sie im Bett!“ — ich|Ich soll im Bett bleiben.||Врач: «Оставайтесь в постели!» — я. — Мне нужно оставаться в постели.|The doctor: "Stay in bed!" — I. — I'm supposed to stay in bed.
P|sagt|Auftrag|Der Arzt ___, ich soll keinen Kaffee trinken.|sagt|soll;sagst;sagen|Врач говорит, мне нельзя пить кофе.|The doctor says I shouldn't drink coffee.
T|sagt|Auftrag|Tom sagt, wir ___ ihn anrufen. (sollen)|sollen||Том говорит, нам нужно ему позвонить.|Tom says we're supposed to call him.
O|sagt|Auftrag|Die Lehrerin: „Lernt die Wörter!“ — wir|Wir sollen die Wörter lernen.||Учительница: «Учите слова!» — мы. — Нам нужно учить слова.|The teacher: "Learn the words!" — we. — We're supposed to learn the words.
E|sagt|Auftrag|Der Chef sagt, Sie soll morgen anrufen.|soll|sollen|Шеф говорит, вам нужно позвонить завтра.|The boss says you're supposed to call tomorrow.
P|sagt|Auftrag|Meine Mutter sagt, ich ___ eine Jacke anziehen.|soll|sollt;sollst;sollen|Мама говорит, мне нужно надеть куртку.|My mother says I should put on a jacket.
O|sagt|Auftrag|Der Arzt: „Nehmen Sie die Tabletten!“ — Sie|Sie sollen die Tabletten nehmen.||Врач: «Принимайте таблетки!» — вы. — Вам нужно принимать таблетки.|The doctor: "Take the tablets!" — you. — You're supposed to take the tablets.
T|sagt|Auftrag|Der Trainer sagt, ihr ___ pünktlich sein. (sollen)|sollt||Тренер говорит, вам нужно быть вовремя.|The coach says you're supposed to be on time.
P|sagt|Auftrag|Die Ärztin sagt, er ___ nicht Fußball spielen.|soll|sollt;sollst;sollen|Врач говорит, ему нельзя играть в футбол.|The doctor says he shouldn't play football.
P|Soll ich|Soll ich …?|___ ich dir helfen?|Soll|Sollst;Sollt;Sollen|Тебе помочь?|Shall I help you?
P|Soll ich|Soll ich …?|Soll ich das Fenster ___?|aufmachen|aufmache;machst auf;aufgemacht|Мне открыть окно?|Shall I open the window?
T|Soll ich|Soll ich …?|___ ich dich morgen abholen? (sollen)|Soll||Мне забрать тебя завтра?|Shall I pick you up tomorrow?
E|Soll ich|Soll ich …?|Sollst ich Kaffee kochen?|Sollst|Soll|Мне сварить кофе?|Shall I make coffee?
O|Soll ich|Soll ich …?|Angebot: ich — das Essen — bezahlen|Soll ich das Essen bezahlen?||Предложение: я — еду — оплатить. — Мне оплатить еду?|Offer: I — the meal — pay. — Shall I pay for the meal?
P|Soll ich|Sollen wir …?|___ wir ins Kino gehen?|Sollen|Sollt;Soll;Sollst|Пойдём в кино?|Shall we go to the cinema?
T|Soll ich|Soll ich …?|Soll ich das Licht ___? (ausmachen)|ausmachen||Мне выключить свет?|Shall I turn off the light?
O|Soll ich|Sollen wir …?|Vorschlag: wir — eine Pause — machen|Sollen wir eine Pause machen?||Предложение: мы — перерыв — сделать. — Сделаем перерыв?|Suggestion: we — a break — take. — Shall we take a break?
E|Soll ich|Soll ich …?|Soll ich dir das Buch gebe?|gebe|geben|Мне дать тебе книгу?|Shall I give you the book?
P|Soll ich|Soll ich …?|Wann ___ ich kommen?|soll|sollst;sollt;sollen|Когда мне прийти?|When should I come?
T|Soll ich|Soll ich …?|Was ___ ich mitbringen? (sollen)|soll||Что мне принести?|What should I bring?
P|Soll ich|Soll ich …?|Soll ich dir ein Taxi ___?|rufen|rufe;rufst;gerufen|Тебе вызвать такси?|Shall I call you a taxi?
"""
TAB = lambda h: table(["", "sollen"], [["ich / er / sie / es / man", "<b>soll</b>"], ["du", "<b>sollst</b>"], ["wir / sie / Sie", "<b>sollen</b>"], ["ihr", "<b>sollt</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p><b>sollen</b> = «нужно, следует» — но по <b>чужому</b> указанию или совету (врач, учитель, мама). Сравни: müssen — надо по необходимости, sollen — кто-то так сказал. "
                "sollen на 2-м месте, <b>Infinitiv</b> в конце. <b>Soll ich</b> …? — предложить помощь: Soll ich dir helfen?</p>" + TAB(None),
                ["Кто-то велел / посоветовал → <b>sollen</b>: Der Arzt sagt, ich <b>soll</b> viel trinken.", "ich soll, er soll — без -t.", "Второй глагол — в конце: … viel <b>trinken</b>.", "Предложить помощь: <b>Soll ich</b> …? Предложить вместе: <b>Sollen wir</b> …?"],
                [("Sie sollen viel trinken.", "Вам нужно много пить."), ("Der Arzt sagt, ich soll im Bett bleiben.", "Врач говорит, мне нужно лежать."), ("Soll ich dir helfen?", "Тебе помочь?"), ("Sollen wir ins Kino gehen?", "Пойдём в кино?")],
                ["✗ er <b>sollt</b> → ✓ er <b>soll</b>", "✗ ihr <b>sollen</b> → ✓ ihr <b>sollt</b>", "✗ … um sieben <b>aufsteht</b> → ✓ <b>aufstehen</b>", "✗ <b>Sollst</b> ich …? → ✓ <b>Soll</b> ich …?"])
    if lang == "de":
        return ("<p><b>sollen</b> = Auftrag oder Rat von einer <b>anderen</b> Person (Arzt, Lehrer, Mutter). müssen = Notwendigkeit, sollen = jemand sagt es. "
                "Position 2, <b>Infinitiv</b> am Ende. <b>Soll ich</b> …? = Angebot.</p>" + TAB(None),
                ["Jemand sagt es → <b>sollen</b>.", "ich soll, er soll — ohne -t.", "Infinitiv am Ende.", "<b>Soll ich</b> …? / <b>Sollen wir</b> …?"],
                [("Sie sollen viel trinken.", ""), ("Der Arzt sagt, ich soll im Bett bleiben.", ""), ("Soll ich dir helfen?", ""), ("Sollen wir ins Kino gehen?", "")],
                ["✗ er <b>sollt</b> → ✓ er <b>soll</b>", "✗ ihr <b>sollen</b> → ✓ ihr <b>sollt</b>", "✗ … um sieben <b>aufsteht</b> → ✓ <b>aufstehen</b>", "✗ <b>Sollst</b> ich …? → ✓ <b>Soll</b> ich …?"])
    return ("<p><b>sollen</b> = \"should, be supposed to\" — because <b>someone else</b> said so (doctor, teacher, mum). Compare: müssen — it's necessary; sollen — someone told you to. "
            "sollen in position 2, the <b>Infinitiv</b> at the end. <b>Soll ich</b> …? — offering help: Soll ich dir helfen?</p>" + TAB(None),
            ["Someone told you / advised you → <b>sollen</b>: Der Arzt sagt, ich <b>soll</b> viel trinken.", "ich soll, er soll — no -t.", "The second verb goes at the end: … viel <b>trinken</b>.", "Offering help: <b>Soll ich</b> …? Suggesting: <b>Sollen wir</b> …?"],
            [("Sie sollen viel trinken.", "You should drink a lot."), ("Der Arzt sagt, ich soll im Bett bleiben.", "The doctor says I should stay in bed."), ("Soll ich dir helfen?", "Shall I help you?"), ("Sollen wir ins Kino gehen?", "Shall we go to the cinema?")],
            ["✗ er <b>sollt</b> → ✓ er <b>soll</b>", "✗ ihr <b>sollen</b> → ✓ ihr <b>sollt</b>", "✗ … um sieben <b>aufsteht</b> → ✓ <b>aufstehen</b>", "✗ <b>Sollst</b> ich …? → ✓ <b>Soll</b> ich …?"])

RULE = rule(ELS, T, "Sie sollen viel trinken.", {l: B(l) for l in ("ru", "de", "en")})
