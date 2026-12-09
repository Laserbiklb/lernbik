# A1.3.2 Verneinung mit kein
from _lib import rule, note, table

ELS = {
 "kein": note("ein → <b>kein</b> (der-/das-слово, Nominativ; das-слово и в Akkusativ): Das ist <b>kein</b> Tisch. Ich habe <b>kein</b> Auto.", "ein → <b>kein</b>: kein Tisch, kein Auto.", "ein → <b>kein</b> (der/das noun, nominative; das noun in the accusative too): Das ist <b>kein</b> Tisch. Ich habe <b>kein</b> Auto."),
 "keine": note("eine и множественное число → <b>keine</b>: Ich habe <b>keine</b> Zeit / <b>keine</b> Kinder.", "eine / Plural → <b>keine</b>.", "eine and the plural → <b>keine</b>: Ich habe <b>keine</b> Zeit / <b>keine</b> Kinder."),
 "keinen": note("Akkusativ мужского рода: einen → <b>keinen</b>: Ich habe <b>keinen</b> Balkon.", "Akkusativ maskulin: einen → <b>keinen</b>.", "Masculine accusative: einen → <b>keinen</b>: Ich habe <b>keinen</b> Balkon."),
 "nicht/kein": note("<b>kein</b> — перед существительным без артикля или с ein. <b>nicht</b> — со всем остальным: глаголом, прилагательным, der/die/das, именами (nicht/kein).", "kein → vor Nomen (ohne Artikel / mit ein). nicht → sonst (nicht/kein).", "<b>kein</b> — before a noun with ein or no article. <b>nicht</b> — everything else: verbs, adjectives, der/die/das, names (nicht/kein)."),
}
T = """
P|kein|ein → kein|Das ist ___ Stuhl, das ist ein Tisch.|kein|keine;keinen;nicht|Это не стул, это стол.|That's not a chair, it's a table.
P|kein|ein → kein|Ich habe ___ Auto.|kein|keine;keinen;nicht|У меня нет машины.|I don't have a car.
T|kein|ein → kein|Das ist ___ Problem. (kein)|kein||Это не проблема.|That's no problem.
E|kein|ein → kein|Wir haben keinen Kind.|keinen|kein|У нас нет детей (ребёнка).|We don't have a child.
P|kein|ein → kein|Hier gibt es ___ Café.|kein|keine;keinen;nicht|Здесь нет кафе.|There's no café here.
O|kein|ein → kein|das — ein Hotel — sein — nicht|Das ist kein Hotel.||Это — отель — быть — не. — Это не отель.|That — a hotel — be — not. — That's not a hotel.
T|kein|ein → kein|Er hat ___ Fahrrad. (kein)|kein||У него нет велосипеда.|He doesn't have a bike.
P|kein|ein → kein|In der Wohnung ist ___ Bad.|kein|keine;keinen;nicht|В квартире нет ванной.|There's no bathroom in the flat.
E|kein|ein → kein|Das ist keine Zimmer, das ist eine Küche.|keine|kein|Это не комната, это кухня.|That's not a room, it's a kitchen.
O|kein|ein → kein|ich — ein Handy — haben — nicht|Ich habe kein Handy.||Я — телефон — иметь — нет. — У меня нет мобильного.|I — a mobile — have — not. — I don't have a mobile.
P|kein|ein → kein|Das ist ___ Wein, das ist Saft.|kein|keine;keinen;nicht|Это не вино, это сок.|That's not wine, it's juice.
T|kein|ein → kein|Heute habe ich ___ Geld. (kein)|kein||Сегодня у меня нет денег.|I don't have any money today.
P|keine|eine → keine|Ich habe ___ Zeit.|keine|kein;keinen;nicht|У меня нет времени.|I don't have time.
P|keine|Plural → keine|Wir haben ___ Kinder.|keine|kein;keinen;nicht|У нас нет детей.|We don't have any children.
T|keine|eine → keine|Das ist ___ Lampe. (kein)|keine||Это не лампа.|That's not a lamp.
E|keine|eine → keine|Sie hat kein Wohnung.|kein|keine|У неё нет квартиры.|She doesn't have a flat.
O|keine|Plural → keine|wir — Haustiere — haben — nicht|Wir haben keine Haustiere.||Мы — домашние животные — иметь — нет. — У нас нет домашних животных.|We — pets — have — not. — We don't have any pets.
P|keine|eine → keine|Er trinkt ___ Milch.|keine|kein;keinen;nicht|Он не пьёт молоко.|He doesn't drink milk.
T|keine|Plural → keine|Hier gibt es ___ Geschäfte. (kein)|keine||Здесь нет магазинов.|There are no shops here.
E|keine|Plural → keine|Ich habe keinen Fragen.|keinen|keine|У меня нет вопросов.|I don't have any questions.
O|keine|eine → keine|die Wohnung — eine Küche — haben — nicht|Die Wohnung hat keine Küche.||Квартира — кухня — иметь — нет. — В квартире нет кухни.|The flat — a kitchen — have — not. — The flat doesn't have a kitchen.
P|keine|eine → keine|Ich habe heute ___ Lust.|keine|kein;keinen;nicht|Сегодня у меня нет желания.|I don't feel like it today.
T|keine|eine → keine|Das ist ___ gute Idee. (kein)|keine||Это не очень хорошая идея.|That's not a good idea.
P|keine|Plural → keine|Sie isst ___ Tomaten.|keine|kein;keinen;nicht|Она не ест помидоры.|She doesn't eat tomatoes.
P|keinen|einen → keinen|Ich habe ___ Balkon.|keinen|kein;keine;nicht|У меня нет балкона.|I don't have a balcony.
P|keinen|einen → keinen|Er hat ___ Hunger.|keinen|kein;keine;nicht|Он не голоден.|He isn't hungry.
T|keinen|einen → keinen|Wir haben ___ Garten. (kein)|keinen||У нас нет сада.|We don't have a garden.
E|keinen|einen → keinen|Ich trinke kein Kaffee.|kein|keinen|Я не пью кофе.|I don't drink coffee.
O|keinen|einen → keinen|ich — einen Fernseher — haben — nicht|Ich habe keinen Fernseher.||Я — телевизор — иметь — нет. — У меня нет телевизора.|I — a TV — have — not. — I don't have a TV.
P|keinen|einen → keinen|Die Wohnung hat ___ Aufzug.|keinen|kein;keine;nicht|В доме нет лифта.|The building doesn't have a lift.
T|keinen|einen → keinen|Ich brauche ___ Stuhl. (kein)|keinen||Мне не нужен стул.|I don't need a chair.
E|keinen|einen → keinen|Sie hat keine Bruder.|keine|keinen|У неё нет брата.|She doesn't have a brother.
O|keinen|einen → keinen|er — einen Termin — haben — nicht|Er hat keinen Termin.||Он — запись — иметь — нет. — У него нет записи.|He — an appointment — have — not. — He doesn't have an appointment.
P|keinen|einen → keinen|Heute habe ich ___ Kurs.|keinen|kein;keine;nicht|Сегодня у меня нет курса.|I don't have class today.
T|keinen|einen → keinen|Du hast ___ Platz mehr? (kein)|keinen||У тебя больше нет места?|You've got no more room?
P|keinen|einen → keinen|Es gibt hier ___ Parkplatz.|keinen|kein;keine;nicht|Здесь нет парковки.|There's no parking space here.
P|nicht/kein|nicht|Ich komme heute ___.|nicht|kein;keine;keinen|Сегодня я не приду.|I'm not coming today.
P|nicht/kein|nicht + Adjektiv|Die Wohnung ist ___ groß.|nicht|kein;keine;keinen|Квартира небольшая.|The flat isn't big.
T|nicht/kein|kein + Nomen|Mein Bruder hat ___ Auto.|kein||У моего брата нет машины.|My brother doesn't have a car.
E|nicht/kein|nicht + Verb|Ich arbeite kein am Montag.|kein|nicht|Я не работаю в понедельник.|I don't work on Monday.
O|nicht/kein|nicht + der|das — der Bus — nach Hamburg — sein — nicht|Das ist nicht der Bus nach Hamburg.||Это — автобус — в Гамбург — быть — не. — Это не тот автобус, что в Гамбург.|That — the bus — to Hamburg — be — not. — That's not the bus to Hamburg.
P|nicht/kein|nicht + Name|Das ist ___ Anna, das ist Lisa.|nicht|kein;keine;keinen|Это не Анна, это Лиза.|That's not Anna, it's Lisa.
T|nicht/kein|nicht + Adjektiv|Der Kaffee ist ___ heiß.|nicht||Кофе не горячий.|The coffee isn't hot.
E|nicht/kein|kein + Nomen|Ich habe nicht Geschwister.|nicht|keine|У меня нет братьев и сестёр.|I don't have any brothers or sisters.
P|nicht/kein|nicht + mein|Das ist ___ mein Handy.|nicht|kein;keine;keinen|Это не мой телефон.|That's not my phone.
O|nicht/kein|nicht + Verb|er — heute — arbeiten — nicht|Er arbeitet heute nicht.||Он — сегодня — работать — не. — Он сегодня не работает.|He — today — work — not. — He isn't working today.
P|nicht/kein|kein + Nomen|Im Kühlschrank ist ___ Butter.|keine|nicht;kein;keinen|В холодильнике нет масла.|There's no butter in the fridge.
T|nicht/kein|nicht + Verb|Ich verstehe das ___.|nicht||Я этого не понимаю.|I don't understand that.
E|nicht/kein|nicht + Adjektiv|Das Zimmer ist kein hell.|kein|nicht|Комната не светлая.|The room isn't bright.
P|nicht/kein|kein + Nomen|Wir haben heute ___ Unterricht.|keinen|nicht;kein;keine|Сегодня у нас нет занятий.|We don't have lessons today.
"""
TAB = lambda h: table(["", "Nominativ", "Akkusativ"], [["der", "<b>kein</b> Tisch", "<b>keinen</b> Tisch"], ["das", "<b>kein</b> Sofa", "<b>kein</b> Sofa"], ["die", "<b>keine</b> Lampe", "<b>keine</b> Lampe"], ["Plural", "<b>keine</b> Stühle", "<b>keine</b> Stühle"], ["nicht/kein", "kein + Nomen", "nicht + Verb / Adjektiv / der-die-das"]])
def B(lang):
    if lang == "ru":
        return ("<p><b>kein</b> — отрицание существительного: «никакой, нет». Это «отрицательный ein»: окончания как у ein/eine/einen. "
                "Для всего остального (глагол, прилагательное, слово с der/die/das, имя) — <b>nicht</b>.</p>" + TAB(None),
                ["ein → <b>kein</b>, eine → <b>keine</b>, einen → <b>keinen</b>.", "Множественное и слова без артикля: Kinder → <b>keine</b> Kinder, Zeit → <b>keine</b> Zeit.", "Нет + существительное → kein. Не + всё остальное → nicht.", "Ich habe <b>kein</b> Auto. Ich fahre <b>nicht</b>."],
                [("Ich habe kein Auto.", "У меня нет машины."), ("Ich habe keine Zeit.", "У меня нет времени."), ("Ich habe keinen Balkon.", "У меня нет балкона."), ("Die Wohnung ist nicht groß.", "Квартира небольшая.")],
                ["✗ Ich trinke <b>kein</b> Kaffee → ✓ <b>keinen</b> Kaffee (der)", "✗ Sie hat <b>kein</b> Wohnung → ✓ <b>keine</b> Wohnung", "✗ Ich habe <b>nicht</b> Geschwister → ✓ <b>keine</b> Geschwister", "✗ Ich arbeite <b>kein</b> → ✓ Ich arbeite <b>nicht</b>"])
    if lang == "de":
        return ("<p><b>kein</b> verneint Nomen (mit ein oder ohne Artikel), Endungen wie ein / eine / einen. Sonst (Verb, Adjektiv, der/die/das, Namen) → <b>nicht</b>.</p>" + TAB(None),
                ["ein → <b>kein</b>, eine → <b>keine</b>, einen → <b>keinen</b>.", "Plural / ohne Artikel → keine Kinder, keine Zeit.", "Nomen → kein, sonst → nicht.", "Ich habe kein Auto. Ich fahre nicht."],
                [("Ich habe kein Auto.", ""), ("Ich habe keine Zeit.", ""), ("Ich habe keinen Balkon.", ""), ("Die Wohnung ist nicht groß.", "")],
                ["✗ Ich trinke <b>kein</b> Kaffee → ✓ <b>keinen</b> Kaffee", "✗ Sie hat <b>kein</b> Wohnung → ✓ <b>keine</b> Wohnung", "✗ Ich habe <b>nicht</b> Geschwister → ✓ <b>keine</b> Geschwister", "✗ Ich arbeite <b>kein</b> → ✓ Ich arbeite <b>nicht</b>"])
    return ("<p><b>kein</b> negates a noun: \"no, not a, not any\". It's a \"negative ein\", with the same endings as ein/eine/einen. "
            "For everything else (a verb, an adjective, a noun with der/die/das, a name) use <b>nicht</b>.</p>" + TAB(None),
            ["ein → <b>kein</b>, eine → <b>keine</b>, einen → <b>keinen</b>.", "Plurals and nouns without an article: Kinder → <b>keine</b> Kinder, Zeit → <b>keine</b> Zeit.", "No + noun → kein. Not + anything else → nicht.", "Ich habe <b>kein</b> Auto. Ich fahre <b>nicht</b>."],
            [("Ich habe kein Auto.", "I don't have a car."), ("Ich habe keine Zeit.", "I don't have time."), ("Ich habe keinen Balkon.", "I don't have a balcony."), ("Die Wohnung ist nicht groß.", "The flat isn't big.")],
            ["✗ Ich trinke <b>kein</b> Kaffee → ✓ <b>keinen</b> Kaffee (der)", "✗ Sie hat <b>kein</b> Wohnung → ✓ <b>keine</b> Wohnung", "✗ Ich habe <b>nicht</b> Geschwister → ✓ <b>keine</b> Geschwister", "✗ Ich arbeite <b>kein</b> → ✓ Ich arbeite <b>nicht</b>"])

RULE = rule(ELS, T, "Ich habe kein Sofa. · keinen Balkon", {l: B(l) for l in ("ru", "de", "en")})
