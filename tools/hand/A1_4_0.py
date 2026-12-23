# A1.4.0 Possessivartikel
from _lib import rule, note, table

ELS = {
 "mein": note("ich → <b>mein</b>, du → <b>dein</b>. der/das-слово → mein, die-слово и мн. ч. → mein<b>e</b>: mein Bruder, meine Schwester.", "ich → <b>mein</b>, du → dein; die / Plural → meine.", "ich → <b>mein</b>, du → <b>dein</b>. der/das noun → mein, die noun and plural → mein<b>e</b>: mein Bruder, meine Schwester."),
 "ihr": note("er / es → <b>sein</b>, sie → <b>ihr</b>: Tom und sein Hund, Anna und <b>ihr</b> Hund.", "er / es → sein, sie → <b>ihr</b>.", "er / es → <b>sein</b>, sie (she) → <b>ihr</b>: Tom und sein Hund, Anna und <b>ihr</b> Hund."),
 "unser": note("wir → <b>unser</b>, ihr → <b>euer</b> (eure!), sie → ihr, Sie → <b>Ihr</b>.", "wir → <b>unser</b>, ihr → euer / eure, Sie → Ihr.", "wir → <b>unser</b>, ihr → <b>euer</b> (eure!), sie (they) → ihr, Sie → <b>Ihr</b>."),
 "meinen": note("Akkusativ, мужской род → <b>-en</b>: Ich besuche <b>meinen</b> Bruder.", "Akkusativ maskulin → <b>-en</b>: Ich besuche <b>meinen</b> Bruder.", "Accusative, masculine → <b>-en</b>: Ich besuche <b>meinen</b> Bruder."),
}
T = """
P|mein|ich → mein|Das hier ist ___ Onkel.|mein|meine;meinen;meiner|Это мой дядя.|This is my uncle.
P|mein|ich → meine|Das ist ___ Schwester.|meine|mein;meinen;meiner|Это моя сестра.|This is my sister.
T|mein|du → dein|Ist das ___ Handy? (du)|dein||Это твой телефон?|Is this your phone?
E|mein|ich → meine|Das sind mein Eltern.|mein|meine|Это мои родители.|These are my parents.
P|mein|du → deine|Wie heißt ___ Mutter?|deine|dein;deinen;deiner|Как зовут твою маму?|What's your mother's name?
T|mein|ich → mein|Das ist ___ Kind. (ich, das Kind)|mein||Это мой ребёнок.|This is my child.
O|mein|ich → meine|Familie — die Tochter — ich — heißen Lea|Meine Tochter heißt Lea.||Семья — дочь — я — зваться Леа. — Мою дочь зовут Леа.|Family — the daughter — I — be called Lea. — My daughter is called Lea.
E|mein|du → dein|Wo wohnt deine Bruder?|deine|dein|Где живёт твой брат?|Where does your brother live?
P|mein|ich → meine|___ Kinder sind schon groß.|Meine|Mein;Meinen;Meiner|Мои дети уже большие.|My children are already grown up.
T|mein|du → deine|Sind das ___ Schuhe? (du)|deine||Это твои туфли?|Are these your shoes?
P|mein|du → dein|Wie alt ist ___ Opa?|dein|deine;deinen;deiner|Сколько лет твоему дедушке?|How old is your grandad?
O|mein|ich → mein|der Mann — ich — arbeiten — bei der Bahn|Mein Mann arbeitet bei der Bahn.|Bei der Bahn arbeitet mein Mann.|Муж — я — работать — на железной дороге. — Мой муж работает на железной дороге.|The husband — I — work — for the railway. — My husband works for the railway.
P|mein|ich → meine|Das ist ___ Wohnung.|meine|mein;meinen;meinem|Это моя квартира.|This is my flat.
P|ihr|er → sein|Tom und ___ Frau wohnen in Lüneburg.|seine|sein;ihre;ihr|Том и его жена живут в Люнебурге.|Tom and his wife live in Lüneburg.
P|ihr|sie → ihr|Anna und ___ Mann kommen heute.|ihr|ihre;sein;seine|Анна и её муж придут сегодня.|Anna and her husband are coming today.
T|ihr|sie → ihre|Maria sucht ___ Brille. (sie)|ihre||Мария ищет свои очки.|Maria is looking for her glasses.
E|ihr|sie → ihr|Lisa ruft sein Vater an.|sein|ihren|Лиза звонит своему папе.|Lisa calls her father.
P|ihr|er → sein|Peter und ___ Hund spielen im Park.|sein|ihr;seine;seinen|Петер и его собака играют в парке.|Peter and his dog are playing in the park.
T|ihr|er → sein|Das ist Herr Klein und das ist ___ Auto. (er)|sein||Это господин Кляйн, а это его машина.|This is Mr Klein and this is his car.
O|ihr|sie → ihre|Frau Berg — die Tochter — studieren — in Hamburg|Ihre Tochter studiert in Hamburg.|In Hamburg studiert ihre Tochter.|Госпожа Берг — дочь — учиться — в Гамбурге. — Её дочь учится в Гамбурге.|Mrs Berg — the daughter — study — in Hamburg. — Her daughter studies in Hamburg.
E|ihr|er → seine|Max hat eine Katze. Er liebt ihre Katze sehr.|ihre|seine|У Макса есть кошка. Он очень любит свою кошку.|Max has a cat. He loves his cat very much.
P|ihr|sie → ihr|Lena und ___ Bruder spielen.|ihr|sein;ihre;seine|Лена и её брат играют.|Lena and her brother are playing.
T|ihr|er → seine|Ben besucht ___ Oma. (er)|seine||Бен навещает свою бабушку.|Ben visits his grandma.
O|ihr|er → sein|Jan — das Fahrrad — er — ist neu|Sein Fahrrad ist neu.||Ян — велосипед — он — новый. — Его велосипед новый.|Jan — the bike — he — is new. — His bike is new.
P|ihr|sie → ihre|Wo sind Annas Kinder? — ___ Kinder sind in der Schule.|Ihre|Seine;Ihr;Sein|Где дети Анны? — Её дети в школе.|Where are Anna's children? — Her children are at school.
P|ihr|es → sein|Das Kind sucht ___ Ball.|seinen|ihren;sein;seiner|Ребёнок ищет свой мяч.|The child is looking for its ball.
P|unser|wir → unser|Das ist ___ Haus.|unser|unsere;unseren;unserer|Это наш дом.|This is our house.
P|unser|wir → unsere|___ Kinder gehen in die Schule.|Unsere|Unser;Unseren;Unserem|Наши дети ходят в школу.|Our children go to school.
T|unser|ihr → euer|Ist das ___ Auto? (ihr)|euer||Это ваша машина?|Is this your car?
E|unser|ihr → eure|Wo ist euer Wohnung?|euer|eure|Где ваша квартира?|Where's your flat?
P|unser|Sie → Ihr|Herr Wolf, ist das ___ Koffer?|Ihr|Ihre;Sein;Euer|Господин Вольф, это ваш чемодан?|Mr Wolf, is this your suitcase?
T|unser|Sie → Ihre|Wie ist ___ Adresse, Frau Kurz? (Sie)|Ihre||Какой у вас адрес, госпожа Курц?|What's your address, Mrs Kurz?
O|unser|wir → unsere|die Wohnung — wir — sein — klein|Unsere Wohnung ist klein.||Квартира — мы — быть — маленькая. — Наша квартира маленькая.|The flat — we — be — small. — Our flat is small.
E|unser|ihr → eure|Kinder, wo sind euer Jacken?|euer|eure|Дети, где ваши куртки?|Kids, where are your jackets?
P|unser|sie → ihr|Die Nachbarn verkaufen ___ Auto.|ihr|ihre;ihren;ihrem|Соседи продают свою машину.|The neighbours are selling their car.
T|unser|wir → unser|___ Lehrer heißt Herr Schmidt. (wir)|Unser||Нашего учителя зовут господин Шмидт.|Our teacher is called Mr Schmidt.
O|unser|Sie → Ihr|der Name — Sie — wie|Wie ist Ihr Name?||Имя — вы — как. — Как ваше имя?|The name — you — how. — What's your name?
P|unser|ihr → eure|Wo wohnen ___ Eltern, Anna und Ben?|eure|euer;euren;eurer|Где живут ваши родители, Анна и Бен?|Where do your parents live, Anna and Ben?
P|unser|Sie → Ihre|Ihre ___ ist schön, Frau Lang.|Wohnung|Haus;Garten;Zimmer|Ваша квартира красивая, госпожа Ланг.|Your flat is nice, Mrs Lang.
P|meinen|Akk: meinen|Morgen besuche ich ___ Cousin.|meinen|mein;meine;meinem|Завтра я навещу двоюродного брата.|Tomorrow I'm visiting my cousin.
P|meinen|Akk: deinen|Hast du ___ Pass dabei?|deinen|dein;deine;deinem|Паспорт у тебя с собой?|Have you got your passport with you?
T|meinen|Akk: seinen|Er sucht ___ Pass. (er)|seinen||Он ищет свой паспорт.|He's looking for his passport.
E|meinen|Akk: meinen|Ich vermisse mein Sohn sehr.|mein|meinen|Я очень скучаю по сыну.|I miss my son a lot.
P|meinen|Akk: meine|Ich rufe ___ Mutter an.|meine|meinen;mein;meinem|Я звоню маме.|I'm calling my mother.
T|meinen|Akk: unseren|Wir verkaufen ___ Tisch. (wir)|unseren||Мы продаём наш стол.|We're selling our table.
O|meinen|Akk: meinen|ich — der Mantel — nicht — finden|Ich finde meinen Mantel nicht.|Meinen Mantel finde ich nicht.|Я — пальто — не — найти. — Я не могу найти своё пальто.|I — the coat — not — find. — I can't find my coat.
E|meinen|Akk: ihren|Sie besucht ihr Vater.|ihr|ihren|Она навещает своего папу.|She's visiting her father.
P|meinen|Akk: das bleibt|Ich verkaufe ___ Auto.|mein|meinen;meine;meinem|Я продаю свою машину.|I'm selling my car.
T|meinen|Akk: deinen|Kennst du ___ Nachbarn? (du, der Nachbar)|deinen||Ты знаешь своего соседа?|Do you know your neighbour?
O|meinen|Akk: ihren|Lisa — der Freund — anrufen|Lisa ruft ihren Freund an.||Лиза — друг — позвонить. — Лиза звонит своему парню.|Lisa — the boyfriend — call. — Lisa calls her boyfriend.
P|meinen|Akk: euren|Habt ihr ___ Hund dabei?|euren|euer;eure;eurem|Вы взяли с собой свою собаку?|Have you got your dog with you?
"""
TAB = lambda h: table(["", "der / das", "die / Plural", "den (Akk)"], [["ich", "<b>mein</b>", "<b>meine</b>", "<b>meinen</b>"], ["du", "dein", "deine", "deinen"], ["er / es", "sein", "seine", "seinen"], ["sie", "<b>ihr</b>", "ihre", "ihren"], ["wir", "<b>unser</b>", "unsere", "unseren"], ["ihr", "euer", "<b>eure</b>", "euren"], ["sie / Sie", "ihr / Ihr", "ihre / Ihre", "ihren / Ihren"]])
def B(lang):
    if lang == "ru":
        return ("<p>Притяжательные слова (мой, твой, его …) зависят от того, <b>чьё</b> (ich → mein, du → dein, er → sein, sie → <b>ihr</b>, wir → unser, ihr → euer, Sie → Ihr), "
                "а окончание — от <b>слова после них</b>: как у ein — der/das-слово без окончания, die-слово и множественное число → <b>-e</b>, Akkusativ мужского рода → <b>-en</b>.</p>" + TAB(None),
                ["Чей? → выбираем слово: mein, dein, sein, ihr, unser, euer, Ihr.", "Чего? → окончание: Bruder → mein, Schwester → mein<b>e</b>, Eltern → mein<b>e</b>.", "Его → <b>sein</b>, её → <b>ihr</b> (не путать!).", "Кого? (мужской род) → mein<b>en</b>: Ich besuche meinen Bruder."],
                [("mein Bruder · meine Schwester", "мой брат · моя сестра"), ("Anna und ihr Mann", "Анна и её муж"), ("Unsere Kinder sind groß.", "Наши дети большие."), ("Ich besuche meinen Bruder.", "Я навещаю брата.")],
                ["✗ <b>mein</b> Eltern → ✓ <b>meine</b> Eltern", "✗ Lisa ruft <b>sein</b> Vater an → ✓ <b>ihren</b> Vater", "✗ <b>euer</b> Wohnung → ✓ <b>eure</b> Wohnung", "✗ Ich liebe <b>mein</b> Mann → ✓ <b>meinen</b> Mann"])
    if lang == "de":
        return ("<p>Possessivartikel: Wem gehört es? ich → mein, du → dein, er → sein, sie → <b>ihr</b>, wir → <b>unser</b>, ihr → euer, Sie → Ihr. Endung wie bei ein: die / Plural → -e, Akkusativ maskulin → -en.</p>" + TAB(None),
                ["Wem? → mein, dein, sein, ihr, unser, euer, Ihr.", "die / Plural → <b>-e</b>.", "er → sein, sie → <b>ihr</b>.", "Akk. maskulin → <b>meinen</b>."],
                [("mein Bruder · meine Schwester", ""), ("Anna und ihr Mann", ""), ("Unsere Kinder sind groß.", ""), ("Ich besuche meinen Bruder.", "")],
                ["✗ <b>mein</b> Eltern → ✓ <b>meine</b> Eltern", "✗ Lisa ruft <b>sein</b> Vater an → ✓ <b>ihren</b> Vater", "✗ <b>euer</b> Wohnung → ✓ <b>eure</b> Wohnung", "✗ Ich liebe <b>mein</b> Mann → ✓ <b>meinen</b> Mann"])
    return ("<p>Possessives (my, your, his …) depend on <b>whose</b> it is (ich → mein, du → dein, er → sein, sie → <b>ihr</b>, wir → unser, ihr → euer, Sie → Ihr), "
            "and the ending depends on the <b>noun after them</b>, like ein: der/das noun no ending, die noun and plural → <b>-e</b>, masculine accusative → <b>-en</b>.</p>" + TAB(None),
            ["Whose? → pick the word: mein, dein, sein, ihr, unser, euer, Ihr.", "Which noun? → the ending: Bruder → mein, Schwester → mein<b>e</b>, Eltern → mein<b>e</b>.", "His → <b>sein</b>, her → <b>ihr</b> (don't mix them up!).", "Masculine object → mein<b>en</b>: Ich besuche meinen Bruder."],
            [("mein Bruder · meine Schwester", "my brother · my sister"), ("Anna und ihr Mann", "Anna and her husband"), ("Unsere Kinder sind groß.", "Our children are grown up."), ("Ich besuche meinen Bruder.", "I'm visiting my brother.")],
            ["✗ <b>mein</b> Eltern → ✓ <b>meine</b> Eltern", "✗ Lisa ruft <b>sein</b> Vater an → ✓ <b>ihren</b> Vater", "✗ <b>euer</b> Wohnung → ✓ <b>eure</b> Wohnung", "✗ Ich liebe <b>mein</b> Mann → ✓ <b>meinen</b> Mann"])

RULE = rule(ELS, T, "mein Bruder · meine Schwester", {l: B(l) for l in ("ru", "de", "en")})
