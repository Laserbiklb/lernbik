# A1.6.0 Imperativ
from _lib import rule, note, table

ELS = {
 "du": note("<b>du</b>-форма: убираем du и -st: du kommst → <b>Komm!</b> e → i остаётся: du nimmst → <b>Nimm!</b>, но a → ä нет: <b>Fahr!</b>", "<b>du</b>: du kommst → Komm! du nimmst → Nimm! aber: Fahr! (kein ä)", "<b>du</b> form: drop du and -st: du kommst → <b>Komm!</b> e → i stays: du nimmst → <b>Nimm!</b>, but no a → ä: <b>Fahr!</b>"),
 "ihr": note("<b>ihr</b>-форма: убираем ihr: ihr kommt → <b>Kommt!</b>", "<b>ihr</b>: ihr kommt → Kommt!", "<b>ihr</b> form: drop ihr: ihr kommt → <b>Kommt!</b>"),
 "Kommen Sie": note("Вежливо: глагол + <b>Sie</b>: <b>Kommen Sie</b>! Setzen Sie sich!", "Höflich: Verb + Sie: <b>Kommen Sie</b>!", "Polite: verb + <b>Sie</b>: <b>Kommen Sie</b>! Setzen Sie sich!"),
 "Präfix": note("Отделяемая приставка — в конец: aufmachen → <b>Mach</b> das Fenster <b>auf</b>!", "Trennbare Verben: Präfix ans Ende: <b>Mach</b> das Fenster <b>auf</b>!", "Separable prefix goes to the end: aufmachen → <b>Mach</b> das Fenster <b>auf</b>!"),
}
T = """
P|du|du|___ bitte her!|Komm|Kommst;Kommt;Kommen|Иди сюда, пожалуйста!|Come here, please!
P|du|du|Tim, ___ bitte leise!|Sei|Bist;Seid;Sein|Тим, тише, пожалуйста!|Tim, be quiet, please!
T|du|du|___ doch noch ein Stück Kuchen! (nehmen, du)|Nimm||Возьми ещё кусочек пирога!|Have another piece of cake!
E|du|du|Machst die Tür zu!|Machst|Mach|Закрой дверь!|Close the door!
P|du|du|___ den Text, bitte! (lesen, du)|Lies|Lese;Liest;Les|Прочитай текст, пожалуйста!|Read the text, please!
T|du|du|___ langsam! (fahren, du)|Fahr|Fahre|Езжай медленно!|Drive slowly!
O|du|du|du: warten — bitte — kurz|Warte bitte kurz!|Bitte warte kurz!|Ты: подождать — пожалуйста — немного. — Подожди немного!|You: wait — please — a moment. — Wait a moment, please!
E|du|du|Gibst mir bitte das Salz!|Gibst|Gib|Дай мне соль, пожалуйста!|Pass me the salt, please!
P|du|du|___ mir bitte!|Hilf|Helf;Hilfst;Helft|Помоги мне, пожалуйста!|Help me, please!
T|du|du|___ nicht so viel! (essen, du)|Iss||Не ешь так много!|Don't eat so much!
P|du|du|Lisa, ___ mal, da ist Tom!|Schau|Schaust;Schaut;Schauen|Лиза, смотри, вон Том!|Lisa, look, there's Tom!
O|du|du|du: trinken — mehr — Wasser|Trink mehr Wasser!||Ты: пить — больше — воды. — Пей больше воды!|You: drink — more — water. — Drink more water!
T|du|du|___ mich morgen an! (anrufen, du)|Ruf|Rufe|Позвони мне завтра!|Call me tomorrow!
P|ihr|ihr|Kinder, ___ jetzt ins Bett!|geht|gehen;geh;gehst|Дети, идите спать!|Kids, go to bed now!
P|ihr|ihr|Kinder, ___ leise, das Baby schläft!|Seid|Sei;Sind;Seit|Дети, тише, малыш спит!|Kids, be quiet, the baby's asleep!
T|ihr|ihr|___ die Hausaufgaben! (machen, ihr)|Macht||Сделайте домашнее задание!|Do your homework!
E|ihr|ihr|Hilft mir bitte, Leute!|Hilft|Helft|Помогите мне, ребята!|Help me, guys!
P|ihr|ihr|Leute, ___ doch mit!|Kommt|Komm;Kommen;Kommst|Ребята, пойдёмте с нами!|Guys, come along!
T|ihr|ihr|___ das Buch auf Seite 12! (öffnen, ihr)|Öffnet||Откройте книгу на странице 12!|Open the book at page 12!
O|ihr|ihr|ihr: hören — gut — zu|Hört gut zu!||Вы: слушать — хорошо. — Слушайте внимательно!|You (all): listen — carefully. — Listen carefully!
E|ihr|ihr|Kinder, kommst bitte schnell!|kommst|kommt|Дети, идите быстрее!|Kids, come quickly, please!
P|ihr|ihr|Kinder, ___ nicht so laut!|Sprecht|Sprich;Sprechen;Sprechst|Дети, не говорите так громко!|Kids, don't talk so loudly!
T|ihr|ihr|Bitte ___ pünktlich! (sein, ihr)|seid||Пожалуйста, будьте вовремя!|Please be on time!
O|ihr|ihr|ihr: nehmen — einen Schirm — mit|Nehmt einen Schirm mit!||Вы: взять — зонт — с собой. — Возьмите зонт!|You (all): take — an umbrella — along. — Take an umbrella!
P|ihr|ihr|Kinder, ___ die Wörter für morgen!|Lernt|Lern;Lernen;Lernst|Дети, выучите слова к завтрашнему дню!|Kids, learn the words for tomorrow!
P|Kommen Sie|Sie|___ Sie bitte herein!|Kommen|Kommt;Komm;Kommst|Входите, пожалуйста!|Come in, please!
P|Kommen Sie|Sie|Bitte ___ Sie Platz!|nehmen|nimm;nehmt;nehmst|Пожалуйста, садитесь!|Please take a seat!
T|Kommen Sie|Sie|___ Sie bitte hier! (unterschreiben)|Unterschreiben||Распишитесь здесь, пожалуйста!|Please sign here!
E|Kommen Sie|Sie|Wartest Sie bitte einen Moment!|Wartest|Warten|Подождите, пожалуйста, минутку!|Please wait a moment!
P|Kommen Sie|Sie|___ Sie bitte langsamer!|Sprechen|Sprich;Sprecht;Spricht|Говорите, пожалуйста, медленнее!|Please speak more slowly!
T|Kommen Sie|Sie|___ Sie geradeaus und dann links! (gehen)|Gehen||Идите прямо, потом налево!|Go straight on and then left!
O|Kommen Sie|Sie|Sie: nehmen — die Tabletten — dreimal täglich|Nehmen Sie die Tabletten dreimal täglich!|Nehmen Sie dreimal täglich die Tabletten!|Вы: принимать — таблетки — три раза в день. — Принимайте таблетки три раза в день!|You: take — the tablets — three times a day. — Take the tablets three times a day!
E|Kommen Sie|Sie|Entschuldigst Sie bitte!|Entschuldigst|Entschuldigen|Извините, пожалуйста!|Excuse me, please!
P|Kommen Sie|Sie|___ Sie bitte ruhig!|Seien|Sind;Sei;Seid|Будьте, пожалуйста, спокойны!|Please stay calm!
T|Kommen Sie|Sie|___ Sie mir bitte Ihren Pass! (geben)|Geben||Дайте мне, пожалуйста, ваш паспорт!|Please give me your passport!
O|Kommen Sie|Sie|Sie: trinken — viel — Tee|Trinken Sie viel Tee!||Вы: пить — много — чая. — Пейте много чая!|You: drink — lots of — tea. — Drink lots of tea!
P|Kommen Sie|Sie|Fahren ___ bitte an der Ampel rechts!|Sie|Ihnen;du;ihr|Поверните, пожалуйста, на светофоре направо!|Please turn right at the lights!
P|Präfix|trennbar|Mach bitte das Fenster ___!|auf|an;mit;ein|Открой, пожалуйста, окно!|Open the window, please!
P|Präfix|trennbar|Ruf mich heute Abend ___!|an|auf;mit;ein|Позвони мне сегодня вечером!|Call me this evening!
T|Präfix|trennbar|Steh endlich ___! Es ist acht Uhr. (aufstehen)|auf||Вставай наконец! Уже восемь.|Get up! It's eight o'clock.
E|Präfix|trennbar|Räum bitte dein Zimmer an!|an|auf|Убери, пожалуйста, свою комнату!|Please tidy your room!
O|Präfix|trennbar|du: einkaufen — bitte — Milch|Kauf bitte Milch ein!|Bitte kauf Milch ein!;Kauf Milch ein, bitte!|Ты: купить — пожалуйста — молоко. — Купи, пожалуйста, молока!|You: buy — please — milk. — Please buy some milk!
P|Präfix|trennbar|___ das Licht aus, bitte!|Mach|Ausmach;Machst;Macht aus|Выключи свет, пожалуйста!|Turn the light off, please!
T|Präfix|trennbar|Bring bitte Brot ___! (mitbringen)|mit||Принеси, пожалуйста, хлеба!|Please bring some bread!
E|Präfix|trennbar|Steh bitte um sieben an!|an|auf|Встань, пожалуйста, в семь!|Please get up at seven!
O|Präfix|trennbar|ihr: aufpassen — gut|Passt gut auf!||Вы: быть внимательными. — Будьте внимательны!|You (all): pay attention — carefully. — Pay close attention!
P|Präfix|trennbar|Hören Sie bitte ___!|zu|an;mit;ein|Слушайте, пожалуйста!|Please listen!
T|Präfix|trennbar|Mach bitte den Fernseher ___! (ausmachen)|aus||Выключи, пожалуйста, телевизор!|Please turn off the TV!
O|Präfix|trennbar|Sie: anrufen — mich — morgen|Rufen Sie mich morgen an!||Вы: позвонить — мне — завтра. — Позвоните мне завтра!|You: call — me — tomorrow. — Call me tomorrow!
P|Präfix|trennbar|Komm doch heute Abend ___!|vorbei|an;auf;aus|Заходи сегодня вечером!|Drop by this evening!
"""
TAB = lambda h: table(["", "kommen", "nehmen", "sein", "aufmachen"], [["du", "<b>Komm!</b>", "<b>Nimm!</b>", "<b>Sei!</b>", "<b>Mach</b> … <b>auf</b>!"], ["ihr", "<b>Kommt!</b>", "<b>Nehmt!</b>", "<b>Seid!</b>", "<b>Macht</b> … <b>auf</b>!"], ["Sie", "<b>Kommen Sie</b>!", "<b>Nehmen Sie</b>!", "<b>Seien Sie</b>!", "<b>Machen Sie</b> … <b>auf</b>!"]])
def B(lang):
    if lang == "ru":
        return ("<p>Imperativ — просьба или указание, глагол стоит <b>первым</b>. <b>du</b>: форма от du без du и без -st (du kommst → Komm!; e → i сохраняется: Nimm!, Lies!; a → ä — нет: Fahr!). "
                "<b>ihr</b>: форма от ihr без ihr (Kommt!). <b>Sie</b>: глагол + Sie (Kommen Sie!). Приставка отделяемых глаголов — в конце (Mach … auf!). sein: Sei! Seid! Seien Sie!</p>" + TAB(None),
                ["Другу: du kommst → <b>Komm!</b>", "Группе: ihr kommt → <b>Kommt!</b>", "Вежливо: <b>Kommen Sie!</b>", "aufmachen → <b>Mach</b> das Fenster <b>auf</b>!"],
                [("Komm bitte her!", "Иди сюда, пожалуйста!"), ("Kinder, seid leise!", "Дети, тише!"), ("Kommen Sie bitte herein!", "Входите, пожалуйста!"), ("Mach bitte das Fenster auf!", "Открой окно, пожалуйста!")],
                ["✗ <b>Machst</b> die Tür zu! → ✓ <b>Mach</b> die Tür zu!", "✗ <b>Lese</b>! → ✓ <b>Lies</b>!", "✗ Warten bitte! → ✓ Warten <b>Sie</b> bitte!", "✗ <b>Aufräum</b> dein Zimmer! → ✓ <b>Räum</b> dein Zimmer <b>auf</b>!"])
    if lang == "de":
        return ("<p>Imperativ: Verb auf Position 1. <b>du</b>: ohne du und -st (Komm! Nimm! Lies! aber Fahr!). <b>ihr</b>: ohne ihr (Kommt!). <b>Sie</b>: <b>Kommen Sie</b>! Trennbare Verben: Präfix am Ende (Mach … auf!). sein: Sei! Seid! Seien Sie!</p>" + TAB(None),
                ["du → <b>Komm!</b>", "ihr → <b>Kommt!</b>", "Sie → <b>Kommen Sie!</b>", "<b>Mach</b> … <b>auf</b>!"],
                [("Komm bitte her!", ""), ("Kinder, seid leise!", ""), ("Kommen Sie bitte herein!", ""), ("Mach bitte das Fenster auf!", "")],
                ["✗ <b>Machst</b> die Tür zu! → ✓ <b>Mach</b> die Tür zu!", "✗ <b>Lese</b>! → ✓ <b>Lies</b>!", "✗ Warten bitte! → ✓ Warten <b>Sie</b> bitte!", "✗ <b>Aufräum</b> dein Zimmer! → ✓ <b>Räum</b> dein Zimmer <b>auf</b>!"])
    return ("<p>The Imperativ is a request or instruction; the verb comes <b>first</b>. <b>du</b>: the du form without du and without -st (du kommst → Komm!; e → i stays: Nimm!, Lies!; no a → ä: Fahr!). "
            "<b>ihr</b>: the ihr form without ihr (Kommt!). <b>Sie</b>: verb + Sie (Kommen Sie!). A separable prefix goes to the end (Mach … auf!). sein: Sei! Seid! Seien Sie!</p>" + TAB(None),
            ["To a friend: du kommst → <b>Komm!</b>", "To a group: ihr kommt → <b>Kommt!</b>", "Polite: <b>Kommen Sie!</b>", "aufmachen → <b>Mach</b> das Fenster <b>auf</b>!"],
            [("Komm bitte her!", "Come here, please!"), ("Kinder, seid leise!", "Kids, be quiet!"), ("Kommen Sie bitte herein!", "Come in, please!"), ("Mach bitte das Fenster auf!", "Open the window, please!")],
            ["✗ <b>Machst</b> die Tür zu! → ✓ <b>Mach</b> die Tür zu!", "✗ <b>Lese</b>! → ✓ <b>Lies</b>!", "✗ Warten bitte! → ✓ Warten <b>Sie</b> bitte!", "✗ <b>Aufräum</b> dein Zimmer! → ✓ <b>Räum</b> dein Zimmer <b>auf</b>!"])

RULE = rule(ELS, T, "Komm! · Kommt! · Kommen Sie!", {l: B(l) for l in ("ru", "de", "en")})
