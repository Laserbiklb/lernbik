# A1.2.0 Präsens: er, sie, es, sie
from _lib import rule, note, table

ELS = {
 "er kommt": note("er / sie / es → основа + <b>-t</b>: kommen → <b>er kommt</b>, wohnen → sie wohnt.", "er / sie / es → Stamm + <b>-t</b>: er kommt.", "er / sie / es → stem + <b>-t</b>: kommen → <b>er kommt</b>, wohnen → sie wohnt."),
 "er arbeitet": note("Основа на -t / -d → <b>-et</b>: arbeiten → <b>er arbeitet</b>, finden → sie findet. На -s / -ß / -z → только -t: heißen → er heißt.", "Stamm auf -t / -d → <b>-et</b>: er arbeitet. Auf -s / -ß / -z → nur -t: er heißt.", "Stem ending in -t / -d → <b>-et</b>: arbeiten → <b>er arbeitet</b>, finden → sie findet. Ending in -s / -ß / -z → just -t: heißen → er heißt."),
 "sie kommen": note("sie (они) и Sie → как инфинитив, <b>-en</b>: <b>sie kommen</b>, Sie wohnen.", "sie (Plural) / Sie → <b>-en</b>: sie kommen.", "sie (they) and Sie → like the infinitive, <b>-en</b>: <b>sie kommen</b>, Sie wohnen."),
 "er hat": note("Неправильные: sein → er <b>ist</b>, sie <b>sind</b>; haben → <b>er hat</b>, sie haben.", "Unregelmäßig: er ist, sie sind; <b>er hat</b>, sie haben.", "Irregular: sein → er <b>ist</b>, sie <b>sind</b>; haben → <b>er hat</b>, sie haben."),
}
T = """
P|er kommt|-t|Er ___ aus der Türkei.|kommt|komme;kommen;kommst|Он из Турции.|He's from Turkey.
P|er kommt|-t|Anna ___ in Lüneburg.|wohnt|wohne;wohnen;wohnst|Она живёт в Люнебурге.|She lives in Lüneburg.
T|er kommt|-t|Mein Vater ___ gern. (kochen)|kocht||Мой папа любит готовить.|My father likes cooking.
E|er kommt|-t|Maria lernen Deutsch.|lernen|lernt|Мария учит немецкий.|Maria is learning German.
P|er kommt|-t|Das Kind ___ im Garten.|spielt|spielen;spiele;spielst|Ребёнок играет в саду.|The child is playing in the garden.
O|er kommt|-t|Tom — Englisch — sprechen → spricht|Tom spricht Englisch.||Том — английский — говорить. — Том говорит по-английски.|Tom — English — speak. — Tom speaks English.
T|er kommt|-t|Was ___ das? (kosten)|kostet||Сколько это стоит?|How much is that?
E|er kommt|-t|Er trinkst gern Tee.|trinkst|trinkt|Он любит пить чай.|He likes drinking tea.
P|er kommt|-t|Frau Klein ___ drei Sprachen.|lernt|lernen;lerne;lernst|Госпожа Кляйн учит три языка.|Mrs Klein is learning three languages.
O|er kommt|-t|meine Schwester — Musik — hören|Meine Schwester hört Musik.||Моя сестра — музыка — слушать. — Моя сестра слушает музыку.|My sister — music — listen. — My sister is listening to music.
P|er kommt|-t|Wie ___ er?|heißt|heiß;heißen;heißest|Как его зовут?|What's his name?
T|er kommt|-t|Meine Freundin ___ Lisa. (heißen)|heißt||Её зовут Лиза.|Her name is Lisa.
P|er kommt|-t|Es ___ gut. (riechen)|riecht|riechen;rieche;riechst|Хорошо пахнет.|It smells good.
P|er arbeitet|-et|Er ___ bei Siemens.|arbeitet|arbeitt;arbeiten;arbeite|Он работает в Siemens.|He works at Siemens.
P|er arbeitet|-et|Anna ___ die Wohnung schön.|findet|findt;finden;finde|Она считает квартиру красивой.|She thinks the flat is nice.
T|er arbeitet|-et|Der Bus ___ an der Ecke. (warten)|wartet||Автобус ждёт на углу.|The bus is waiting at the corner.
E|er arbeitet|-et|Mein Bruder arbeit in einer Bank.|arbeit|arbeitet|Мой брат работает в банке.|My brother works in a bank.
O|er arbeitet|-et|Anna — mit dem Kunden — reden|Anna redet mit dem Kunden.||Анна — с клиентом — говорить. — Анна говорит с клиентом.|Anna — with the customer — talk. — Anna is talking to the customer.
P|er arbeitet|-et|Was ___ der Kaffee?|kostet|kost;kosten;koste|Сколько стоит кофе?|How much is the coffee?
T|er arbeitet|-et|Er ___ heute bis fünf. (arbeiten)|arbeitet||Он сегодня работает до пяти.|He's working until five today.
E|er arbeitet|-et|Sie findt den Schlüssel nicht.|findt|findet|Она не может найти ключ.|She can't find the key.
P|er arbeitet|-s → -t|Er ___ Ahmet.|heißt|heißet;heißst;heiß|Его зовут Ахмет.|His name is Ahmet.
O|er kommt|-t|der Lehrer — die Grammatik — erklären → erklärt|Der Lehrer erklärt die Grammatik.||Учитель — грамматика — объяснять. — Учитель объясняет грамматику.|The teacher — the grammar — explain. — The teacher explains the grammar.
P|er arbeitet|-s → -t|Lisa ___ jeden Tag.|tanzt|tanzet;tanzst;tanz|Она танцует каждый день.|She dances every day.
T|er arbeitet|-et|Das Kind ___ ein Bild. (zeichnen)|zeichnet||Ребёнок рисует картинку.|The child is drawing a picture.
P|er arbeitet|-et|Er ___ einen Brief. (beantworten)|beantwortet|beantwortt;beantworten;beantworte|Он отвечает на письмо.|He's answering a letter.
P|sie kommen|-en|Sie ___ aus Syrien. (Ali und Sara)|kommen|kommt;kommst;komme|Они из Сирии.|They're from Syria.
P|sie kommen|-en|Woher ___ Sie, Herr Novak?|kommen|kommt;kommst;komme|Откуда вы, господин Новак?|Where are you from, Mr Novak?
T|sie kommen|-en|Die Kinder ___ Fußball. (spielen)|spielen||Дети играют в футбол.|The children are playing football.
E|sie kommen|-en|Meine Eltern wohnt in Kiew.|wohnt|wohnen|Мои родители живут в Киеве.|My parents live in Kyiv.
O|sie kommen|-en|Tom und Anna — Deutsch — lernen|Tom und Anna lernen Deutsch.||Том и Анна — немецкий — учить. — Том и Анна учат немецкий.|Tom and Anna — German — learn. — Tom and Anna are learning German.
P|sie kommen|-en|Wie ___ Sie?|heißen|heißt;heißt Sie;heißst|Как вас зовут?|What's your name?
T|sie kommen|-en|Die Nachbarn ___ laut Musik. (hören)|hören||Соседи громко слушают музыку.|The neighbours are playing loud music.
E|sie kommen|-en|Sprecht Sie Deutsch?|Sprecht|Sprechen|Вы говорите по-немецки?|Do you speak German?
O|sie kommen|-en|die Schüler — Hausaufgaben — machen|Die Schüler machen Hausaufgaben.||Ученики — домашние задания — делать. — Ученики делают домашнее задание.|The pupils — homework — do. — The pupils are doing homework.
P|sie kommen|-en|Herr und Frau Weber ___ in Hamburg.|arbeiten|arbeitet;arbeitest;arbeite|Господин и госпожа Вебер работают в Гамбурге.|Mr and Mrs Weber work in Hamburg.
T|sie kommen|-en|Was ___ Sie von Beruf? (machen)|machen||Кем вы работаете?|What do you do for a living?
P|sie kommen|-en|Die Äpfel ___ zwei Euro.|kosten|kostet;kostest;koste|Яблоки стоят два евро.|The apples cost two euros.
P|er hat|sein|Er ___ Lehrer.|ist|sind;bist;bin|Он учитель.|He's a teacher.
P|er hat|haben|Maria ___ zwei Kinder.|hat|habt;haben;hast|У неё двое детей.|She has two children.
T|er hat|sein|Wir sind aus Polen. Und woher ___ Tom und Lisa? (sein)|sind||Мы из Польши. А откуда Том и Лиза?|We're from Poland. And where are Tom and Lisa from?
E|er hat|haben|Mein Bruder habt eine Katze.|habt|hat|У моего брата есть кошка.|My brother has a cat.
O|er hat|sein|Anna — Ärztin — sein|Anna ist Ärztin.||Анна — врач — быть. — Анна врач.|Anna — doctor — be. — Anna is a doctor.
P|er hat|haben|Die Kinder ___ Hunger.|haben|hat;habt;hast|Дети голодны.|The children are hungry.
T|er hat|haben|Das Hotel ___ einen Pool. (haben)|hat||В отеле есть бассейн.|The hotel has a pool.
E|er hat|sein|Meine Eltern ist in Rente.|ist|sind|Мои родители на пенсии.|My parents are retired.
O|er hat|haben|Herr Braun — ein Auto — haben|Herr Braun hat ein Auto.||Господин Браун — машина — иметь. — У господина Брауна есть машина.|Mr Braun — a car — have. — Mr Braun has a car.
P|er hat|sein|Das ___ mein Freund.|ist|sind;bin;bist|Это мой друг.|That's my friend.
T|er hat|sein|Anna ___ 25 Jahre alt. (sein)|ist||Ей 25 лет.|She's 25 years old.
P|er hat|haben|___ Sie Zeit, Frau Doktor?|Haben|Hat;Habt;Hast|У вас есть время, доктор?|Do you have time, doctor?
"""
TAB = lambda h: table(["", "kommen", "arbeiten", "sein", "haben"], [["er / sie / es", "<b>er kommt</b>", "<b>er arbeitet</b>", "ist", "<b>er hat</b>"], ["sie / Sie", "<b>sie kommen</b>", "arbeiten", "sind", "haben"]])
def B(lang):
    if lang == "ru":
        return ("<p>Для <b>er / sie / es</b> (он, она, оно — и любое существительное в ед. ч.: Anna, mein Vater, das Kind) к основе добавляем <b>-t</b>: er kommt. "
                "Если основа на -t или -d → <b>-et</b> (er arbeitet); так же после согласного + m/n: er zeichnet, er öffnet. Для <b>sie</b> (они) и вежливого <b>Sie</b> → <b>-en</b>, как инфинитив: sie kommen. sein и haben — неправильные: ist / sind, hat / haben.</p>" + TAB(None),
                ["Один человек / вещь → <b>-t</b>: Anna wohnt, das Kind spielt.", "arbeiten, finden, warten, kosten → <b>-et</b>.", "Несколько / Sie → <b>-en</b>: Tom und Anna lernen.", "er ist, er hat · sie sind, sie haben."],
                [("Er kommt aus der Türkei.", "Он из Турции."), ("Sie arbeitet bei Siemens.", "Она работает в Siemens."), ("Meine Eltern wohnen in Kiew.", "Мои родители живут в Киеве."), ("Anna hat zwei Kinder.", "У Анны двое детей.")],
                ["✗ Maria <b>lernen</b> → ✓ Maria <b>lernt</b>", "✗ er <b>arbeit</b> → ✓ er <b>arbeitet</b>", "✗ Meine Eltern <b>wohnt</b> → ✓ … <b>wohnen</b>", "✗ Er <b>trinkst</b> → ✓ Er <b>trinkt</b>"])
    if lang == "de":
        return ("<p><b>er / sie / es</b> (und Singular-Nomen) → Stamm + <b>-t</b>: er kommt. Stamm auf -t / -d → <b>-et</b>: er arbeitet (auch: er zeichnet, er öffnet). <b>sie</b> (Plural) / <b>Sie</b> → <b>-en</b>: sie kommen. sein / haben: ist, sind, hat, haben.</p>" + TAB(None),
                ["Singular → <b>-t</b>.", "-t / -d → <b>-et</b>.", "Plural / Sie → <b>-en</b>.", "er ist, er hat · sie sind, sie haben."],
                [("Er kommt aus der Türkei.", ""), ("Sie arbeitet bei Siemens.", ""), ("Meine Eltern wohnen in Kiew.", ""), ("Anna hat zwei Kinder.", "")],
                ["✗ Maria <b>lernen</b> → ✓ Maria <b>lernt</b>", "✗ er <b>arbeit</b> → ✓ er <b>arbeitet</b>", "✗ Meine Eltern <b>wohnt</b> → ✓ … <b>wohnen</b>", "✗ Er <b>trinkst</b> → ✓ Er <b>trinkt</b>"])
    return ("<p>For <b>er / sie / es</b> (he, she, it — and any singular noun: Anna, mein Vater, das Kind) add <b>-t</b> to the stem: er kommt. "
            "If the stem ends in -t or -d → <b>-et</b> (er arbeitet); the same after a consonant + m/n: er zeichnet, er öffnet. For <b>sie</b> (they) and polite <b>Sie</b> → <b>-en</b>, like the infinitive: sie kommen. sein and haben are irregular: ist / sind, hat / haben.</p>" + TAB(None),
            ["One person / thing → <b>-t</b>: Anna wohnt, das Kind spielt.", "arbeiten, finden, warten, kosten → <b>-et</b>.", "Several / Sie → <b>-en</b>: Tom und Anna lernen.", "er ist, er hat · sie sind, sie haben."],
            [("Er kommt aus der Türkei.", "He's from Turkey."), ("Sie arbeitet bei Siemens.", "She works at Siemens."), ("Meine Eltern wohnen in Kiew.", "My parents live in Kyiv."), ("Anna hat zwei Kinder.", "Anna has two children.")],
            ["✗ Maria <b>lernen</b> → ✓ Maria <b>lernt</b>", "✗ er <b>arbeit</b> → ✓ er <b>arbeitet</b>", "✗ Meine Eltern <b>wohnt</b> → ✓ … <b>wohnen</b>", "✗ Er <b>trinkst</b> → ✓ Er <b>trinkt</b>"])

RULE = rule(ELS, T, "er arbeitet · sie spricht", {l: B(l) for l in ("ru", "de", "en")})
