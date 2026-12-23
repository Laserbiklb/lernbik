# A2.6.2 legen / liegen, stellen / stehen, hängen
from _lib import rule, note, table

ELS = {
 "legen": note("Действие, кладём (горизонтально), <b>Wohin?</b> → <b>legen</b> + Akkusativ.", "Handlung, horizontal, <b>Wohin?</b> → <b>legen</b> + Akkusativ.", "Action, lying flat, <b>where to?</b> → <b>legen</b> + accusative."),
 "liegen": note("Результат, лежит, <b>Wo?</b> → <b>liegen</b> + Dativ.", "Ergebnis, horizontal, <b>Wo?</b> → <b>liegen</b> + Dativ.", "Result, lying, <b>where?</b> → <b>liegen</b> + dative."),
 "stellen": note("Действие, ставим (вертикально), <b>Wohin?</b> → <b>stellen</b> + Akkusativ.", "Handlung, vertikal, <b>Wohin?</b> → <b>stellen</b> + Akkusativ.", "Action, standing upright, <b>where to?</b> → <b>stellen</b> + accusative."),
 "stehen": note("Результат, стоит, <b>Wo?</b> → <b>stehen</b> + Dativ.", "Ergebnis, vertikal, <b>Wo?</b> → <b>stehen</b> + Dativ.", "Result, standing, <b>where?</b> → <b>stehen</b> + dative."),
 "hängen": note("<b>hängen</b>: Wohin? (вешаю) + Akkusativ — Wo? (висит) + Dativ.", "<b>hängen</b>: Wohin? (Handlung) + Akkusativ — Wo? (Ergebnis) + Dativ.", "<b>hängen</b>: where to? (hang up) + accusative — where? (is hanging) + dative."),
}
T = """
P|legen|Wohin?|Ich ___ das Buch auf den Tisch.|lege|liege;stehe;legt|Я кладу книгу на стол.|I'm putting the book on the table.
P|legen|Wohin? + Akk|Leg die Zeitung auf ___ Sofa!|das|dem;den;der|Положи газету на диван!|Put the newspaper on the sofa!
T|legen|Wohin?|Wohin hast du meine Brille ___? (legen)|gelegt||Куда ты положил мои очки?|Where have you put my glasses?
E|legen|Wohin?|Ich liege den Schlüssel in die Schublade.|liege|lege|Я кладу ключ в ящик.|I'm putting the key in the drawer.
P|legen|Wohin?|Sie ___ das Baby ins Bett.|legt|liegt;stellt;steht|Она кладёт малыша в кроватку.|She's putting the baby to bed.
T|legen|Wohin? + Akk|Ich lege die Handtücher in ___ Schrank. (der)|den||Я кладу полотенца в шкаф.|I'm putting the towels in the cupboard.
P|legen|Wohin?|Wohin ___ ich die Teller?|lege|liege;stehe;liegt|Куда мне положить тарелки?|Where shall I put the plates?
E|legen|Wohin? + Akk|Leg die Jacke auf dem Stuhl!|dem|den|Положи куртку на стул!|Put the jacket on the chair!
P|legen|Wohin?|Er hat den Teppich in den Flur ___.|gelegt|gelegen;gestellt;gestanden|Он постелил ковёр в прихожей.|He's put the carpet in the hall.
T|legen|Wohin?|___ das Handy bitte nicht aufs Bett! (legen, du)|Leg|Lege|Не клади, пожалуйста, телефон на кровать!|Please don't put the phone on the bed!
P|liegen|Wo?|Das Buch ___ auf dem Tisch.|liegt|legt;stellt;lege|Книга лежит на столе.|The book is on the table.
P|liegen|Wo? + Dat|Der Schlüssel liegt in ___ Schublade.|der|die;den;das|Ключ лежит в ящике.|The key is in the drawer.
T|liegen|Wo?|Wo ___ meine Brille? (liegen)|liegt||Где мои очки?|Where are my glasses?
E|liegen|Wo?|Die Zeitung legt auf dem Sofa.|legt|liegt|Газета лежит на диване.|The newspaper is on the sofa.
P|liegen|Wo?|Das Baby ___ schon im Bett.|liegt|legt;stellt;liege|Малыш уже лежит в кроватке.|The baby is already in bed.
T|liegen|Wo? + Dat|Die Handtücher liegen in ___ Schrank. (der)|dem||Полотенца лежат в шкафу.|The towels are in the cupboard.
P|liegen|Wo?|Mein Handy hat gestern auf dem Bett ___.|gelegen|gelegt;gestanden;gestellt|Мой телефон вчера лежал на кровати.|My phone was on the bed yesterday.
E|liegen|Wo? + Dat|Der Teppich liegt in den Flur.|den|dem|Ковёр лежит в прихожей.|The carpet is in the hall.
P|liegen|Wo?|Lüneburg ___ in Niedersachsen.|liegt|legt;steht;stellt|Люнебург находится в Нижней Саксонии.|Lüneburg is in Lower Saxony.
T|liegen|Wo?|Die Teller ___ schon auf dem Tisch. (liegen)|liegen||Тарелки уже лежат на столе.|The plates are already on the table.
P|stellen|Wohin?|Ich ___ die Lampe in die Ecke.|stelle|stehe;lege;liege|Я ставлю лампу в угол.|I'm putting the lamp in the corner.
P|stellen|Wohin? + Akk|Stell die Flasche in ___ Kühlschrank!|den|dem;der;das|Поставь бутылку в холодильник!|Put the bottle in the fridge!
T|stellen|Wohin?|Wohin soll ich die Blumen ___? (stellen)|stellen||Куда мне поставить цветы?|Where shall I put the flowers?
E|stellen|Wohin?|Er steht das Fahrrad in den Keller.|steht|stellt|Он ставит велосипед в подвал.|He's putting the bike in the cellar.
P|stellen|Wohin?|Wir ___ den Tisch ans Fenster.|stellen|stehen;legen;liegen|Мы ставим стол к окну.|We're putting the table by the window.
T|stellen|Wohin? + Akk|Ich stelle die Tassen auf ___ Tisch. (der)|den||Я ставлю чашки на стол.|I'm putting the cups on the table.
P|stellen|Wohin?|Hast du die Milch in den Kühlschrank ___?|gestellt|gestanden;gelegen;stellen|Ты поставил молоко в холодильник?|Have you put the milk in the fridge?
E|stellen|Wohin? + Akk|Stell den Stuhl neben dem Schrank!|dem|den|Поставь стул рядом со шкафом!|Put the chair next to the cupboard!
P|stellen|Wohin?|Sie ___ die Vase auf das Regal.|stellt|steht;legt;liegt|Она ставит вазу на полку.|She's putting the vase on the shelf.
T|stellen|Wohin?|___ die Schuhe bitte vor die Tür! (stellen, ihr)|Stellt||Поставьте, пожалуйста, обувь за дверь!|Please put your shoes outside the door!
P|stehen|Wo?|Die Lampe ___ in der Ecke.|steht|stellt;liegt;legt|Лампа стоит в углу.|The lamp is in the corner.
P|stehen|Wo? + Dat|Die Flasche steht in ___ Kühlschrank.|dem|den;der;das|Бутылка стоит в холодильнике.|The bottle is in the fridge.
T|stehen|Wo?|Wo ___ die Blumen? — Auf dem Balkon. (stehen)|stehen||Где стоят цветы? — На балконе.|Where are the flowers? — On the balcony.
E|stehen|Wo?|Das Fahrrad stellt im Keller.|stellt|steht|Велосипед стоит в подвале.|The bike is in the cellar.
P|stehen|Wo? + Dat|Der Tisch steht an ___ Fenster.|dem|das;den;der|Стол стоит у окна.|The table is by the window.
T|stehen|Wo?|Die Tassen ___ auf dem Tisch. (stehen)|stehen||Чашки стоят на столе.|The cups are on the table.
P|stehen|Wo?|Das Auto hat die ganze Nacht vor dem Haus ___.|gestanden|gestellt;gelegen;gelegt|Машина всю ночь простояла перед домом.|The car stood in front of the house all night.
E|stehen|Wo? + Dat|Der Stuhl steht neben den Schrank.|den|dem|Стул стоит рядом со шкафом.|The chair is next to the cupboard.
P|stehen|Wo?|Die Vase ___ auf dem Regal.|steht|stellt;liegt;hängt|Ваза стоит на полке.|The vase is on the shelf.
T|stehen|Wo? + Dat|Die Schuhe stehen vor ___ Tür. (die)|der||Обувь стоит за дверью.|The shoes are outside the door.
P|hängen|Wohin? + Akk|Ich hänge das Bild an ___ Wand.|die|der;den;dem|Я вешаю картину на стену.|I'm hanging the picture on the wall.
P|hängen|Wo? + Dat|Das Bild hängt an ___ Wand.|der|die;den;dem|Картина висит на стене.|The picture is on the wall.
T|hängen|Wohin? + Akk|Häng die Jacke in ___ Schrank! (der)|den||Повесь куртку в шкаф!|Hang the jacket in the wardrobe!
E|hängen|Wo? + Dat|Die Jacke hängt in den Schrank.|den|dem|Куртка висит в шкафу.|The jacket is in the wardrobe.
P|hängen|Wohin?|Wir haben die Lampe über den Tisch ___.|gehängt|gehangen;gelegt;gestellt|Мы повесили лампу над столом.|We've hung the lamp above the table.
T|hängen|Wo? + Dat|Die Lampe hängt über ___ Tisch. (der)|dem||Лампа висит над столом.|The lamp hangs above the table.
P|hängen|Wo?|Der Kalender hat immer in der Küche ___.|gehangen|gehängt;gelegen;gestanden|Календарь всегда висел на кухне.|The calendar always hung in the kitchen.
E|hängen|Wohin? + Akk|Ich hänge den Spiegel neben der Tür.|der|die|Я вешаю зеркало рядом с дверью.|I'm hanging the mirror next to the door.
O|liegen|legen → liegen|Ich lege das Buch auf den Tisch.|Jetzt liegt es auf dem Tisch.|Es liegt jetzt auf dem Tisch.|Я кладу книгу на стол. — Теперь она лежит на столе.|I put the book on the table. — Now it's on the table.
O|stehen|stellen → stehen|Ich stelle die Lampe in die Ecke.|Jetzt steht sie in der Ecke.|Sie steht jetzt in der Ecke.|Я ставлю лампу в угол. — Теперь она стоит в углу.|I put the lamp in the corner. — Now it's in the corner.
O|hängen|hängen → hängen|Ich hänge das Bild an die Wand.|Jetzt hängt es an der Wand.|Es hängt jetzt an der Wand.|Я вешаю картину на стену. — Теперь она висит на стене.|I hang the picture on the wall. — Now it's on the wall.
O|legen|liegen → legen|Wo ist der Schlüssel? Er liegt nicht im Regal.|Ich lege ihn ins Regal.||Где ключ? Его нет на полке. — Я кладу его на полку.|Where's the key? It isn't on the shelf. — I'm putting it on the shelf.
"""
TAB = lambda h: table(h, [["legen (+ Akk)", "liegen (+ Dat)", "Ich <b>lege</b> das Buch auf <b>den</b> Tisch. → Es <b>liegt</b> auf <b>dem</b> Tisch."],
                          ["stellen (+ Akk)", "stehen (+ Dat)", "Ich <b>stelle</b> die Lampe in <b>die</b> Ecke. → Sie <b>steht</b> in <b>der</b> Ecke."],
                          ["hängen (+ Akk)", "hängen (+ Dat)", "Ich <b>hänge</b> das Bild an <b>die</b> Wand. → Es <b>hängt</b> an <b>der</b> Wand."]])
