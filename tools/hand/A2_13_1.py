# A2.13.1 Komposita (Wiederholung)
from _lib import Bank, table, sections

def body(lang):
    t = {
        "ru": ("Первое слово", "Последнее слово", "Сложное слово"),
        "de": ("Bestimmungswort", "Grundwort", "Kompositum"),
        "en": ("First word", "Last word", "Compound"),
    }[lang]
    tab = table(list(t), [["das Konto", "<b>die</b> Gebühr", "<b>die</b> Kontogebühr"], ["das Haus", "<b>der</b> Arzt", "<b>der</b> Hausarzt"],
                          ["die Kranken", "<b>die</b> Versicherung", "<b>die</b> Krankenversicherung"], ["der Bart", "<b>der</b> Schneider", "<b>der</b> Bartschneider"],
                          ["die Arbeit", "<b>der</b> Vertrag", "<b>der</b> Arbeit<b>s</b>vertrag"], ["die Straße", "<b>die</b> Bahn", "<b>die</b> Straße<b>n</b>bahn"]])
    if lang == "ru":
        rule = ("<p>Немецкие существительные легко склеиваются в одно длинное слово. Главное — <b>последнее</b> слово (Grundwort): "
                "оно даёт и <b>смысл</b> (Hausarzt — это врач), и <b>артикль</b> (der Arzt → <b>der</b> Hausarzt). Первые слова только уточняют: какой, для чего, из чего. "
                "Иногда между словами вставляется связка: соединительное <b>-s-</b> (часто после -ung, -heit, -keit, -ion, -tät: Bewerbung<b>s</b>foto) "
                "или соединительное <b>-n-</b> / <b>-en-</b> (часто после слов на -e: Straße<b>n</b>bahn).</p>" + tab)
        simple = ["Читай с конца: <b>последнее</b> слово — что это такое.",
                  "Артикль — всегда как у последнего слова: das Konto + <b>die</b> Gebühr = <b>die</b> Kontogebühr.",
                  "Первое слово уточняет: Wasser<b>kocher</b> — чайник для воды, Garantie<b>schein</b> — документ о гарантии.",
                  "Связки -s- и -n- просто запоминай со словом: Arbeit<b>s</b>platz, Woche<b>n</b>ende."]
        ex = [("das Haus + der Rat + die Versicherung = die Hausratversicherung", "страхование домашнего имущества"),
              ("der Bart + der Schneider = der Bartschneider", "машинка для бороды"),
              ("die Bewerbung + das Foto = das Bewerbungsfoto", "фото для резюме"),
              ("die Sonne + die Brille = die Sonnenbrille", "солнечные очки")]
        mist = ["✗ <b>das</b> Kontogebühr (как das Konto) → ✓ <b>die</b> Kontogebühr (как die Gebühr)",
                "✗ der Gebühr<b>konto</b> — значение меняется: главное слово всегда последнее.",
                "✗ Arbeitvertrag → ✓ Arbeit<b>s</b>vertrag"]
    elif lang == "de":
        rule = ("<p>Deutsche Nomen kann man zu einem langen Wort zusammensetzen. Wichtig ist das <b>letzte</b> Wort (das Grundwort): "
                "Es bestimmt die <b>Bedeutung</b> (ein Hausarzt ist ein Arzt) und den <b>Artikel</b> (der Arzt → <b>der</b> Hausarzt). Die Wörter davor sagen nur genauer: welcher, wofür, woraus. "
                "Manchmal steht ein Verbindungslaut dazwischen: ein <b>-s-</b> (oft nach -ung, -heit, -keit, -ion, -tät: Bewerbung<b>s</b>foto) "
                "oder ein <b>-n-</b> / <b>-en-</b> (oft nach Wörtern auf -e: Straße<b>n</b>bahn).</p>" + tab)
        simple = ["Lies von hinten: Das <b>letzte</b> Wort sagt, was es ist.",
                  "Der Artikel kommt immer vom letzten Wort: das Konto + <b>die</b> Gebühr = <b>die</b> Kontogebühr.",
                  "Das erste Wort sagt genauer: Wasser<b>kocher</b> — ein Kocher für Wasser, Garantie<b>schein</b> — ein Schein für die Garantie.",
                  "-s- und -n- lernst du einfach mit dem Wort: Arbeit<b>s</b>platz, Woche<b>n</b>ende."]
        ex = [("das Haus + der Rat + die Versicherung = die Hausratversicherung", ""), ("der Bart + der Schneider = der Bartschneider", ""),
              ("die Bewerbung + das Foto = das Bewerbungsfoto", ""), ("die Sonne + die Brille = die Sonnenbrille", "")]
        mist = ["✗ <b>das</b> Kontogebühr (wie das Konto) → ✓ <b>die</b> Kontogebühr (wie die Gebühr)",
                "✗ das Gebührkonto — dann ändert sich die Bedeutung: Das Grundwort steht immer hinten.",
                "✗ Arbeitvertrag → ✓ Arbeit<b>s</b>vertrag"]
    else:
        rule = ("<p>German nouns join easily into one long word. What counts is the <b>last</b> word (the Grundwort): "
                "it gives the <b>meaning</b> (a Hausarzt is a doctor) and the <b>article</b> (der Arzt → <b>der</b> Hausarzt). The words before it only say more exactly: which, for what, made of what. "
                "Sometimes a linking sound goes in between: an <b>-s-</b> (often after -ung, -heit, -keit, -ion, -tät: Bewerbung<b>s</b>foto) "
                "or an <b>-n-</b> / <b>-en-</b> (often after words ending in -e: Straße<b>n</b>bahn).</p>" + tab)
        simple = ["Read from the end: the <b>last</b> word says what it is.",
                  "The article always comes from the last word: das Konto + <b>die</b> Gebühr = <b>die</b> Kontogebühr.",
                  "The first word adds detail: Wasser<b>kocher</b> — a kettle for water, Garantie<b>schein</b> — a guarantee certificate.",
                  "Just learn -s- and -n- with the word: Arbeit<b>s</b>platz, Woche<b>n</b>ende."]
        ex = [("das Haus + der Rat + die Versicherung = die Hausratversicherung", "home contents insurance"),
              ("der Bart + der Schneider = der Bartschneider", "beard trimmer"),
              ("die Bewerbung + das Foto = das Bewerbungsfoto", "application photo"),
              ("die Sonne + die Brille = die Sonnenbrille", "sunglasses")]
        mist = ["✗ <b>das</b> Kontogebühr (like das Konto) → ✓ <b>die</b> Kontogebühr (like die Gebühr)",
                "✗ das Gebührkonto — the meaning changes: the main word is always last.",
                "✗ Arbeitvertrag → ✓ Arbeit<b>s</b>vertrag"]
    return sections(lang, rule, simple, ex, mist)

