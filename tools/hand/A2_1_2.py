# A2.1.2 Possessivartikel (Wiederholung)
from _lib import rule, note, table

ELS = {
 "mein": note("Nominativ m/n и Akkusativ n → без окончания: <b>mein</b> Bruder, <b>mein</b> Kind.", "Nominativ m/n und Akkusativ n → ohne Endung: <b>mein</b> Bruder, <b>mein</b> Kind.", "Nominative m/n and accusative n → no ending: <b>mein</b> Bruder, <b>mein</b> Kind."),
 "meine": note("Женский род и множественное (Nom/Akk) → <b>-e</b>: <b>meine</b> Mutter, <b>meine</b> Eltern.", "Feminin und Plural (Nom/Akk) → <b>-e</b>: <b>meine</b> Mutter, <b>meine</b> Eltern.", "Feminine and plural (nom./acc.) → <b>-e</b>: <b>meine</b> Mutter, <b>meine</b> Eltern."),
 "meinen": note("Akkusativ мужского рода (<b>meinen</b> Bruder) и Dativ мн. (mit <b>meinen</b> Kinder<b>n</b>).", "Akkusativ maskulin (<b>meinen</b> Bruder) und Dativ Plural (mit <b>meinen</b> Kinder<b>n</b>).", "Accusative masculine (<b>meinen</b> Bruder) and dative plural (mit <b>meinen</b> Kinder<b>n</b>)."),
 "meinem": note("Dativ мужского и среднего рода → <b>-em</b>: mit <b>meinem</b> Bruder.", "Dativ maskulin und neutrum → <b>-em</b>: mit <b>meinem</b> Bruder.", "Dative masculine and neuter → <b>-em</b>: mit <b>meinem</b> Bruder."),
 "meiner": note("Dativ женского рода → <b>-er</b>: bei <b>meiner</b> Tante.", "Dativ feminin → <b>-er</b>: bei <b>meiner</b> Tante.", "Dative feminine → <b>-er</b>: bei <b>meiner</b> Tante."),
}
T = """
P|mein|Nom m|Das ist ___ Bruder.|mein|meine;meinen;meinem|Это мой брат.|This is my brother.
P|mein|Nom n|Wo ist ___ Handy?|mein|meine;meinen;meiner|Где мой телефон?|Where's my phone?
T|mein|Nom m (dein)|Ist das ___ Schlüssel? (dein)|dein||Это твой ключ?|Is that your key?
E|mein|Nom m (sein)|Seine Vater arbeitet in einer Bank.|Seine|Sein|Его отец работает в банке.|His father works in a bank.
P|mein|Akk n|Ich habe ___ Fahrrad verkauft.|mein|meinen;meine;meinem|Я продал свой велосипед.|I've sold my bike.
T|mein|Nom m (unser)|___ Sohn geht in die Schule. (unser)|Unser||Наш сын ходит в школу.|Our son goes to school.
P|mein|Nom n (ihr)|___ Kind ist drei Jahre alt. (sie, Sg.)|Ihr|Ihre;Ihren;Ihrem|Её ребёнку три года.|Her child is three years old.
E|mein|Akk n (euer)|Habt ihr euren Auto verkauft?|euren|euer|Вы продали свою машину?|Have you sold your car?
P|mein|Nom m (Ihr)|Herr Klein, ist das ___ Mantel?|Ihr|Ihre;Ihren;Ihrem|Господин Кляйн, это ваше пальто?|Mr Klein, is that your coat?
T|mein|Akk n|Hast du ___ Buch gesehen? (mein)|mein||Ты видел мою книгу?|Have you seen my book?
P|meine|Nom f|Das ist ___ Mutter.|meine|mein;meinen;meiner|Это моя мама.|This is my mother.
P|meine|Nom Pl|___ Eltern wohnen in Polen.|Meine|Mein;Meinen;Meinem|Мои родители живут в Польше.|My parents live in Poland.
T|meine|Akk f (dein)|Ich habe ___ Tasche gefunden. (dein)|deine||Я нашёл твою сумку.|I've found your bag.
E|meine|Nom f (sein)|Sein Frau kommt aus Spanien.|Sein|Seine|Его жена из Испании.|His wife is from Spain.
P|meine|Akk Pl|Ich besuche ___ Großeltern.|meine|meinen;mein;meinem|Я навещаю бабушку с дедушкой.|I'm visiting my grandparents.
T|meine|Nom f (ihr)|___ Schwester heißt Lena. (sie, Sg.)|Ihre||Её сестру зовут Лена.|Her sister is called Lena.
P|meine|Akk f (unser)|Wir verkaufen ___ Wohnung.|unsere|unser;unseren;unserer|Мы продаём свою квартиру.|We're selling our flat.
E|meine|Nom Pl (euer)|Wo sind euer Kinder?|euer|eure|Где ваши дети?|Where are your children?
P|meine|Nom f (Ihr)|Frau Weber, ist das ___ Tochter?|Ihre|Ihr;Ihren;Ihrer|Госпожа Вебер, это ваша дочь?|Ms Weber, is that your daughter?
T|meine|Akk Pl|Ich suche ___ Schuhe. (mein)|meine||Я ищу свои туфли.|I'm looking for my shoes.
P|meinen|Akk m|Ich besuche ___ Bruder.|meinen|mein;meinem;meine|Я навещаю брата.|I'm visiting my brother.
P|meinen|Akk m (dein)|Hast du ___ Ausweis dabei?|deinen|dein;deinem;deine|У тебя с собой удостоверение?|Do you have your ID with you?
T|meinen|Akk m (sein)|Er sucht ___ Schlüssel. (sein)|seinen||Он ищет свой ключ.|He's looking for his key.
E|meinen|Akk m|Ich liebe mein Mann.|mein|meinen|Я люблю своего мужа.|I love my husband.
P|meinen|Dat Pl|Ich spiele mit ___ Kindern.|meinen|meinem;meine;meiner|Я играю со своими детьми.|I'm playing with my children.
T|meinen|Akk m (unser)|Wir haben ___ Urlaub gebucht. (unser)|unseren|unsren|Мы забронировали наш отпуск.|We've booked our holiday.
P|meinen|Akk m (ihr)|Sie ruft ___ Vater an. (sie, Sg.)|ihren|ihr;ihrem;ihre|Она звонит своему отцу.|She's calling her father.
E|meinen|Dat Pl|Wir fahren mit unseren Freunde in Urlaub.|Freunde|Freunden|Мы едем в отпуск со своими друзьями.|We're going on holiday with our friends.
P|meinen|Akk m (Ihr)|Haben Sie ___ Pass dabei?|Ihren|Ihr;Ihrem;Ihre|У вас с собой паспорт?|Do you have your passport with you?
T|meinen|Akk m|Ich vermisse ___ Hund. (mein)|meinen||Я скучаю по своей собаке.|I miss my dog.
P|meinem|Dat m|Ich spreche mit ___ Bruder.|meinem|meinen;meiner;mein|Я говорю с братом.|I'm talking to my brother.
P|meinem|Dat n|Ich fahre mit ___ Fahrrad zur Arbeit.|meinem|meinen;mein;meiner|Я езжу на работу на велосипеде.|I cycle to work.
T|meinem|Dat m (dein)|Wie geht es ___ Vater? (dein)|deinem||Как дела у твоего отца?|How is your father?
E|meinem|Dat m|Ich wohne bei meinen Onkel.|meinen|meinem|Я живу у дяди.|I live with my uncle.
P|meinem|Dat m (sein)|Er hilft ___ Freund beim Umzug.|seinem|seinen;sein;seiner|Он помогает другу с переездом.|He's helping his friend move.
T|meinem|Dat n (ihr)|Sie spielt mit ___ Kind. (sie, Sg.)|ihrem||Она играет со своим ребёнком.|She's playing with her child.
P|meinem|Dat m (unser)|Wir gratulieren ___ Lehrer.|unserem|unseren;unser;unserer|Мы поздравляем нашего учителя.|We're congratulating our teacher.
E|meinem|Dat n|Was machst du mit deinen Geld?|deinen|deinem|Что ты делаешь со своими деньгами?|What are you doing with your money?
P|meinem|Dat m (Ihr)|Sprechen Sie mit ___ Chef!|Ihrem|Ihren;Ihr;Ihrer|Поговорите со своим начальником!|Talk to your boss!
T|meinem|Dat m|Ich schenke ___ Sohn ein Buch. (mein)|meinem||Я дарю сыну книгу.|I'm giving my son a book.
P|meiner|Dat f|Ich wohne bei ___ Tante.|meiner|meine;meinem;meinen|Я живу у тёти.|I live with my aunt.
P|meiner|Dat f (dein)|Wie geht es ___ Mutter?|deiner|deine;deinem;deinen|Как дела у твоей мамы?|How is your mother?
T|meiner|Dat f (sein)|Er telefoniert mit ___ Freundin. (sein)|seiner||Он разговаривает по телефону со своей девушкой.|He's on the phone to his girlfriend.
E|meiner|Dat f|Ich gehe mit meine Schwester ins Kino.|meine|meiner|Я иду в кино с сестрой.|I'm going to the cinema with my sister.
P|meiner|Dat f (ihr)|Sie hilft ___ Oma. (sie, Sg.)|ihrer|ihre;ihrem;ihren|Она помогает своей бабушке.|She helps her grandma.
T|meiner|Dat f (unser)|Wir arbeiten in ___ Firma seit zehn Jahren. (unser)|unserer|unsrer|Мы работаем в нашей фирме десять лет.|We've worked at our company for ten years.
E|meiner|Dat f|Er wohnt mit seine Familie in Hamburg.|seine|seiner|Он живёт с семьёй в Гамбурге.|He lives with his family in Hamburg.
P|meiner|Dat f (Ihr)|Frau Klein, wie geht es ___ Tochter?|Ihrer|Ihre;Ihrem;Ihren|Госпожа Кляйн, как дела у вашей дочери?|Ms Klein, how is your daughter?
O|meinem|Dat m|Mit wem sprichst du? (Bruder)|Ich spreche mit meinem Bruder.||С кем ты говоришь? (брат) — С братом.|Who are you talking to? (brother) — I'm talking to my brother.
O|meiner|Dat f|Wo wohnst du? (Tante)|Ich wohne bei meiner Tante.||Где ты живёшь? (тётя) — У тёти.|Where do you live? (aunt) — I live with my aunt.
O|meinen|Akk m|Wen besuchst du? (Bruder)|Ich besuche meinen Bruder.||Кого ты навещаешь? (брат) — Брата.|Who are you visiting? (brother) — I'm visiting my brother.
"""
TAB = lambda: table(["", "m", "f", "n", "Pl."], [["Nom", "<b>mein</b>", "mein<b>e</b>", "<b>mein</b>", "mein<b>e</b>"], ["Akk", "mein<b>en</b>", "mein<b>e</b>", "<b>mein</b>", "mein<b>e</b>"], ["Dat", "mein<b>em</b>", "mein<b>er</b>", "mein<b>em</b>", "mein<b>en</b> …-n"]])
def B(lang):
    if lang == "ru":
        return ("<p>Притяжательные слова (mein, dein, sein, ihr, unser, euer, Ihr) склоняются <b>как ein / kein</b>. Окончание зависит от рода и падежа существительного, а не от владельца. "
                "Akkusativ м. р. — mein<b>en</b>, Dativ — mein<b>em</b> (m, n) / mein<b>er</b> (f), Dativ мн. — mein<b>en</b> + -n у существительного.</p>" + TAB(),
                ["Чьё? → выбери слово: ich → mein, du → dein, er → sein, sie → ihr, wir → unser, ihr → euer, Sie → Ihr.", "Какой род у вещи и какой падеж? → окончание как у ein: mein<b>en</b> Bruder (Akk m).",
                 "После mit, bei, zu, von, aus, nach — Dativ: mit mein<b>em</b> Bruder, bei mein<b>er</b> Tante.", "Окончание определяет вещь: <b>seine</b> Frau (его жена), <b>ihr</b> Mann (её муж)."],
                [("Ich wohne bei meiner Tante.", "Я живу у тёти."), ("Ich spreche mit meinem Bruder.", "Я говорю с братом."), ("Ich besuche meinen Vater.", "Я навещаю отца."), ("Ich spiele mit meinen Kindern.", "Я играю со своими детьми.")],
                ["✗ Ich liebe <b>mein</b> Mann → ✓ <b>meinen</b> Mann (Akk m)", "✗ mit <b>meine</b> Schwester → ✓ mit <b>meiner</b> Schwester (Dat f)",
                 "✗ <b>Seine</b> Vater → ✓ <b>Sein</b> Vater", "✗ mit unseren Freund<b>e</b> → ✓ mit unseren Freund<b>en</b>"])
    if lang == "de":
        return ("<p>Possessivartikel (mein, dein, sein, ihr, unser, euer, Ihr) haben dieselben Endungen <b>wie ein / kein</b>. Die Endung hängt vom Nomen ab, nicht vom Besitzer. "
                "Akkusativ maskulin — mein<b>en</b>, Dativ — mein<b>em</b> (m, n) / mein<b>er</b> (f), Dativ Plural — mein<b>en</b> + -n am Nomen.</p>" + TAB(),
                ["Wessen? → ich → mein, du → dein, er → sein, sie → ihr, wir → unser, ihr → euer, Sie → Ihr.", "Genus und Kasus des Nomens? → Endung wie bei ein: mein<b>en</b> Bruder (Akk m).",
                 "Nach mit, bei, zu, von, aus, nach — Dativ: mit mein<b>em</b> Bruder, bei mein<b>er</b> Tante.", "Die Endung richtet sich nach dem Nomen: <b>seine</b> Frau, <b>ihr</b> Mann."],
                [("Ich wohne bei meiner Tante.", ""), ("Ich spreche mit meinem Bruder.", ""), ("Ich besuche meinen Vater.", ""), ("Ich spiele mit meinen Kindern.", "")],
                ["✗ Ich liebe <b>mein</b> Mann → ✓ <b>meinen</b> Mann (Akk m)", "✗ mit <b>meine</b> Schwester → ✓ mit <b>meiner</b> Schwester (Dat f)",
                 "✗ <b>Seine</b> Vater → ✓ <b>Sein</b> Vater", "✗ mit unseren Freund<b>e</b> → ✓ mit unseren Freund<b>en</b>"])
    return ("<p>Possessives (mein, dein, sein, ihr, unser, euer, Ihr) take the same endings <b>as ein / kein</b>. The ending depends on the noun, not on the owner. "
            "Accusative masculine — mein<b>en</b>, dative — mein<b>em</b> (m, n) / mein<b>er</b> (f), dative plural — mein<b>en</b> + -n on the noun.</p>" + TAB(),
            ["Whose? → ich → mein, du → dein, er → sein, sie → ihr, wir → unser, ihr → euer, Sie → Ihr.", "The noun's gender and case? → ending as with ein: mein<b>en</b> Bruder (acc. m).",
             "After mit, bei, zu, von, aus, nach — dative: mit mein<b>em</b> Bruder, bei mein<b>er</b> Tante.", "The ending follows the noun: <b>seine</b> Frau (his wife), <b>ihr</b> Mann (her husband)."],
            [("Ich wohne bei meiner Tante.", "I live with my aunt."), ("Ich spreche mit meinem Bruder.", "I'm talking to my brother."), ("Ich besuche meinen Vater.", "I'm visiting my father."), ("Ich spiele mit meinen Kindern.", "I'm playing with my children.")],
            ["✗ Ich liebe <b>mein</b> Mann → ✓ <b>meinen</b> Mann (acc. m)", "✗ mit <b>meine</b> Schwester → ✓ mit <b>meiner</b> Schwester (dat. f)",
             "✗ <b>Seine</b> Vater → ✓ <b>Sein</b> Vater", "✗ mit unseren Freund<b>e</b> → ✓ mit unseren Freund<b>en</b>"])

RULE = rule(ELS, T, "mit meinem Bruder · für meine Familie", {l: B(l) for l in ("ru", "de", "en")})
