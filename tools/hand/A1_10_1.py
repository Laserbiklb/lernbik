# A1.10.1 Partizip II: ge-…-t / ge-…-en
from _lib import rule, note, table

ELS = {
 "-t": note("Правильные глаголы → <b>ge</b> + основа + <b>-t</b>: machen → gemacht, kaufen → gekauft (arbeiten → gearbeit<b>et</b>).", "Regelmäßig → <b>ge</b> + Stamm + <b>-t</b>: gemacht, gekauft, gearbeitet.", "Regular verbs → <b>ge</b> + stem + <b>-t</b>: machen → gemacht, kaufen → gekauft (arbeiten → gearbeit<b>et</b>)."),
 "-en": note("Неправильные → <b>ge</b> + (часто другая гласная) + <b>-en</b>: essen → gegessen, trinken → getrunken. Учим наизусть.", "Unregelmäßig → <b>ge</b> + Stamm (oft neuer Vokal) + <b>-en</b>: gegessen, getrunken.", "Irregular → <b>ge</b> + stem (often a new vowel) + <b>-en</b>: essen → gegessen, trinken → getrunken. Learn them."),
 "trennbar": note("Отделяемые: <b>ge</b> встаёт в середину: aufräumen → auf<b>ge</b>räumt, anrufen → an<b>ge</b>rufen (trennbar).", "Trennbar: <b>ge</b> in der Mitte: auf<b>ge</b>räumt, an<b>ge</b>rufen.", "Separable (trennbar): <b>ge</b> goes in the middle: aufräumen → auf<b>ge</b>räumt, anrufen → an<b>ge</b>rufen."),
 "-ieren": note("Без <b>ge-</b>: глаголы на <b>-ieren</b> (telefoniert) и с be-, ver-, er- (besucht, verkauft).", "Ohne <b>ge-</b>: Verben auf <b>-ieren</b> und mit be-, ver-, er-: telefoniert, besucht.", "No <b>ge-</b>: verbs ending in <b>-ieren</b> (telefoniert) and with be-, ver-, er- (besucht, verkauft)."),
}
T = """
P|-t|ge-…-t|Ich habe einen Kuchen ___. (machen)|gemacht|gemachen;machte;gemachtet|Я сделал пирог.|I made a cake.
P|-t|ge-…-t|Wir haben Brot ___. (kaufen)|gekauft|gekaufen;kaufte;gekauf|Мы купили хлеб.|We bought bread.
T|-t|ge-…-t|Hast du heute ___? (arbeiten)|gearbeitet||Ты сегодня работал?|Did you work today?
E|-t|ge-…-t|Er hat viel gelernen.|gelernen|gelernt|Он много учился.|He studied a lot.
P|-t|ge-…-t|Sie hat lange ___. (warten)|gewartet|gewartt;gewarten;wartet|Она долго ждала.|She waited a long time.
T|-t|ge-…-t|Wir haben Fußball ___. (spielen)|gespielt||Мы играли в футбол.|We played football.
O|-t|ge-…-t|kochen — ich — Suppe|Ich habe Suppe gekocht.||Готовить — я — суп. — Я сварил суп.|Cook — I — soup. — I made soup.
E|-t|ge-…-t|Was hast du gesagen?|gesagen|gesagt|Что ты сказал?|What did you say?
P|-t|ge-…-t|Wo habt ihr ___? (wohnen)|gewohnt|gewohnen;wohnt;gewohntet|Где вы жили?|Where did you (all) live?
T|-t|ge-…-t|Ich habe Musik ___. (hören)|gehört||Я слушал музыку.|I listened to music.
P|-t|ge-…-t|Er hat die Tür ___. (öffnen)|geöffnet|geöffnt;geöffen;öffnet|Он открыл дверь.|He opened the door.
O|-t|ge-…-t|tanzen — wir — die ganze Nacht|Wir haben die ganze Nacht getanzt.|Die ganze Nacht haben wir getanzt.|Танцевать — мы — всю ночь. — Мы танцевали всю ночь.|Dance — we — all night. — We danced all night.
T|-t|ge-…-t|Was habt ihr am Wochenende ___? (machen)|gemacht||Что вы делали на выходных?|What did you (all) do at the weekend?
P|-en|ge-…-en|Ich habe eine Pizza ___. (essen)|gegessen|geesst;gegesst;geessen|Я съел пиццу.|I ate a pizza.
P|-en|ge-…-en|Wir haben Tee ___. (trinken)|getrunken|getrinkt;getrinken;getrunkt|Мы пили чай.|We drank tea.
T|-en|ge-…-en|Ich habe das Buch ___. (lesen)|gelesen||Я прочитал книгу.|I read the book.
E|-en|ge-…-en|Er hat einen Brief geschreibt.|geschreibt|geschrieben|Он написал письмо.|He wrote a letter.
P|-en|ge-…-en|Hast du gut ___? (schlafen)|geschlafen|geschlaft;geschliefen;geschläft|Ты хорошо спал?|Did you sleep well?
T|-en|ge-…-en|Wir sind nach Berlin ___. (fahren)|gefahren||Мы поехали в Берлин.|We went to Berlin.
O|-en|ge-…-en|sehen — ich — den Film|Ich habe den Film gesehen.||Видеть — я — фильм. — Я посмотрел фильм.|See — I — the film. — I saw the film.
E|-en|ge-…-en|Sie ist nach Hause gegeht.|gegeht|gegangen|Она пошла домой.|She went home.
P|-en|ge-…-en|Er hat mir ein Geschenk ___. (geben)|gegeben|gegebt;gegibt;gegiben|Он дал мне подарок.|He gave me a present.
T|-en|ge-…-en|Wann bist du ___? (kommen)|gekommen||Когда ты пришёл?|When did you come?
P|-en|ge-…-en|Wir haben einen Parkplatz ___. (finden)|gefunden|gefindet;gefinden;gefundet|Мы нашли парковку.|We found a parking space.
O|-en|ge-…-en|treffen — wir — Freunde|Wir haben Freunde getroffen.||Встретить — мы — друзей. — Мы встретили друзей.|Meet — we — friends. — We met friends.
E|-en|ge-…-en|Er hat Deutsch gesprecht.|gesprecht|gesprochen|Он говорил по-немецки.|He spoke German.
P|-en|ge-…-en|Wir sind nach Rom ___. (fliegen)|geflogen|gefliegt;gefliegen;geflogt|Мы полетели в Рим.|We flew to Rome.
P|trennbar|auf-ge-…|Ich habe mein Zimmer ___. (aufräumen)|aufgeräumt|geaufräumt;aufräumt;aufgeräumen|Я убрал свою комнату.|I tidied my room.
P|trennbar|an-ge-…|Hast du mich ___? (anrufen)|angerufen|geanrufen;anrufen;angeruft|Ты мне звонил?|Did you call me?
T|trennbar|ein-ge-…|Wir haben im Supermarkt ___. (einkaufen)|eingekauft||Мы сделали покупки в супермаркете.|We did the shopping at the supermarket.
E|trennbar|auf-ge-…|Ich bin um sechs geaufstanden.|geaufstanden|aufgestanden|Я встал в шесть.|I got up at six.
P|trennbar|fern-ge-…|Wir haben gestern ___. (fernsehen)|ferngesehen|gefernsehen;fernsehen;ferngesieht|Мы вчера смотрели телевизор.|We watched TV yesterday.
T|trennbar|ab-ge-…|Der Zug ist schon ___. (abfahren)|abgefahren||Поезд уже ушёл.|The train has already left.
O|trennbar|ein-ge-…|einladen — ich — meine Freunde|Ich habe meine Freunde eingeladen.||Пригласить — я — друзей. — Я пригласил друзей.|Invite — I — my friends. — I invited my friends.
E|trennbar|an-ge-…|Der Bus ist pünktlich geankommen.|geankommen|angekommen|Автобус прибыл вовремя.|The bus arrived on time.
P|trennbar|mit-ge-…|Hast du etwas ___? (mitbringen)|mitgebracht|gemitbracht;mitbringt;mitgebringt|Ты что-то принёс?|Did you bring something?
T|trennbar|auf-ge-…|Wann bist du heute ___? (aufstehen)|aufgestanden||Когда ты сегодня встал?|When did you get up today?
P|trennbar|zu-ge-…|Er hat die Tür ___. (zumachen)|zugemacht|gezumacht;zumacht;zugemachen|Он закрыл дверь.|He closed the door.
O|trennbar|aus-ge-…|ausschlafen — wir — am Sonntag|Wir haben am Sonntag ausgeschlafen.|Am Sonntag haben wir ausgeschlafen.|Выспаться — мы — в воскресенье. — В воскресенье мы выспались.|Sleep in — we — on Sunday. — We had a lie-in on Sunday.
P|-ieren|-iert|Ich habe mit Oma ___. (telefonieren)|telefoniert|getelefoniert;telefonieren;getelefonierten|Я говорил с бабушкой по телефону.|I talked to Grandma on the phone.
P|-ieren|be-|Wir haben unsere Eltern ___. (besuchen)|besucht|gebesucht;besuchen;besuchtet|Мы навестили родителей.|We visited our parents.
T|-ieren|ver-|Er hat sein Auto ___. (verkaufen)|verkauft||Он продал свою машину.|He sold his car.
E|-ieren|-iert|Wir haben die Wohnung gerenoviert.|gerenoviert|renoviert|Мы отремонтировали квартиру.|We renovated the flat.
P|-ieren|ver-|Ich habe das nicht ___. (verstehen)|verstanden|geverstanden;verstehen;verstandet|Я этого не понял.|I didn't understand that.
T|-ieren|-iert|Was ist ___? (passieren)|passiert||Что случилось?|What happened?
O|-ieren|be-|bezahlen — wir — das Essen|Wir haben das Essen bezahlt.||Оплатить — мы — еду. — Мы оплатили еду.|Pay — we — the meal. — We paid for the meal.
E|-ieren|ver-|Ich habe meinen Schlüssel geverloren.|geverloren|verloren|Я потерял ключ.|I lost my key.
P|-ieren|-iert|Hast du schon ___? (studieren)|studiert|gestudiert;studieren;gestudieren|Ты уже учился в университете?|Have you already studied (at university)?
T|-ieren|er-|Der Lehrer hat alles gut ___. (erklären)|erklärt||Учитель всё хорошо объяснил.|The teacher explained everything well.
O|-ieren|-iert|fotografieren — wir — die Kirche|Wir haben die Kirche fotografiert.||Фотографировать — мы — церковь. — Мы сфотографировали церковь.|Photograph — we — the church. — We photographed the church.
P|-ieren|be-|Was hast du zum Geburtstag ___? (bekommen)|bekommen|gebekommen;bekommt;bekamen|Что ты получил на день рождения?|What did you get for your birthday?
"""
TAB = lambda h: table(h[:2], [["ge-…-t", "machen → <b>ge</b>mach<b>t</b> · arbeiten → <b>ge</b>arbeit<b>et</b>"], ["ge-…-en", "essen → <b>ge</b>gess<b>en</b> · trinken → <b>ge</b>trunk<b>en</b>"], ["trennbar", "aufräumen → auf<b>ge</b>räumt · anrufen → an<b>ge</b>rufen"], ["-ieren, be-, ver-, er-", "telefoniert · besucht · verkauft (ohne ge-)"]])
def B(lang):
    t = {"ru": ["Тип", "Пример"], "de": ["Typ", "Beispiel"], "en": ["Type", "Example"]}[lang]
    if lang == "ru":
        return ("<p>Partizip II — вторая часть Perfekt. Правильные глаголы: <b>ge-</b> + основа + <b>-t</b> (gemacht). Неправильные: <b>ge-</b> + основа (часто с новой гласной) + <b>-en</b> (getrunken). "
                "У отделяемых глаголов (trennbar) <b>ge</b> встаёт между приставкой и основой (aufgeräumt). Глаголы на <b>-ieren</b> и с приставками be-, ver-, er- получают <b>без ge-</b>.</p>" + TAB(t),
                ["Обычный глагол → ge…t: gekauft, gespielt.", "Неправильный → ge…en, учим наизусть: gegessen, gesehen, geschrieben. Смешанные: bringen → gebracht, denken → gedacht — тоже наизусть.", "auf-/an-/ein-/mit- … → auf<b>ge</b>räumt.", "-ieren, be-, ver-, er- → без ge: telefoniert, besucht, verkauft."],
                [("Ich habe einen Kuchen gemacht.", "Я испёк пирог."), ("Wir haben Tee getrunken.", "Мы пили чай."), ("Ich habe mein Zimmer aufgeräumt.", "Я убрал комнату."), ("Wir haben unsere Eltern besucht.", "Мы навестили родителей.")],
                ["✗ ge<b>aufräumt</b> → ✓ auf<b>ge</b>räumt", "✗ geschreib<b>t</b> → ✓ geschrieb<b>en</b>", "✗ <b>ge</b>besucht → ✓ besucht", "✗ <b>ge</b>telefoniert → ✓ telefoniert"])
    if lang == "de":
        return ("<p>Regelmäßig: <b>ge-</b> + Stamm + <b>-t</b> (gemacht). Unregelmäßig: <b>ge-</b> + Stamm (oft neuer Vokal) + <b>-en</b> (getrunken). "
                "Trennbar: <b>ge</b> in der Mitte (aufgeräumt). Verben auf <b>-ieren</b> und mit be-, ver-, er- haben <b>kein ge-</b>.</p>" + TAB(t),
                ["Regelmäßig → ge…t.", "Unregelmäßig → ge…en (lernen!). Gemischt: gebracht, gedacht.", "Trennbar → auf<b>ge</b>räumt.", "-ieren, be-, ver-, er- → ohne ge."],
                [("Ich habe einen Kuchen gemacht.", ""), ("Wir haben Tee getrunken.", ""), ("Ich habe mein Zimmer aufgeräumt.", ""), ("Wir haben unsere Eltern besucht.", "")],
                ["✗ ge<b>aufräumt</b> → ✓ auf<b>ge</b>räumt", "✗ geschreib<b>t</b> → ✓ geschrieb<b>en</b>", "✗ <b>ge</b>besucht → ✓ besucht", "✗ <b>ge</b>telefoniert → ✓ telefoniert"])
    return ("<p>The past participle is the second part of the Perfekt. Regular verbs: <b>ge-</b> + stem + <b>-t</b> (gemacht). Irregular: <b>ge-</b> + stem (often a new vowel) + <b>-en</b> (getrunken). "
            "Separable verbs (trennbar) put <b>ge</b> between prefix and stem (aufgeräumt). Verbs ending in <b>-ieren</b> and with be-, ver-, er- take <b>no ge-</b>.</p>" + TAB(t),
            ["Normal verb → ge…t: gekauft, gespielt.", "Irregular → ge…en, learn by heart: gegessen, gesehen, geschrieben. Mixed: bringen → gebracht, denken → gedacht — learn them too.", "auf-/an-/ein-/mit- … → auf<b>ge</b>räumt.", "-ieren, be-, ver-, er- → no ge: telefoniert, besucht, verkauft."],
            [("Ich habe einen Kuchen gemacht.", "I made a cake."), ("Wir haben Tee getrunken.", "We drank tea."), ("Ich habe mein Zimmer aufgeräumt.", "I tidied my room."), ("Wir haben unsere Eltern besucht.", "We visited our parents.")],
            ["✗ ge<b>aufräumt</b> → ✓ auf<b>ge</b>räumt", "✗ geschreib<b>t</b> → ✓ geschrieb<b>en</b>", "✗ <b>ge</b>besucht → ✓ besucht", "✗ <b>ge</b>telefoniert → ✓ telefoniert"])

RULE = rule(ELS, T, "machen → gemacht · aufräumen → aufgeräumt", {l: B(l) for l in ("ru", "de", "en")})