def art(a):
    return {"ru": f"Артикль — от последнего слова: <b>{a}</b>.", "de": f"Der Artikel kommt vom letzten Wort: <b>{a}</b>.", "en": f"The article comes from the last word: <b>{a}</b>."}

ELS = {
    "der": art("der"), "die": art("die"), "das": art("das"),
    "-s-": {"ru": "Между словами соединительное <b>-s-</b> (часто после -ung, -heit, -keit, -ion, -tät).", "de": "Dazwischen steht ein <b>-s-</b> (oft nach -ung, -heit, -keit, -ion, -tät).", "en": "A linking <b>-s-</b> goes in between (often after -ung, -heit, -keit, -ion, -tät)."},
    "-n-": {"ru": "Между словами соединительное <b>-n-</b> / <b>-en-</b> (часто после слов на -e).", "de": "Dazwischen steht ein <b>-n-</b> / <b>-en-</b> (oft nach Wörtern auf -e).", "en": "A linking <b>-n-</b> / <b>-en-</b> goes in between (often after words ending in -e)."},
    "Grundwort": {"ru": "Смысл — от <b>последнего</b> слова (Grundwort), первое только уточняет.", "de": "Die Bedeutung kommt vom <b>letzten</b> Wort (Grundwort), das erste sagt nur genauer.", "en": "The meaning comes from the <b>last</b> word (Grundwort); the first one only adds detail."},
}

b = Bank()
OPT = ["der", "die", "das"]
def article(el, parts, word, sent, ru, en, kind="pick"):
    # sent: sentence with ___ for the article
    if kind == "pick":
        b.pick(el, parts, sent, el, [x for x in OPT if x != el and x.capitalize() != el], ru, en)
    else:
        b.typ(el, parts, sent, el, ru, en)

