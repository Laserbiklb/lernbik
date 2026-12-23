# A2.5.3 dies-
from _lib import rule, note, table

ELS = {
 "dieser": note("Мужской род, Nominativ (der → <b>dieser</b>).", "Maskulin, Nominativ (der → <b>dieser</b>).", "Masculine nominative (der → <b>dieser</b>)."),
 "diese": note("Женский род и множественное, Nom/Akk (die → <b>diese</b>).", "Feminin und Plural, Nom/Akk (die → <b>diese</b>).", "Feminine and plural, nom./acc. (die → <b>diese</b>)."),
 "dieses": note("Средний род, Nom/Akk (das → <b>dieses</b>).", "Neutrum, Nom/Akk (das → <b>dieses</b>).", "Neuter, nom./acc. (das → <b>dieses</b>)."),
 "diesen": note("Akkusativ мужского рода (den → <b>diesen</b>) и Dativ мн. (den …-n → diesen).", "Akkusativ maskulin (den → <b>diesen</b>) und Dativ Plural.", "Accusative masculine (den → <b>diesen</b>) and dative plural."),
 "diesem": note("Dativ мужского и среднего рода (dem → <b>diesem</b>); женский — dieser.", "Dativ maskulin und neutrum (dem → <b>diesem</b>); feminin — dieser.", "Dative masculine and neuter (dem → <b>diesem</b>); feminine — dieser."),
}
D = ["dieser", "diese", "dieses", "diesen", "diesem"]
o = lambda a: ";".join([x for x in D if x != a][:3])
T = f"""
P|dieser|der Drucker|___ Drucker ist kaputt.|Dieser|Diese;Dieses;Diesen|Этот принтер сломан.|This printer is broken.
P|dieser|der Computer|Ist ___ Computer neu?|dieser|{o('dieser')}|Этот компьютер новый?|Is this computer new?
T|dieser|der Kollege|___ Kollege arbeitet erst seit Montag hier.|Dieser||Этот коллега работает здесь только с понедельника.|This colleague has only been working here since Monday.
E|dieser|der Ordner|Dieses Ordner gehört mir.|Dieses|Dieser|Эта папка моя.|This folder is mine.
P|dieser|der Rock|Wie viel kostet ___ Rock?|dieser|{o('dieser')}|Сколько стоит эта юбка?|How much is this skirt?
T|dieser|der Bus|Fährt ___ Bus zum Bahnhof?|dieser||Этот автобус идёт до вокзала?|Does this bus go to the station?
P|dieser|der Stuhl|___ Stuhl ist frei.|Dieser|Diese;Dieses;Diesem|Этот стул свободен.|This chair is free.
E|dieser|der Film|Diesen Film ist sehr spannend.|Diesen|Dieser|Этот фильм очень захватывающий.|This film is very exciting.
P|dieser|der Tag|___ Tag war anstrengend.|Dieser|Diese;Dieses;Diesen|Этот день был тяжёлым.|This day was exhausting.
T|dieser|der Kaffee|___ Kaffee schmeckt gut!|Dieser||Этот кофе вкусный!|This coffee tastes good!
P|diese|die Taste|Drücken Sie ___ Taste.|diese|{o('diese')}|Нажмите эту клавишу.|Press this key.
P|diese|die Wohnung|___ Wohnung ist zu teuer.|Diese|Dieser;Dieses;Diesen|Эта квартира слишком дорогая.|This flat is too expensive.
T|diese|die Schuhe|Ich nehme ___ Schuhe.|diese||Я возьму эти туфли.|I'll take these shoes.
E|diese|die Tasche|Dieser Tasche gefällt mir.|Dieser|Diese|Мне нравится эта сумка.|I like this bag.
P|diese|die Leute|Kennst du ___ Leute?|diese|{o('diese')}|Ты знаешь этих людей?|Do you know these people?
T|diese|die Woche|___ Woche habe ich frei.|Diese||На этой неделе у меня выходные.|I'm off this week.
P|diese|die Datei|Kannst du ___ Datei öffnen?|diese|{o('diese')}|Можешь открыть этот файл?|Can you open this file?
E|diese|die Aufgabe|Ich verstehe diesen Aufgabe nicht.|diesen|diese|Я не понимаю это задание.|I don't understand this task.
P|diese|die Kollegin|___ Kollegin spricht vier Sprachen.|Diese|Dieser;Dieses;Diesen|Эта коллега говорит на четырёх языках.|This colleague speaks four languages.
T|diese|die Bücher|Wem gehören ___ Bücher?|diese||Кому принадлежат эти книги?|Who do these books belong to?
P|dieses|das Gerät|___ Gerät ist sehr praktisch.|Dieses|Dieser;Diese;Diesem|Этот прибор очень практичный.|This device is very practical.
P|dieses|das Haus|In ___ Haus wohne ich. — Nein: Ich wohne in ___ … Wähle: ___ Haus ist alt.|Dieses|Dieser;Diese;Diesem|Этот дом старый.|This house is old.
T|dieses|das Programm|Kennst du ___ Programm?|dieses||Ты знаешь эту программу?|Do you know this program?
E|dieses|das Fenster|Bitte mach diesen Fenster zu.|diesen|dieses|Закрой, пожалуйста, это окно.|Please close this window.
P|dieses|das Zimmer|Ich möchte ___ Zimmer mieten.|dieses|{o('dieses')}|Я хочу снять эту комнату.|I'd like to rent this room.
T|dieses|das Jahr|___ Jahr fahren wir nach Italien.|Dieses||В этом году мы едем в Италию.|This year we're going to Italy.
P|dieses|das Wort|Was bedeutet ___ Wort?|dieses|{o('dieses')}|Что значит это слово?|What does this word mean?
E|dieses|das Handy|Dieser Handy ist zu teuer.|Dieser|Dieses|Этот телефон слишком дорогой.|This mobile is too expensive.
P|dieses|das Restaurant|___ Restaurant ist immer voll.|Dieses|Dieser;Diese;Diesem|Этот ресторан всегда полный.|This restaurant is always full.
T|dieses|das Formular|Bitte füllen Sie ___ Formular aus.|dieses||Пожалуйста, заполните этот бланк.|Please fill in this form.
P|diesen|der Ordner (Akk)|Brauchst du ___ Ordner noch?|diesen|dieser;dieses;diesem|Тебе ещё нужна эта папка?|Do you still need this folder?
P|diesen|der Mantel (Akk)|Ich kaufe ___ Mantel.|diesen|{o('diesen')}|Я куплю это пальто.|I'll buy this coat.
T|diesen|der Film (Akk)|Hast du ___ Film schon gesehen?|diesen||Ты уже смотрел этот фильм?|Have you seen this film yet?
E|diesen|der Kuchen (Akk)|Probier mal dieser Kuchen!|dieser|diesen|Попробуй этот пирог!|Try this cake!
P|diesen|der Monat (Akk)|___ Monat habe ich viel zu tun.|Diesen|Dieser;Diesem;Dieses|В этом месяце у меня много дел.|I have a lot to do this month.
T|diesen|der Drucker (Akk)|Können Sie ___ Drucker reparieren?|diesen||Можете починить этот принтер?|Can you repair this printer?
P|diesen|für + Akk|Der Brief ist für ___ Kunden.|diesen|dieser;dieses;diesem|Письмо для этого клиента.|The letter is for this customer.
E|diesen|der Weg (Akk)|Nimm dieses Weg, er ist kürzer.|dieses|diesen|Иди этим путём, он короче.|Take this way, it's shorter.
P|diesen|der Kollege (Akk)|Kennst du ___ Kollegen?|diesen|dieser;dieses;diesem|Ты знаешь этого коллегу?|Do you know this colleague?
P|diesem|mit + Dat|Mit ___ Gerät kann man Kaffee machen.|diesem|{o('diesem')}|Этим прибором можно сделать кофе.|You can make coffee with this device.
P|diesem|in + Dat|In ___ Haus wohnen viele Familien.|diesem|{o('diesem')}|В этом доме живёт много семей.|Lots of families live in this house.
T|diesem|bei + Dat|Ich arbeite gern bei ___ Chef.|diesem||Мне нравится работать с этим начальником.|I like working for this boss.
E|diesem|mit + Dat|Was mache ich mit diesen Schlüssel?|diesen|diesem|Что мне делать с этим ключом?|What do I do with this key?
P|diesem|an + Dat|An ___ Computer arbeite ich.|diesem|{o('diesem')}|Я работаю за этим компьютером.|I work at this computer.
P|diesem|f Dat|In ___ Firma arbeite ich seit fünf Jahren.|dieser|diesem;diese;diesen|Я работаю в этой фирме пять лет.|I've worked at this company for five years.
T|diesem|von + Dat|Ich habe von ___ Buch viel gelernt.|diesem||Я многому научился из этой книги.|I learned a lot from this book.
E|diesem|in + Dat|In dieses Zimmer ist es kalt.|dieses|diesem|В этой комнате холодно.|It's cold in this room.
P|diesem|zu + Dat|Wie komme ich zu ___ Hotel?|diesem|{o('diesem')}|Как мне добраться до этого отеля?|How do I get to this hotel?
O|dieser|dieser|Welcher Drucker?|Dieser Drucker ist kaputt.||Какой принтер? — Этот принтер сломан.|Which printer? — This printer is broken.
O|diesen|diesen|Welchen Mantel nimmst du?|Ich nehme diesen Mantel.|Diesen Mantel nehme ich.|Какое пальто ты берёшь? — Я беру это пальто.|Which coat are you taking? — I'm taking this coat.
O|diesem|diesem|Wo wohnst du?|Ich wohne in diesem Haus.|In diesem Haus wohne ich.|Где ты живёшь? — Я живу в этом доме.|Where do you live? — I live in this house.
"""
T = T.replace("P|dieses|das Haus|In ___ Haus wohne ich. — Nein: Ich wohne in ___ … Wähle: ___ Haus ist alt.|", "P|dieses|das Haus|___ Haus ist alt.|")
TAB = lambda: table(["", "m", "f", "n", "Pl."], [["Nom", "<b>dieser</b>", "<b>diese</b>", "<b>dieses</b>", "<b>diese</b>"], ["Akk", "<b>diesen</b>", "diese", "dieses", "diese"], ["Dat", "<b>diesem</b>", "dieser", "diesem", "diesen"]])
def B(lang):
    if lang == "ru":
        return ("<p><b>dieser, diese, dieses</b> = «этот, эта, это». Окончания — как у артиклей der / die / das: последняя буква артикля переходит в окончание: "
                "de<b>r</b> → dies<b>er</b>, di<b>e</b> → dies<b>e</b>, da<b>s</b> → dies<b>es</b>, de<b>n</b> → dies<b>en</b>, de<b>m</b> → dies<b>em</b>.</p>" + TAB(),
                ["Определи род слова и падеж (Nom — кто?, Akk — кого? что?, Dat — кому? / после mit, in, bei …).", "Вспомни артикль: der / die / das / den / dem.",
                 "Возьми его последнюю букву как окончание: <b>der</b> → dies<b>er</b>, <b>den</b> → dies<b>en</b>, <b>dem</b> → dies<b>em</b>.", "Среднего рода — <b>dieses</b> (не «dies»)."],
                [("Dieser Drucker ist kaputt.", "Этот принтер сломан."), ("Drücken Sie diese Taste.", "Нажмите эту клавишу."), ("Ich nehme diesen Mantel.", "Я беру это пальто."), ("Mit diesem Gerät kann man Kaffee machen.", "Этим прибором можно сделать кофе.")],
                ["✗ Dies<b>es</b> Ordner → ✓ Dies<b>er</b> Ordner (der Ordner)", "✗ Probier dies<b>er</b> Kuchen → ✓ dies<b>en</b> Kuchen (Akk)", "✗ mit dies<b>en</b> Schlüssel → ✓ mit dies<b>em</b> Schlüssel (Dat)", "✗ dies<b>er</b> Handy → ✓ dies<b>es</b> Handy"])
    if lang == "de":
        return ("<p><b>dieser, diese, dieses</b> zeigen auf etwas Bestimmtes. Die Endungen sind wie beim Artikel der / die / das: "
                "de<b>r</b> → dies<b>er</b>, di<b>e</b> → dies<b>e</b>, da<b>s</b> → dies<b>es</b>, de<b>n</b> → dies<b>en</b>, de<b>m</b> → dies<b>em</b>.</p>" + TAB(),
                ["Bestimme Genus und Kasus.", "Denk an den Artikel: der / die / das / den / dem.", "Seine Endung ist die Endung von dies-: <b>der</b> → dies<b>er</b>, <b>den</b> → dies<b>en</b>, <b>dem</b> → dies<b>em</b>.", "Neutrum: <b>dieses</b>."],
                [("Dieser Drucker ist kaputt.", ""), ("Drücken Sie diese Taste.", ""), ("Ich nehme diesen Mantel.", ""), ("Mit diesem Gerät kann man Kaffee machen.", "")],
                ["✗ Dies<b>es</b> Ordner → ✓ Dies<b>er</b> Ordner (der Ordner)", "✗ Probier dies<b>er</b> Kuchen → ✓ dies<b>en</b> Kuchen (Akk)", "✗ mit dies<b>en</b> Schlüssel → ✓ mit dies<b>em</b> Schlüssel (Dat)", "✗ dies<b>er</b> Handy → ✓ dies<b>es</b> Handy"])
    return ("<p><b>dieser, diese, dieses</b> = \"this\". The endings are like the article der / die / das: "
            "de<b>r</b> → dies<b>er</b>, di<b>e</b> → dies<b>e</b>, da<b>s</b> → dies<b>es</b>, de<b>n</b> → dies<b>en</b>, de<b>m</b> → dies<b>em</b>.</p>" + TAB(),
            ["Find the gender and the case.", "Think of the article: der / die / das / den / dem.", "Its ending is the ending of dies-: <b>der</b> → dies<b>er</b>, <b>den</b> → dies<b>en</b>, <b>dem</b> → dies<b>em</b>.", "Neuter: <b>dieses</b>."],
            [("Dieser Drucker ist kaputt.", "This printer is broken."), ("Drücken Sie diese Taste.", "Press this key."), ("Ich nehme diesen Mantel.", "I'll take this coat."), ("Mit diesem Gerät kann man Kaffee machen.", "You can make coffee with this device.")],
            ["✗ Dies<b>es</b> Ordner → ✓ Dies<b>er</b> Ordner (der Ordner)", "✗ Probier dies<b>er</b> Kuchen → ✓ dies<b>en</b> Kuchen (acc.)", "✗ mit dies<b>en</b> Schlüssel → ✓ mit dies<b>em</b> Schlüssel (dat.)", "✗ dies<b>er</b> Handy → ✓ dies<b>es</b> Handy"])

RULE = rule(ELS, T, "dieser Drucker · diese Taste · mit diesem Gerät", {l: B(l) for l in ("ru", "de", "en")})