def B(lang):
    if lang == "ru":
        return ("<p>Есть пары глаголов: <b>действие</b> (кто-то кладёт / ставит / вешает — вопрос <b>Wohin?</b>, после предлога <b>Akkusativ</b>) "
                "и <b>результат</b> (вещь лежит / стоит / висит — вопрос <b>Wo?</b>, после предлога <b>Dativ</b>). "
                "legen → liegen (горизонтально), stellen → stehen (вертикально), hängen → hängen. Partizip: gelegt / gelegen, gestellt / gestanden, gehängt / gehangen.</p>" + TAB(["Куда? (действие)", "Где? (результат)", "Пример"]),
                ["Кто-то что-то перемещает? → legen / stellen / hängen + <b>Akkusativ</b> (auf den Tisch).", "Вещь просто находится там? → liegen / stehen / hängen + <b>Dativ</b> (auf dem Tisch).",
                 "Плоское, лёжа → legen / liegen. Стоймя → stellen / stehen.", "Подсказка: глаголы действия — правильные (stellt, gestellt); глаголы места — с другой гласной (liegt, gelegen)."],
                [("Ich lege das Buch auf den Tisch.", "Я кладу книгу на стол."), ("Das Buch liegt auf dem Tisch.", "Книга лежит на столе."),
                 ("Stell die Flasche in den Kühlschrank!", "Поставь бутылку в холодильник!"), ("Das Bild hängt an der Wand.", "Картина висит на стене.")],
                ["✗ Ich <b>liege</b> den Schlüssel in die Schublade → ✓ Ich <b>lege</b> …", "✗ Die Zeitung <b>legt</b> auf dem Sofa → ✓ Die Zeitung <b>liegt</b> …",
                 "✗ Leg die Jacke auf <b>dem</b> Stuhl → ✓ auf <b>den</b> Stuhl (Wohin? → Akk)", "✗ Das Fahrrad <b>stellt</b> im Keller → ✓ Das Fahrrad <b>steht</b> im Keller"])
    if lang == "de":
        return ("<p>Es gibt Verbpaare: die <b>Handlung</b> (jemand legt / stellt / hängt — Frage <b>Wohin?</b>, nach der Präposition <b>Akkusativ</b>) "
                "und das <b>Ergebnis</b> (etwas liegt / steht / hängt — Frage <b>Wo?</b>, nach der Präposition <b>Dativ</b>). "
                "legen → liegen (horizontal), stellen → stehen (vertikal), hängen → hängen. Partizip: gelegt / gelegen, gestellt / gestanden, gehängt / gehangen.</p>" + TAB(["Wohin? (Handlung)", "Wo? (Ergebnis)", "Beispiel"]),
                ["Bewegt jemand etwas? → legen / stellen / hängen + <b>Akkusativ</b> (auf den Tisch).", "Ist etwas einfach da? → liegen / stehen / hängen + <b>Dativ</b> (auf dem Tisch).",
                 "Flach → legen / liegen. Aufrecht → stellen / stehen.", "Tipp: Die Handlungsverben sind regelmäßig (stellt, gestellt), die Ortsverben nicht (liegt, gelegen)."],
                [("Ich lege das Buch auf den Tisch.", ""), ("Das Buch liegt auf dem Tisch.", ""), ("Stell die Flasche in den Kühlschrank!", ""), ("Das Bild hängt an der Wand.", "")],
                ["✗ Ich <b>liege</b> den Schlüssel in die Schublade → ✓ Ich <b>lege</b> …", "✗ Die Zeitung <b>legt</b> auf dem Sofa → ✓ Die Zeitung <b>liegt</b> …",
                 "✗ Leg die Jacke auf <b>dem</b> Stuhl → ✓ auf <b>den</b> Stuhl (Wohin? → Akk)", "✗ Das Fahrrad <b>stellt</b> im Keller → ✓ Das Fahrrad <b>steht</b> im Keller"])
    return ("<p>These verbs come in pairs: the <b>action</b> (someone lays / stands / hangs something — question <b>Wohin?</b>, accusative after the preposition) "
            "and the <b>result</b> (something lies / stands / hangs — question <b>Wo?</b>, dative after the preposition). "
            "legen → liegen (flat), stellen → stehen (upright), hängen → hängen. Participles: gelegt / gelegen, gestellt / gestanden, gehängt / gehangen.</p>" + TAB(["Where to? (action)", "Where? (result)", "Example"]),
            ["Is someone moving something? → legen / stellen / hängen + <b>accusative</b> (auf den Tisch).", "Is something just there? → liegen / stehen / hängen + <b>dative</b> (auf dem Tisch).",
             "Flat → legen / liegen. Upright → stellen / stehen.", "Tip: the action verbs are regular (stellt, gestellt); the place verbs aren't (liegt, gelegen)."],
            [("Ich lege das Buch auf den Tisch.", "I'm putting the book on the table."), ("Das Buch liegt auf dem Tisch.", "The book is on the table."),
             ("Stell die Flasche in den Kühlschrank!", "Put the bottle in the fridge!"), ("Das Bild hängt an der Wand.", "The picture is on the wall.")],
            ["✗ Ich <b>liege</b> den Schlüssel in die Schublade → ✓ Ich <b>lege</b> …", "✗ Die Zeitung <b>legt</b> auf dem Sofa → ✓ Die Zeitung <b>liegt</b> …",
             "✗ Leg die Jacke auf <b>dem</b> Stuhl → ✓ auf <b>den</b> Stuhl (Wohin? → acc.)", "✗ Das Fahrrad <b>stellt</b> im Keller → ✓ Das Fahrrad <b>steht</b> im Keller"])

RULE = rule(ELS, T, "Ich lege das Buch auf den Tisch. → Es liegt auf dem Tisch.", {l: B(l) for l in ("ru", "de", "en")})