# der
b.pick("der", "der Auftrag", "Ich habe ___ Dauerauftrag für die Miete eingerichtet.", "den", ["die", "das"], "Я настроил постоянное поручение для аренды.", "I've set up a standing order for the rent.")
b.pick("der", "der Berater", "___ Bankberater hat heute keine Zeit.", "Der", ["Die", "Das"], "У банковского консультанта сегодня нет времени.", "The bank adviser has no time today.")
b.pick("der", "der Wagen", "___ Gebrauchtwagen war billig, aber gut.", "Der", ["Die", "Das"], "Подержанная машина была дешёвой, но хорошей.", "The used car was cheap but good.")
b.typ("der", "der Schein", "Wo ist ___ Garantieschein? (der / die / das)", "der", "Где гарантийный талон?", "Where is the guarantee certificate?")
b.pick("der", "der Kocher", "___ Wasserkocher ist kaputt.", "Der", ["Die", "Das"], "Чайник сломался.", "The kettle is broken.")
b.err("der", "der Trockner", "Wir haben einen neuen Wäschetrockner. Das Wäschetrockner ist sehr leise.", "Das", "Der", "У нас новая сушильная машина. Она очень тихая.", "We have a new tumble dryer. It is very quiet.")
b.pick("der", "der Sauger", "Ich möchte ___ Staubsauger reklamieren.", "den", ["die", "das"], "Я хочу вернуть пылесос по рекламации.", "I'd like to return the vacuum cleaner.")
b.typ("der", "der Schneider", "der Bart + der Schneider = ___ Bartschneider (der / die / das)", "der", "борода + «стригущий» = машинка для бороды", "beard + cutter = beard trimmer")
b.pick("der", "der Apparat", "Wie viel kostet ___ Rasierapparat?", "der", ["die", "das"], "Сколько стоит бритва?", "How much is the electric razor?")
b.err("der", "der Arzt", "Morgen gehe ich zu meiner Hausarzt.", "meiner", "meinem", "Завтра я иду к своему семейному врачу.", "Tomorrow I'm going to my GP.")
# die
b.pick("die", "die Gebühr", "___ Kontogebühr ist zu hoch.", "Die", ["Der", "Das"], "Плата за счёт слишком высокая.", "The account fee is too high.")
b.pick("die", "die Versicherung", "Ich brauche ___ Haftpflichtversicherung.", "eine", ["einen", "ein"], "Мне нужна страховка гражданской ответственности.", "I need personal liability insurance.")
b.typ("die", "die Nummer", "Ich habe ___ Geheimnummer vergessen. (der / die / das)", "die", "Я забыл PIN-код.", "I've forgotten the PIN.")
b.pick("die", "die Maschine", "___ Nähmaschine von meiner Oma funktioniert noch.", "Die", ["Der", "Das"], "Швейная машинка моей бабушки ещё работает.", "My grandma's sewing machine still works.")
b.err("die", "die Überweisung", "Der Online-Überweisung hat nicht funktioniert.", "Der", "Die", "Онлайн-перевод не прошёл.", "The online transfer didn't work.")
b.pick("die", "die Versicherung", "Hast du schon ___ Hausratversicherung?", "eine", ["einen", "ein"], "У тебя уже есть страховка имущества?", "Do you already have home contents insurance?")
b.typ("die", "die Zeit", "die Arbeit + die Zeit = ___ Arbeitszeit (der / die / das)", "die", "работа + время = рабочее время", "work + time = working hours")
b.pick("die", "die Anzeige", "Ich habe ___ Stellenanzeige in der Zeitung gelesen.", "eine", ["einen", "ein"], "Я прочитал объявление о вакансии в газете.", "I read a job advert in the paper.")
b.err("die", "die Brille", "Wo ist mein Sonnenbrille?", "mein", "meine", "Где мои солнечные очки?", "Where are my sunglasses?")
b.pick("die", "die Versicherung", "Wie teuer ist ___ Kfz-Versicherung?", "die", ["der", "das"], "Сколько стоит автостраховка?", "How expensive is the car insurance?")
# das
b.pick("das", "das Konto", "Ich möchte ___ Girokonto eröffnen.", "ein", ["einen", "eine"], "Я хочу открыть текущий счёт.", "I'd like to open a current account.")
b.pick("das", "das Gerät", "___ Rührgerät ist neu.", "Das", ["Der", "Die"], "Миксер новый.", "The hand mixer is new.")
b.typ("das", "das Eisen", "Wo ist ___ Bügeleisen? (der / die / das)", "das", "Где утюг?", "Where is the iron?")
b.pick("das", "das Konto", "Für die Firma brauche ich ___ Geschäftskonto.", "ein", ["einen", "eine"], "Для фирмы мне нужен бизнес-счёт.", "I need a business account for the company.")
b.err("das", "das Banking", "Der Online-Banking ist kostenlos.", "Der", "Das", "Онлайн-банкинг бесплатный.", "Online banking is free.")
b.pick("das", "das Foto", "Hast du schon ___ Bewerbungsfoto gemacht?", "ein", ["einen", "eine"], "Ты уже сделал фото для резюме?", "Have you had an application photo taken yet?")
b.typ("das", "das Gespräch", "die Bewerbung + das Gespräch = ___ Bewerbungsgespräch (der / die / das)", "das", "заявление + разговор = собеседование", "application + conversation = job interview")
b.pick("das", "das Ticket", "___ Flugticket war sehr teuer.", "Das", ["Der", "Die"], "Билет на самолёт был очень дорогой.", "The plane ticket was very expensive.")
b.err("das", "das Haus", "Die Krankenhaus ist am Stadtrand.", "Die", "Das", "Больница на окраине города.", "The hospital is on the edge of town.")
b.pick("das", "das Konto", "Er hat zwei Konten: ein Geschäftskonto und ___ Privatkonto.", "ein", ["einen", "eine"], "У него два счёта: бизнес-счёт и личный.", "He has two accounts: a business account and a personal one.")
# -s-
b.typ("-s-", "die Arbeit + der Vertrag", "die Arbeit + der Vertrag = der Arbeit___vertrag", "s", "работа + договор = трудовой договор", "work + contract = employment contract", alt=["-s-", "-s"])
b.pick("-s-", "die Bewerbung + das Foto", "Ich brauche ein neues ___.", "Bewerbungsfoto", ["Bewerbungfoto", "Bewerbungenfoto"], "Мне нужно новое фото для резюме.", "I need a new application photo.")
b.pick("-s-", "die Geburt + der Tag", "Heute ist mein ___.", "Geburtstag", ["Geburttag", "Geburtentag"], "Сегодня мой день рождения.", "Today is my birthday.")
b.err("-s-", "die Versicherung + die Karte", "Bitte zeigen Sie Ihre Versicherungkarte.", "Versicherungkarte", "Versicherungskarte", "Покажите, пожалуйста, вашу страховую карту.", "Please show your insurance card.")
b.typ("-s-", "die Wohnung + die Tür", "die Wohnung + die Tür = die Wohnung___tür", "s", "квартира + дверь = дверь квартиры", "flat + door = flat door", alt=["-s-", "-s"])
b.pick("-s-", "die Hochzeit + der Tag", "Morgen ist unser ___.", "Hochzeitstag", ["Hochzeittag", "Hochzeitentag"], "Завтра годовщина нашей свадьбы.", "Tomorrow is our wedding anniversary.")
b.err("-s-", "die Zeitung + der Artikel", "Ich habe einen Zeitungartikel über Versicherungen gelesen.", "Zeitungartikel", "Zeitungsartikel", "Я прочитал газетную статью о страховках.", "I read a newspaper article about insurance.")
b.pick("-s-", "das Gehalt + die Abrechnung", "Die ___ kommt jeden Monat per Post.", "Gehaltsabrechnung", ["Gehaltabrechnung", "Gehältabrechnung"], "Расчётный лист приходит каждый месяц по почте.", "The payslip comes by post every month.")
b.typ("-s-", "der Verkehr + das Mittel", "der Verkehr + das Mittel = das Verkehr___mittel", "s", "движение + средство = транспортное средство", "traffic + means = means of transport", alt=["-s-", "-s"])
b.pick("-s-", "die Arbeit + der Platz", "Mein ___ ist im zweiten Stock.", "Arbeitsplatz", ["Arbeitplatz", "Arbeitenplatz"], "Моё рабочее место на третьем этаже.", "My workplace is on the second floor.")
# -n-
b.typ("-n-", "die Straße + die Bahn", "die Straße + die Bahn = die Straße___bahn", "n", "улица + дорога = трамвай", "street + railway = tram", alt=["-n-", "-n"])
b.pick("-n-", "die Tasche + das Geld", "Die Kinder bekommen jede Woche ___.", "Taschengeld", ["Taschegeld", "Taschesgeld"], "Дети каждую неделю получают карманные деньги.", "The children get pocket money every week.")
b.pick("-n-", "die Familie + der Name", "Wie ist Ihr ___?", "Familienname", ["Familiename", "Familiesname"], "Какая у вас фамилия?", "What is your surname?")
b.err("-n-", "die Woche + das Ende", "Am Wocheende fahren wir an die Küste.", "Wocheende", "Wochenende", "На выходных мы едем на побережье.", "At the weekend we're going to the coast.")
b.typ("-n-", "die Sonne + die Creme", "die Sonne + die Creme = die Sonne___creme", "n", "солнце + крем = солнцезащитный крем", "sun + cream = sun cream", alt=["-n-", "-n"])
b.pick("-n-", "die Rente + die Versicherung", "Ein Teil vom Gehalt geht an die ___.", "Rentenversicherung", ["Renteversicherung", "Rentesversicherung"], "Часть зарплаты идёт в пенсионное страхование.", "Part of the salary goes to the pension insurance.")
b.err("-n-", "die Küche + der Tisch", "Der Schlüssel liegt auf dem Küchetisch.", "Küchetisch", "Küchentisch", "Ключ лежит на кухонном столе.", "The key is on the kitchen table.")
b.pick("-n-", "die Blume + der Laden", "Gibt es hier einen ___?", "Blumenladen", ["Blumeladen", "Blumesladen"], "Здесь есть цветочный магазин?", "Is there a flower shop here?")
b.typ("-n-", "die Tomate + der Salat", "die Tomate + der Salat = der Tomate___salat", "n", "помидор + салат = салат из помидоров", "tomato + salad = tomato salad", alt=["-n-", "-n"])
# Grundwort
b.pick("Grundwort", "die Hausratversicherung", "Eine Hausratversicherung ist eine ___.", "Versicherung", ["Haus", "Rat"], "Страховка имущества — это вид страховки.", "Home contents insurance is a kind of insurance.")
b.pick("Grundwort", "der Kühlschrank", "Ein Kühlschrank ist ein ___.", "Schrank", ["Kühler", "Kuchen"], "Холодильник — это шкаф (который охлаждает).", "A fridge is a cupboard (that keeps things cold).")
b.pick("Grundwort", "der Wasserkocher", "Ein Wasserkocher ist ein Gerät, das ___ kocht.", "Wasser", ["Tee", "Kaffee"], "Чайник — прибор, который кипятит воду.", "A kettle is a device that boils water.")
b.pick("Grundwort", "die Kontogebühr", "Eine Kontogebühr ist ___.", "Geld für das Konto", ["ein Konto für Gebühren", "eine Bank"], "Плата за счёт — это деньги за счёт.", "An account fee is money for the account.")
b.pick("Grundwort", "der Schlafsack", "Ein Schlafsack ist ein ___ zum Schlafen.", "Sack", ["Bett", "Zimmer"], "Спальный мешок — это мешок для сна.", "A sleeping bag is a bag for sleeping in.")
b.pick("Grundwort", "das Gebührkonto / die Kontogebühr", "Was ist Geld, das man für ein Konto bezahlt?", "die Kontogebühr", ["das Gebührkonto", "die Gebührkonto"], "Как называются деньги, которые платят за счёт?", "What do you call money you pay for an account?")
b.pick("Grundwort", "die Haustür / das Türhaus", "Wie heißt die Tür von einem Haus?", "die Haustür", ["das Türhaus", "das Haustür"], "Как называется дверь дома?", "What is the door of a house called?")
b.pick("Grundwort", "der Bartschneider", "Mit einem Bartschneider schneidet man ___.", "den Bart", ["die Haare", "das Papier"], "Машинкой для бороды стригут бороду.", "You trim your beard with a beard trimmer.")

RULE = {"b": {l: body(l) for l in ("ru", "de", "en")}, "ex": "das Konto + die Gebühr = die Kontogebühr", "els": ELS, "tasks": b.tasks}
