# A1.1.4 du oder Sie
from _lib import rule, note, table

ELS = {
 "duzen": note("<b>du</b> (duzen) — семья, друзья, дети, одноклассники по курсу: Wie heißt <b>du</b>? Глагол на -st.", "<b>duzen</b>: Familie, Freunde, Kinder: Wie heißt du?", "<b>du</b> (duzen) — family, friends, children, classmates: Wie heißt <b>du</b>? Verb in -st."),
 "siezen": note("<b>Sie</b> (siezen) — незнакомые взрослые, врач, начальник, учреждения. Всегда с большой буквы, глагол на -en: Wie heißen <b>Sie</b>?", "<b>siezen</b>: Fremde, Ämter, Arzt: Wie heißen Sie? (groß, Verb -en)", "<b>Sie</b> (siezen) — adult strangers, the doctor, the boss, offices. Always capitalised, verb in -en: Wie heißen <b>Sie</b>?"),
 "Ihr": note("«Твой» → dein, «ваш» (вежливо) → <b>Ihr</b> (с большой буквы): Ist das dein Handy? / Ist das <b>Ihr</b> Handy?", "dein ↔ <b>Ihr</b>: Ist das Ihr Handy?", "\"Your\" informal → dein, polite → <b>Ihr</b> (capitalised): Ist das dein Handy? / Ist das <b>Ihr</b> Handy?"),
 "Tschüss": note("С du: Hallo! / <b>Tschüss</b>! Wie geht's dir? С Sie: Guten Tag! / Auf Wiedersehen! Wie geht es Ihnen?", "du: Hallo / <b>Tschüss</b>. Sie: Guten Tag / Auf Wiedersehen.", "With du: Hallo! / <b>Tschüss</b>! Wie geht's dir? With Sie: Guten Tag! / Auf Wiedersehen! Wie geht es Ihnen?"),
}
T = """
P|duzen|du|Hallo Tim! Wie geht's ___?|dir|Ihnen;Sie;du|Привет, Тим! Как дела?|Hi Tim! How are you?
P|duzen|du|Mama, ___ du mir helfen?|kannst|können;kann;könnt|Мама, ты можешь мне помочь?|Mum, can you help me?
T|duzen|du|Hey, wie heißt ___? Ich bin Mia.|du||Эй, как тебя зовут? Я Мия.|Hey, what's your name? I'm Mia.
E|duzen|du|Hallo Lisa, woher kommen du?|kommen|kommst|Привет, Лиза, откуда ты?|Hi Lisa, where are you from?
O|duzen|du|Freund: du — heute — Zeit — haben?|Hast du heute Zeit?||Другу: ты — сегодня — время — иметь? — У тебя сегодня есть время?|To a friend: you — today — time — have? — Have you got time today?
P|duzen|du|Paul, ___ du Kaffee oder Tee?|möchtest|möchten;möchte;möchtet|Пауль, ты хочешь кофе или чай?|Paul, would you like coffee or tea?
T|duzen|du|Oma, ___ du mit uns? (kommen)|kommst||Бабушка, ты пойдёшь с нами?|Grandma, are you coming with us?
E|duzen|du|Lisa, kannst Sie mir helfen?|Sie|du|Лиза, ты можешь мне помочь?|Lisa, can you help me?
P|duzen|du|Im Kurs: Ali, woher ___ du?|kommst|kommen;kommt;komme|На курсе: Али, ты откуда?|In class: Ali, where are you from?
O|duzen|du|Bruder: du — wo — wohnen?|Wo wohnst du?||Брату: ты — где — жить? — Где ты живёшь?|To your brother: you — where — live? — Where do you live?
T|duzen|du|Kind, wie alt ___ du? (sein)|bist||Малыш, сколько тебе лет?|How old are you, little one?
P|duzen|du|Sara, ___ du morgen mit ins Kino?|kommst|kommen;Sie kommen;kommt|Сара, ты пойдёшь завтра в кино?|Sara, are you coming to the cinema tomorrow?
P|siezen|Sie|Guten Tag, Frau Weber. Wie geht es ___?|Ihnen|dir;Sie;du|Добрый день, госпожа Вебер. Как ваши дела?|Hello, Mrs Weber. How are you?
P|siezen|Sie|Herr Doktor, ___ Sie mir helfen?|können|kannst;kann;könnt|Доктор, вы можете мне помочь?|Doctor, can you help me?
T|siezen|Sie|Herr Wolf, wie heißen ___ mit Vornamen?|Sie||Господин Вольф, как вас зовут (имя)?|Mr Wolf, what's your first name?
E|siezen|Sie|Woher kommst Sie, Herr Novak?|kommst|kommen|Откуда вы, господин Новак?|Where are you from, Mr Novak?
O|siezen|Sie|im Amt: Sie — hier — unterschreiben|Unterschreiben Sie hier.||В учреждении: вы — здесь — подписать. — Распишитесь здесь.|At the office: you — here — sign. — Sign here.
P|siezen|Sie|Entschuldigung, ___ Sie Deutsch?|sprechen|sprichst;spricht;sprecht|Извините, вы говорите по-немецки?|Excuse me, do you speak German?
T|siezen|Sie|Frau Kaya, wo ___ Sie? (wohnen)|wohnen||Госпожа Кая, где вы живёте?|Mrs Kaya, where do you live?
E|siezen|Sie|Guten Tag! Wie heißen sie, bitte?|sie|Sie|Как вас зовут? (на ресепшене)|What's your name? (at reception)
P|siezen|Sie|Chef: Herr Brandt, ___ Sie heute Zeit?|haben|hast;hat;habt|Господин Брандт, у вас сегодня есть время?|Mr Brandt, do you have time today?
O|siezen|Sie|Arzt: Sie — viel — Wasser — trinken|Trinken Sie viel Wasser.||Врач: вы — много — воды — пить. — Пейте много воды.|Doctor: you — a lot — water — drink. — Drink lots of water.
T|siezen|Sie|Was ___ Sie von Beruf? (sein)|sind||Кто вы по профессии?|What do you do for a living?
P|siezen|Sie|Entschuldigung, ___ Sie, wo der Bahnhof ist?|wissen|weißt;weiß;wisst|Извините, вы знаете, где вокзал?|Excuse me, do you know where the station is?
T|siezen|Sie|Möchten ___ einen Kaffee, Frau Doktor?|Sie||Хотите кофе, доктор?|Would you like a coffee, doctor?
P|Ihr|Ihr|Herr Lang, ist das ___ Schirm?|Ihr|dein;Ihre;euer|Господин Ланг, это ваш зонт?|Mr Lang, is this your umbrella?
P|Ihr|dein|Tom, ist das ___ Handy?|dein|Ihr;deine;du|Том, это твой телефон?|Tom, is this your phone?
T|Ihr|Ihr|Frau Klein, wie ist ___ Adresse? (Sie)|Ihre||Госпожа Кляйн, какой у вас адрес?|Mrs Klein, what's your address?
E|Ihr|Ihr|Herr Doktor, wie ist deine Telefonnummer?|deine|Ihre|Доктор, какой у вас номер телефона?|Doctor, what's your phone number?
O|Ihr|Ihr|Beamtin: Ihr Pass — bitte|Ihren Pass, bitte.|Bitte Ihren Pass.|Служащая: ваш паспорт — пожалуйста. — Ваш паспорт, пожалуйста.|Official: your passport — please. — Your passport, please.
P|Ihr|dein|Mia, wo ist ___ Mama?|deine|Ihre;dein;du|Мия, где твоя мама?|Mia, where's your mum?
T|Ihr|dein|Lisa, wie heißt ___ Bruder? (du)|dein||Лиза, как зовут твоего брата?|Lisa, what's your brother called?
E|Ihr|dein|Ben, ist das Ihr Fahrrad? Wir sind doch Freunde.|Ihr|dein|Бен, это твой велосипед? Мы же друзья.|Ben, is this your bike? We're friends, after all.
P|Ihr|Ihr|Herr Novak, wie ist ___ Name, bitte?|Ihr|dein;Sie;Ihnen|Господин Новак, как ваше имя, пожалуйста?|Mr Novak, what's your name, please?
O|Ihr|Ihr|Arzt: Ihre Karte — bitte|Ihre Karte, bitte.|Bitte Ihre Karte.|Врач: ваша карточка — пожалуйста. — Вашу карточку, пожалуйста.|Doctor: your card — please. — Your card, please.
P|Ihr|Ihr|Frau Novak, sind das ___ Kinder?|Ihre|deine;Ihr;eure|Госпожа Новак, это ваши дети?|Mrs Novak, are these your children?
T|Ihr|dein|Hey Max, ist das ___ Jacke? (du)|deine||Эй, Макс, это твоя куртка?|Hey Max, is this your jacket?
P|Tschüss|du|Bis morgen, Anna! ___!|Tschüss|Auf Wiedersehen, Frau Anna;Guten Tag;Sehr geehrte|До завтра, Анна! Пока!|See you tomorrow, Anna! Bye!
P|Tschüss|Sie|Vielen Dank, Herr Doktor. ___!|Auf Wiedersehen|Tschüss;Hallo;Ciao|Большое спасибо, доктор. До свидания!|Thank you very much, doctor. Goodbye!
T|Tschüss|du|___, Lea! Wie geht's?|Hallo|Hi;Hey;Moin;Servus;Na|Привет, Леа! Как дела?|Hi Lea! How are you?
E|Tschüss|Sie|Guten Tag, Frau Schulz. Wie geht's dir?|dir|Ihnen|Добрый день, госпожа Шульц. Как ваши дела?|Hello, Mrs Schulz. How are you?
O|Tschüss|Sie|Begrüßung: Herr Wolf — guten Morgen|Guten Morgen, Herr Wolf.|Herr Wolf, guten Morgen.|Приветствие: господин Вольф — доброе утро. — Доброе утро, господин Вольф.|Greeting: Mr Wolf — good morning. — Good morning, Mr Wolf.
P|Tschüss|Sie|Am Telefon (Amt): ___, hier ist Petrova.|Guten Tag|Hey;Tschüss;Hallo, Süße|По телефону (учреждение): Добрый день, это Петрова.|On the phone (office): Good afternoon, this is Petrova.
T|Tschüss|Sie|Auf ___, Herr Becker!|Wiedersehen||До свидания, господин Беккер!|Goodbye, Mr Becker!
E|Tschüss|du|Hallo Tim! Wie geht es Ihnen?|Ihnen|dir|Привет, Тим! Как дела?|Hi Tim! How are you?
O|Tschüss|du|Freundin: bis bald — tschüss|Tschüss, bis bald!|Bis bald, tschüss!|Подруге: до скорого — пока. — Пока, до скорого!|To a friend: see you soon — bye. — Bye, see you soon!
P|Tschüss|du|Hallo Jonas! Wie ___ es dir?|geht|gehst;gehen;geht's|Привет, Йонас! Как у тебя дела?|Hi Jonas! How are you?
T|Tschüss|Sie|Wie geht es ___, Frau Berg? (Sie)|Ihnen||Как ваши дела, госпожа Берг?|How are you, Mrs Berg?
P|Tschüss|du|Gute Nacht, mein Schatz! ___ gut!|Schlaf|Schlafen Sie;Schläfst;Schlaft|Спокойной ночи, солнышко! Спи сладко!|Good night, darling! Sleep well!
P|Tschüss|Sie|Schönen Tag noch, Frau Meier! — ___, gleichfalls!|Danke|Bitte;Entschuldigung;Hallo|Хорошего дня, госпожа Майер! — Спасибо, и вам!|Have a nice day, Mrs Meier! — Thanks, you too!
"""
TAB = lambda h: table(["", "du (duzen)", "Sie (siezen)"], [["Кому / Wem / To whom", "Familie, Freunde, Kinder", "Fremde, Arzt, Chef, Amt"], ["Verb", "Wie heißt du?", "Wie heißen Sie?"], ["dir / Ihnen", "Wie geht's dir?", "Wie geht es Ihnen?"], ["dein / Ihr", "dein Handy", "<b>Ihr</b> Handy"], ["Gruß", "Hallo! · <b>Tschüss</b>!", "Guten Tag! · Auf Wiedersehen!"]])
def B(lang):
    if lang == "ru":
        return ("<p>В немецком два «ты/вы»: <b>du</b> (duzen) — для семьи, друзей, детей, одногруппников; <b>Sie</b> (siezen) — вежливо, для незнакомых взрослых, врача, начальника, учреждений. "
                "Sie всегда с <b>большой</b> буквы и с глаголом на -en (как wir). Так же меняются dir → Ihnen и dein → <b>Ihr</b>.</p>" + TAB(None),
                ["Друг, ребёнок, семья → du: Wie heißt <b>du</b>?", "Врач, Amt, незнакомый взрослый → Sie: Wie heißen <b>Sie</b>?", "Sie + глагол на -en: Sie kommen, Sie haben.", "Не смешивай: если Sie, то и Ihnen, Ihr, Auf Wiedersehen."],
                [("Wie heißt du?", "Как тебя зовут?"), ("Wie heißen Sie?", "Как вас зовут?"), ("Wie geht es Ihnen?", "Как ваши дела?"), ("Ist das Ihr Handy?", "Это ваш телефон?")],
                ["✗ Woher <b>kommst</b> Sie? → ✓ Woher <b>kommen</b> Sie?", "✗ Frau Schulz, wie geht's <b>dir</b>? → ✓ … <b>Ihnen</b>?", "✗ Herr Doktor, <b>deine</b> Nummer → ✓ <b>Ihre</b> Nummer", "✗ wie heißen <b>sie</b>? (вежливо) → ✓ <b>Sie</b>"])
    if lang == "de":
        return ("<p><b>du</b> (duzen): Familie, Freunde, Kinder. <b>Sie</b> (siezen): höflich, Fremde, Arzt, Chef, Ämter. Sie immer groß, Verb auf -en. Auch: dir → Ihnen, dein → <b>Ihr</b>, Tschüss → Auf Wiedersehen.</p>" + TAB(None),
                ["Freunde → du.", "Fremde / Amt → Sie.", "Sie + Verb -en.", "Sie → Ihnen, Ihr, Auf Wiedersehen."],
                [("Wie heißt du?", ""), ("Wie heißen Sie?", ""), ("Wie geht es Ihnen?", ""), ("Ist das Ihr Handy?", "")],
                ["✗ Woher <b>kommst</b> Sie? → ✓ Woher <b>kommen</b> Sie?", "✗ Frau Schulz, wie geht's <b>dir</b>? → ✓ … <b>Ihnen</b>?", "✗ Herr Doktor, <b>deine</b> Nummer → ✓ <b>Ihre</b> Nummer", "✗ wie heißen <b>sie</b>? (höflich) → ✓ <b>Sie</b>"])
    return ("<p>German has two \"you\"s: <b>du</b> (duzen) — for family, friends, children, classmates; <b>Sie</b> (siezen) — polite, for adult strangers, the doctor, the boss, offices. "
            "Sie is always <b>capitalised</b> and takes a verb in -en (like wir). The other forms change too: dir → Ihnen, dein → <b>Ihr</b>.</p>" + TAB(None),
            ["Friend, child, family → du: Wie heißt <b>du</b>?", "Doctor, office, adult stranger → Sie: Wie heißen <b>Sie</b>?", "Sie + verb in -en: Sie kommen, Sie haben.", "Don't mix: with Sie use Ihnen, Ihr, Auf Wiedersehen."],
            [("Wie heißt du?", "What's your name? (informal)"), ("Wie heißen Sie?", "What's your name? (polite)"), ("Wie geht es Ihnen?", "How are you? (polite)"), ("Ist das Ihr Handy?", "Is this your phone? (polite)")],
            ["✗ Woher <b>kommst</b> Sie? → ✓ Woher <b>kommen</b> Sie?", "✗ Frau Schulz, wie geht's <b>dir</b>? → ✓ … <b>Ihnen</b>?", "✗ Herr Doktor, <b>deine</b> Nummer → ✓ <b>Ihre</b> Nummer", "✗ wie heißen <b>sie</b>? (polite) → ✓ <b>Sie</b>"])

RULE = rule(ELS, T, "Wie heißt du? · Wie heißen Sie?", {l: B(l) for l in ("ru", "de", "en")})
