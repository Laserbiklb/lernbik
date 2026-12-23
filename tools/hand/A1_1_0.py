# A1.1.0 Alphabet
from _lib import rule, note, table

ELS = {
 "buchstabieren": note("<b>buchstabieren</b> — назвать слово по буквам: A (a), B (be), C (tse), H (ha), J (jot), V (fau), W (we), Y (ypsilon), Z (tsett).", "<b>buchstabieren</b>: A, Be, Ce, De … Ha, Jot, Fau, We, Ypsilon, Zett.", "<b>buchstabieren</b> — spell a word letter by letter: A (ah), B (bay), C (tsay), H (hah), J (yot), V (fow), W (vay), Y (üpsilon), Z (tset)."),
 "ei": note("<b>ei</b> читается [ай] (Ei, drei, Freitag), <b>ie</b> — долгое [и:] (Bier, vier, Brief).", "<b>ei</b> = [ai]: drei. <b>ie</b> = [i:]: vier.", "<b>ei</b> sounds like English \"eye\" (Ei, drei, Freitag), <b>ie</b> like a long \"ee\" (Bier, vier, Brief)."),
 "ä ö ü": note("Умлауты <b>ä ö ü</b> — отдельные звуки, точки не пропускаем: Mädchen, Brötchen, Tür. Без точек — другое слово (schon ≠ schön).", "<b>ä ö ü</b> nicht weglassen: schon ≠ schön.", "The umlauts <b>ä ö ü</b> are separate sounds; never drop the dots: Mädchen, Brötchen, Tür. Without them it's another word (schon ≠ schön)."),
 "ß": note("После долгого гласного и ei/au → <b>ß</b> (Straße, heißen, Fuß). После краткого → <b>ss</b> (Wasser, Tasse, Schlüssel).", "Nach langem Vokal / ei / au → <b>ß</b>. Nach kurzem Vokal → ss.", "After a long vowel or ei/au → <b>ß</b> (Straße, heißen, Fuß). After a short vowel → <b>ss</b> (Wasser, Tasse, Schlüssel)."),
}
T = """
T|buchstabieren|Buchstaben|Be – E – Er – El – I – En → ___|Berlin||Берлин по буквам|Berlin, spelled out
P|buchstabieren|Buchstaben|Ha – A – Em – Be – U – Er – Ge → ___|Hamburg|Hanburg;Hamburk;Hamborg|Гамбург по буквам|Hamburg, spelled out
P|buchstabieren|Buchstabe V|Der Buchstabe V heißt ___.|Fau|We;Vi;Ef|Буква V называется «фау».|The letter V is called "fow".
P|buchstabieren|Buchstabe W|Der Buchstabe W heißt ___.|We|Fau;Dabbelju;Wu|Буква W называется «ве».|The letter W is called "vay".
T|buchstabieren|Buchstaben|Ka – O – Ce – Ha → ___|Koch||Повар — по буквам|Koch (cook), spelled out
O|buchstabieren|buchstabieren|Bitte: Sie — Ihren Namen — buchstabieren|Buchstabieren Sie bitte Ihren Namen.|Bitte buchstabieren Sie Ihren Namen.;Buchstabieren Sie Ihren Namen bitte.|Просьба: вы — имя — по буквам. — Продиктуйте, пожалуйста, имя по буквам.|Request: you — your name — spell. — Please spell your name.
P|buchstabieren|Buchstabe J|Der Buchstabe J heißt ___.|Jot|Dschei;Je;Ji|Буква J называется «йот».|The letter J is called "yot".
P|buchstabieren|Buchstabe Z|Der Buchstabe Z heißt ___.|Zett|Sed;Zi;Es|Буква Z называется «цет».|The letter Z is called "tset".
T|buchstabieren|Buchstaben|Es – O – Ef – A → ___|Sofa||Диван — по буквам|Sofa, spelled out
E|buchstabieren|Buchstaben|Wie schreibt man „Anna“? — A – En – En – E.|E|A|Как пишется «Анна»? — A-N-N-A.|How do you spell "Anna"? — A-N-N-A.
P|buchstabieren|Buchstabe H|Der Buchstabe H heißt ___.|Ha|Ejtsch;He;Hi|Буква H называется «ха».|The letter H is called "hah".
O|buchstabieren|buchstabieren|Frage: man — das — schreiben — wie|Wie schreibt man das?||Вопрос: человек — это — писать — как. — Как это пишется?|Question: one — that — write — how. — How do you spell that?
T|buchstabieren|Buchstaben|Te – A – Es – Ce – Ha – E → ___|Tasche||Сумка — по буквам|Tasche (bag), spelled out
P|ei|ei|Heute ist Fr___tag.|ei|ie;ai;ay|пятница|Friday
P|ei|ie|Ein B___r, bitte!|ie|ei;i;ih|Одно пиво, пожалуйста!|A beer, please!
T|ei|ei|Eins, zwei, dr___|ei||раз, два, три|one, two, three
E|ei|ie|Ich habe fier Kinder.|fier|vier|У меня четверо детей.|I have four children.
P|ei|ei|Wie h___ßt du?|ei|ie;ai;i|Как тебя зовут?|What's your name?
T|ei|ie|Ich schreibe einen Br___f.|ie||Я пишу письмо.|I'm writing a letter.
E|ei|ei|Ich trinke ein Glas Wien.|Wien|Wein|Я пью бокал вина.|I'm drinking a glass of wine.
P|ei|ie|Das Kind sp___lt im Garten.|ie|ei;i;ih|Ребёнок играет в саду.|The child is playing in the garden.
T|ei|ei|Ich habe k___ne Zeit.|ei||У меня нет времени.|I have no time.
P|ei|ei|Zum Frühstück esse ich ein ___.|Ei|Ie;Ai;I|На завтрак я ем яйцо.|I eat an egg for breakfast.
E|ei|ie|Wie spät ist es? — Es ist fiel zu spät!|fiel|viel|Который час? — Уже слишком поздно!|What time is it? — It's far too late!
P|ei|ie|Ich l___be dich.|ie|ei;i;ih|Я тебя люблю.|I love you.
T|ei|ie|Wie v___l kostet das?|ie||Сколько это стоит?|How much does that cost?
P|ä ö ü|ö|Zwei Br___tchen, bitte.|ö|o;oe;ü|Две булочки, пожалуйста.|Two bread rolls, please.
P|ä ö ü|ä|Das M___dchen heißt Lea.|ä|a;e;ae|Девочку зовут Леа.|The girl's name is Lea.
T|ä ö ü|ü|Mach bitte die T___r zu.|ü||Закрой, пожалуйста, дверь.|Please close the door.
E|ä ö ü|ö|Das Wetter ist heute schon.|schon|schön|Погода сегодня хорошая.|The weather is nice today.
P|ä ö ü|ü|Bis morgen! Tsch___ss!|ü|u;ue;ö|До завтра! Пока!|See you tomorrow! Bye!
T|ä ö ü|ü|Ich habe zwei Br___der.|ü||У меня два брата.|I have two brothers.
P|ä ö ü|ä|Wir kaufen K___se und Brot.|ä|a;e;ö|Мы покупаем сыр и хлеб.|We're buying cheese and bread.
E|ä ö ü|ü|Der Schlussel ist weg.|Schlussel|Schlüssel|Ключ пропал.|The key is gone.
P|ä ö ü|ö|Ich m___chte bitte einen Kaffee.|ö|u;e;ü|Я бы хотел кофе, пожалуйста.|I'd like a coffee, please.
T|ä ö ü|ü|Das Geschenk ist f___r dich.|ü||Этот подарок для тебя.|The present is for you.
P|ä ö ü|ä|Er f___hrt nach Berlin.|ä|a;e;ö|Он едет в Берлин.|He's going to Berlin.
E|ä ö ü|ü|Ich bin heute sehr mude.|mude|müde|Я сегодня очень устал.|I'm very tired today.
P|ß|ß|Ich wohne in der Hauptstra___e.|ß|ss;s;sz|Я живу на Главной улице.|I live on the High Street.
P|ß|ss|Ein Glas Wa___er, bitte.|ss|ß;s;sz|Стакан воды, пожалуйста.|A glass of water, please.
P|ß|ß|Wie hei___t du?|ß|ss;s;sz|Как тебя зовут?|What's your name?
E|ß|ß|Ich heise Anna.|heise|heiße|Меня зовут Анна.|My name is Anna.
P|ß|ss|Eine Ta___e Tee, bitte.|ss|ß;s;sz|Чашку чая, пожалуйста.|A cup of tea, please.
P|ß|ß|Ich gehe zu Fu___.|ß|ss;s;sz|Я иду пешком.|I'm walking.
E|ß|ss|Wo ist mein Schlüßel?|Schlüßel|Schlüssel|Где мой ключ?|Where's my key?
P|ß|ß|Viele Grü___e aus Lüneburg!|ß|ss;s;sz|Привет из Люнебурга!|Greetings from Lüneburg!
T|ß|ss|Ich e___e gern Pizza.|ss||Я люблю есть пиццу.|I like eating pizza.
E|ß|ß|Die Strase ist sehr lang.|Strase|Straße|Улица очень длинная.|The street is very long.
P|ß|ss|Ich verstehe das nicht. Ich mu___ üben.|ss|ß;s;sz|Я этого не понимаю. Мне надо практиковаться.|I don't understand that. I have to practise.
P|ß|ß|Der Ball ist gro___.|ß|ss;s;sz|Мяч большой.|The ball is big.
P|ß|ss|Das Wetter ist schlecht und na___.|ss|ß;s;sz|Погода плохая и сырая.|The weather is bad and wet.
O|ß|ß|Gruß: viele Grüße — aus Berlin|Viele Grüße aus Berlin.||Привет: много приветов — из Берлина. — Привет из Берлина.|Greeting: many greetings — from Berlin. — Greetings from Berlin.
"""
ABC = "A a · B be · C tse · D de · E e · F ef · G ge · H ha · I i · J jot · K ka · L el · M em · N en · O o · P pe · Q ku · R er · S es · T te · U u · V fau · W we · X iks · Y ypsilon · Z tsett · Ä · Ö · Ü · ß eszett"
TAB = lambda h: table(h[:2], [["buchstabieren", "Be – E – Er – El – I – En = Berlin"], ["ei / ie", "dr<b>ei</b> [ai] · v<b>ie</b>r [i:]"], ["ä ö ü", "M<b>ä</b>dchen · Br<b>ö</b>tchen · T<b>ü</b>r"], ["ß / ss", "Stra<b>ß</b>e, hei<b>ß</b>en · Wa<b>ss</b>er, Ta<b>ss</b>e"]])
def B(lang):
    t = {"ru": ["Что", "Пример"], "de": ["Was", "Beispiel"], "en": ["What", "Example"]}[lang]
    if lang == "ru":
        return ("<p>В немецком алфавите 26 букв плюс <b>ä, ö, ü</b> и <b>ß</b>. Названия некоторых букв надо запомнить — их часто спрашивают, когда диктуют имя (<b>buchstabieren</b>): V = «фау», W = «ве», J = «йот», Z = «цет», H = «ха». "
                "Чтение: <b>ei</b> = [ай], <b>ie</b> = [и:]. После долгого гласного пишем <b>ß</b>, после краткого — <b>ss</b>.</p>" + TAB(t) + "<p>" + ABC + "</p>",
                ["Диктуем имя: Be – E – Er – El – I – En.", "ei → [ай]: drei, Wein. ie → [и:]: vier, Bier.", "Точки над ä ö ü важны: schon ≠ schön.", "Долгий звук → ß (Straße), короткий → ss (Wasser)."],
                [("Wie schreibt man das?", "Как это пишется?"), ("Buchstabieren Sie bitte!", "Продиктуйте по буквам, пожалуйста!"), ("drei · vier", "три · четыре"), ("die Straße · das Wasser", "улица · вода")],
                ["✗ <b>fier</b> → ✓ <b>vier</b>", "✗ ich <b>heise</b> → ✓ ich <b>heiße</b>", "✗ <b>schon</b> (погода) → ✓ <b>schön</b>", "✗ <b>Schlüßel</b> → ✓ <b>Schlüssel</b>"])
    if lang == "de":
        return ("<p>Das Alphabet hat 26 Buchstaben plus <b>ä, ö, ü</b> und <b>ß</b>. Beim <b>Buchstabieren</b> wichtig: V = Fau, W = We, J = Jot, Z = Zett. <b>ei</b> = [ai], <b>ie</b> = [i:]. Nach langem Vokal <b>ß</b>, nach kurzem ss.</p>" + TAB(t) + "<p>" + ABC + "</p>",
                ["Be – E – Er – El – I – En.", "ei [ai], ie [i:].", "schon ≠ schön.", "Straße / Wasser."],
                [("Wie schreibt man das?", ""), ("Buchstabieren Sie bitte!", ""), ("drei · vier", ""), ("die Straße · das Wasser", "")],
                ["✗ <b>fier</b> → ✓ <b>vier</b>", "✗ ich <b>heise</b> → ✓ ich <b>heiße</b>", "✗ <b>schon</b> → ✓ <b>schön</b>", "✗ <b>Schlüßel</b> → ✓ <b>Schlüssel</b>"])
    return ("<p>The German alphabet has 26 letters plus <b>ä, ö, ü</b> and <b>ß</b>. Some letter names are worth learning — people ask for them when you spell your name (<b>buchstabieren</b>): V = \"fow\", W = \"vay\", J = \"yot\", Z = \"tset\", H = \"hah\". "
            "Reading: <b>ei</b> = \"eye\", <b>ie</b> = long \"ee\". After a long vowel write <b>ß</b>, after a short one <b>ss</b>.</p>" + TAB(t) + "<p>" + ABC + "</p>",
            ["Spelling a name: Be – E – Er – El – I – En.", "ei → \"eye\": drei, Wein. ie → \"ee\": vier, Bier.", "The dots on ä ö ü matter: schon ≠ schön.", "Long sound → ß (Straße), short → ss (Wasser)."],
            [("Wie schreibt man das?", "How do you spell that?"), ("Buchstabieren Sie bitte!", "Please spell it!"), ("drei · vier", "three · four"), ("die Straße · das Wasser", "street · water")],
            ["✗ <b>fier</b> → ✓ <b>vier</b>", "✗ ich <b>heise</b> → ✓ ich <b>heiße</b>", "✗ <b>schon</b> (weather) → ✓ <b>schön</b>", "✗ <b>Schlüßel</b> → ✓ <b>Schlüssel</b>"])

RULE = rule(ELS, T, "A, B, C … · buchstabieren", {l: B(l) for l in ("ru", "de", "en")})
