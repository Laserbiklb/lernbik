# A1.8.1 Pronomen im Akkusativ
from _lib import rule, note, table

ELS = {
 "mich": note("ich → <b>mich</b>, du → <b>dich</b>: Er ruft <b>mich</b> an. Ich liebe <b>dich</b>.", "ich → <b>mich</b>, du → <b>dich</b>.", "ich → <b>mich</b>, du → <b>dich</b>: Er ruft <b>mich</b> an. Ich liebe <b>dich</b>."),
 "ihn": note("er → <b>ihn</b> (!), sie → sie, es → es: Der Film? Ich finde <b>ihn</b> gut.", "er → <b>ihn</b>, sie → sie, es → es.", "er → <b>ihn</b> (!), sie → sie, es → es: Der Film? Ich finde <b>ihn</b> gut."),
 "euch": note("wir → <b>uns</b>, ihr → <b>euch</b>: Er besucht <b>uns</b>. Ich sehe <b>euch</b> morgen.", "wir → uns, ihr → <b>euch</b>.", "wir → <b>uns</b>, ihr → <b>euch</b>: Er besucht <b>uns</b>. Ich sehe <b>euch</b> morgen."),
 "Sie": note("sie (они) → sie, Sie (вежливо) → <b>Sie</b> — не меняются.", "sie (Plural) → sie, <b>Sie</b> → Sie.", "sie (they) → sie, Sie (polite) → <b>Sie</b> — no change."),
}
T = """
P|mich|ich → mich|Rufst du ___ morgen an?|mich|mir;ich;mein|Ты мне завтра позвонишь?|Will you call me tomorrow?
P|mich|du → dich|Ich liebe ___.|dich|dir;du;dein|Я тебя люблю.|I love you.
T|mich|ich → mich|Besuchst du ___ am Wochenende? (ich)|mich||Навестишь меня на выходных?|Will you visit me at the weekend?
E|mich|du → dich|Ich verstehe dir nicht.|dir|dich|Я тебя не понимаю.|I don't understand you.
P|mich|du → dich|Ich hole ___ um acht ab.|dich|dir;du;deine|Я заберу тебя в восемь.|I'll pick you up at eight.
T|mich|du → dich|Ich frage ___ etwas. (du)|dich||Я спрошу тебя кое о чём.|I'll ask you something.
O|mich|ich → mich|kennen — du — ich?|Kennst du mich?||Знать — ты — я? — Ты меня знаешь?|Know — you — me? — Do you know me?
E|mich|ich → mich|Bitte ruf mir heute Abend an.|mir|mich|Позвони мне, пожалуйста, сегодня вечером.|Please call me this evening.
P|mich|ich → mich|Der Hund mag ___ nicht.|mich|mir;ich;meinen|Собака меня не любит.|The dog doesn't like me.
T|mich|ich → mich|Siehst du ___? Ich bin hier! (ich)|mich||Ты меня видишь? Я здесь!|Can you see me? I'm here!
O|mich|du → dich|abholen — ich — du — morgen|Ich hole dich morgen ab.|Morgen hole ich dich ab.|Забрать — я — ты — завтра. — Я заберу тебя завтра.|Pick up — I — you — tomorrow. — I'll pick you up tomorrow.
P|mich|du → dich|Wir besuchen ___ bald.|dich|dir;du;deinen|Мы скоро тебя навестим.|We'll visit you soon.
P|ihn|er → ihn|Der Rock ist schön. Ich kaufe ___.|ihn|er;ihm;es|Юбка красивая. Я её куплю.|The skirt is nice. I'll buy it.
P|ihn|sie → sie|Die Jacke ist toll. Ich nehme ___.|sie|ihr;ihn;es|Куртка классная. Я её возьму.|The jacket is great. I'll take it.
T|ihn|es → es|Das Buch ist gut. Ich lese ___ gerade. (es)|es||Книга хорошая. Я её сейчас читаю.|The book is good. I'm reading it at the moment.
E|ihn|er → ihn|Der Kaffee ist kalt. Ich trinke er nicht.|er|ihn|Кофе холодный. Я его не буду пить.|The coffee is cold. I won't drink it.
P|ihn|er → ihn|Kennst du Tom? — Ja, ich kenne ___ gut.|ihn|er;ihm;sein|Ты знаешь Тома? — Да, хорошо знаю.|Do you know Tom? — Yes, I know him well.
T|ihn|er → ihn|Wo ist mein Schlüssel? Ich finde ___ nicht. (er)|ihn||Где мой ключ? Я не могу его найти.|Where's my key? I can't find it.
O|ihn|sie → sie|anrufen — ich — Maria — heute|Ich rufe sie heute an.|Heute rufe ich sie an.|Позвонить — я — Мария — сегодня. — Я позвоню ей сегодня.|Call — I — Maria — today. — I'll call her today.
E|ihn|er → ihn|Der Film ist super. Hast du ihm gesehen?|ihm|ihn|Фильм супер. Ты его видел?|The film is great. Have you seen it?
P|ihn|sie → sie|Wo ist die Brille? Ich brauche ___.|sie|ihr;ihn;es|Где очки? Они мне нужны.|Where are the glasses? I need them.
T|ihn|er → ihn|Wie findest du den Pullover? — Ich finde ___ schön. (er)|ihn||Как тебе свитер? — По-моему, красивый.|What do you think of the jumper? — I think it's nice.
O|ihn|er → ihn|besuchen — wir — Opa — morgen|Wir besuchen ihn morgen.|Morgen besuchen wir ihn.|Навестить — мы — дедушка — завтра. — Мы навестим его завтра.|Visit — we — Grandpa — tomorrow. — We'll visit him tomorrow.
P|ihn|es → es|Das Auto ist alt. Wir verkaufen ___.|es|ihn;sie;ihm|Машина старая. Мы её продаём.|The car is old. We're selling it.
P|ihn|er → ihn|Mein Bruder hat Geburtstag. Ich rufe ___ an.|ihn|ihm;er;sein|У брата день рождения. Я ему позвоню.|It's my brother's birthday. I'll call him.
P|euch|wir → uns|Unsere Oma besucht ___ am Sonntag.|uns|wir;unser;ihr|Бабушка навещает нас в воскресенье.|Our grandma visits us on Sunday.
P|euch|ihr → euch|Ich sehe ___ morgen im Kurs.|euch|ihr;euer;eure|Увидимся завтра на курсе.|I'll see you (all) tomorrow in the course.
T|euch|wir → uns|Kannst du ___ zum Bahnhof bringen? (wir)|uns||Ты можешь отвезти нас на вокзал?|Can you take us to the station?
E|euch|ihr → euch|Ich lade ihr zu meiner Party ein.|ihr|euch|Я приглашаю вас на свою вечеринку.|I'm inviting you (all) to my party.
P|euch|wir → uns|Der Lehrer fragt ___ viel.|uns|wir;unser;unsere|Учитель нас много спрашивает.|The teacher asks us a lot.
T|euch|ihr → euch|Kinder, ich hole ___ um drei ab. (ihr)|euch||Дети, я заберу вас в три.|Kids, I'll pick you up at three.
O|euch|wir → uns|verstehen — du — wir?|Verstehst du uns?||Понимать — ты — мы? — Ты нас понимаешь?|Understand — you — us? — Do you understand us?
E|euch|wir → uns|Bitte besucht wir bald!|wir|uns|Пожалуйста, навестите нас скоро!|Please visit us soon!
P|euch|ihr → euch|Wir vermissen ___ sehr!|euch|ihr;euer;eure|Мы очень по вам скучаем!|We miss you (all) very much!
T|euch|wir → uns|Ruft ___ bitte an! (wir)|uns||Позвоните нам, пожалуйста!|Please call us!
O|euch|ihr → euch|einladen — wir — ihr — zum Essen|Wir laden euch zum Essen ein.||Пригласить — мы — вы — на обед. — Мы приглашаем вас на обед.|Invite — we — you (all) — to dinner. — We're inviting you to dinner.
P|euch|wir → uns|Kennt ihr ___ noch?|uns|wir;unser;ihr|Вы нас ещё помните?|Do you still remember us?
P|Sie|Sie → Sie|Ich rufe ___ morgen an, Herr Wolf.|Sie|Ihnen;Ihr;Ihre|Я позвоню вам завтра, господин Вольф.|I'll call you tomorrow, Mr Wolf.
P|Sie|sie → sie|Die Kinder sind im Garten. Ich sehe ___.|sie|ihnen;ihr;euch|Дети в саду. Я их вижу.|The children are in the garden. I can see them.
T|Sie|Sie → Sie|Darf ich ___ etwas fragen, Frau Kern? (Sie)|Sie||Можно вас кое о чём спросить, госпожа Керн?|May I ask you something, Mrs Kern?
E|Sie|Sie → Sie|Wir besuchen Ihnen nächste Woche, Frau Bauer.|Ihnen|Sie|Мы навестим вас на следующей неделе, госпожа Бауэр.|We'll visit you next week, Mrs Bauer.
P|Sie|sie → sie|Die Schuhe sind bequem. Ich kaufe ___.|sie|ihnen;ihn;es|Туфли удобные. Я их куплю.|The shoes are comfortable. I'll buy them.
T|Sie|sie → sie|Meine Eltern wohnen in Kiew. Ich besuche ___ im Sommer. (sie, Plural)|sie||Мои родители живут в Киеве. Летом я их навещу.|My parents live in Kyiv. I'll visit them in the summer.
O|Sie|Sie → Sie|verstehen — ich — Sie — nicht|Ich verstehe Sie nicht.||Понимать — я — вы — не. — Я вас не понимаю.|Understand — I — you — not. — I don't understand you.
E|Sie|sie → sie|Die Blumen sind schön. Ich gieße ihnen jeden Tag.|ihnen|sie|Цветы красивые. Я поливаю их каждый день.|The flowers are lovely. I water them every day.
P|Sie|Sie → Sie|Kann ich ___ zum Bahnhof bringen, Herr Doktor?|Sie|Ihnen;Ihr;Ihre|Можно отвезти вас на вокзал, доктор?|Can I take you to the station, doctor?
T|Sie|sie → sie|Wo sind die Schlüssel? Ich suche ___. (sie)|sie||Где ключи? Я их ищу.|Where are the keys? I'm looking for them.
O|Sie|sie → sie|abholen — ich — die Kinder — um vier|Ich hole sie um vier ab.|Um vier hole ich sie ab.|Забрать — я — дети — в четыре. — Я заберу их в четыре.|Pick up — I — the children — at four. — I'll pick them up at four.
P|Sie|Sie → Sie|Wir informieren ___ per E-Mail.|Sie|Ihnen;Ihr;Ihre|Мы сообщим вам по электронной почте.|We'll let you know by email.
T|Sie|Sie → Sie|Ich höre ___ nicht gut, bitte sprechen Sie lauter. (Sie)|Sie||Я вас плохо слышу, говорите, пожалуйста, громче.|I can't hear you well, please speak louder.
"""
TAB = lambda h: table(["Nom", "Akk"], [["ich / du", "<b>mich</b> / <b>dich</b>"], ["er / sie / es", "<b>ihn</b> / sie / es"], ["wir / ihr", "<b>uns</b> / <b>euch</b>"], ["sie / Sie", "sie / <b>Sie</b>"]])
def B(lang):
    if lang == "ru":
        return ("<p>Akkusativ отвечает на вопрос <b>кого? что?</b> (wen? was?). Местоимения: mich, dich, ihn, sie, es, uns, euch, sie, Sie. "
                "Главное запомнить: er → <b>ihn</b>; sie, es, sie, Sie не меняются. Для вещей тоже: der Rock → <b>ihn</b>, die Jacke → sie, das Buch → es.</p>" + TAB(None),
                ["Кого? Что? → Akkusativ: mich, dich, ihn …", "er → <b>ihn</b> (и для вещей мужского рода: der Film → ihn).", "Не путай с Dativ: mich ≠ mir, dich ≠ dir, ihn ≠ ihm.", "anrufen, besuchen, sehen, kennen, lieben, fragen, abholen → Akkusativ."],
                [("Ich rufe dich an.", "Я тебе позвоню."), ("Er besucht uns.", "Он нас навещает."), ("Der Film? Ich finde ihn gut.", "Фильм? По-моему, хороший."), ("Ich verstehe Sie nicht.", "Я вас не понимаю.")],
                ["✗ Ich verstehe <b>dir</b> nicht → ✓ <b>dich</b>", "✗ ruf <b>mir</b> an → ✓ ruf <b>mich</b> an", "✗ Hast du <b>ihm</b> gesehen? (den Film) → ✓ <b>ihn</b>", "✗ Wir besuchen <b>Ihnen</b> → ✓ <b>Sie</b>"])
    if lang == "de":
        return ("<p>Akkusativ: <b>Wen? Was?</b> Pronomen: mich, dich, ihn, sie, es, uns, euch, sie, Sie. Nur er → <b>ihn</b> ändert sich stark; sie, es, sie, Sie bleiben. Auch für Sachen: der Rock → ihn.</p>" + TAB(None),
                ["Wen? Was? → Akkusativ.", "er → <b>ihn</b>.", "mich ≠ mir, dich ≠ dir, ihn ≠ ihm.", "anrufen, besuchen, sehen, kennen, fragen, abholen → Akkusativ."],
                [("Ich rufe dich an.", ""), ("Er besucht uns.", ""), ("Der Film? Ich finde ihn gut.", ""), ("Ich verstehe Sie nicht.", "")],
                ["✗ Ich verstehe <b>dir</b> nicht → ✓ <b>dich</b>", "✗ ruf <b>mir</b> an → ✓ ruf <b>mich</b> an", "✗ Hast du <b>ihm</b> gesehen? (den Film) → ✓ <b>ihn</b>", "✗ Wir besuchen <b>Ihnen</b> → ✓ <b>Sie</b>"])
    return ("<p>The accusative answers <b>whom? what?</b> (wen? was?). Pronouns: mich, dich, ihn, sie, es, uns, euch, sie, Sie. "
            "The key one: er → <b>ihn</b>; sie, es, sie, Sie stay the same. Things too: der Rock → <b>ihn</b>, die Jacke → sie, das Buch → es.</p>" + TAB(None),
            ["Whom? What? → accusative: mich, dich, ihn …", "er → <b>ihn</b> (also for masculine things: der Film → ihn).", "Don't mix with the dative: mich ≠ mir, dich ≠ dir, ihn ≠ ihm.", "anrufen, besuchen, sehen, kennen, lieben, fragen, abholen → accusative."],
            [("Ich rufe dich an.", "I'll call you."), ("Er besucht uns.", "He visits us."), ("Der Film? Ich finde ihn gut.", "The film? I think it's good."), ("Ich verstehe Sie nicht.", "I don't understand you.")],
            ["✗ Ich verstehe <b>dir</b> nicht → ✓ <b>dich</b>", "✗ ruf <b>mir</b> an → ✓ ruf <b>mich</b> an", "✗ Hast du <b>ihm</b> gesehen? (the film) → ✓ <b>ihn</b>", "✗ Wir besuchen <b>Ihnen</b> → ✓ <b>Sie</b>"])

RULE = rule(ELS, T, "Ich rufe dich an. · Er besucht uns.", {l: B(l) for l in ("ru", "de", "en")})
