# A2.2.1 Nebensätze mit dass
from _lib import rule, note, table

ELS = {
 "dass": note("«что» после ich finde / denke / glaube / weiß, es ist wichtig … → <b>dass</b>.", "Nach ich finde / denke / glaube / weiß, es ist wichtig … → <b>dass</b>.", "\"that\" after ich finde / denke / glaube / weiß, es ist wichtig … → <b>dass</b>."),
 "Ende": note("После dass изменяемый глагол — <b>в конце</b>.", "Nach dass steht das konjugierte Verb <b>am Ende</b>.", "After dass the conjugated verb goes <b>at the end</b>."),
 "das": note("<b>das</b> (одна s) — артикль или «это/который»; союз «что» — <b>dass</b> (две s).", "<b>das</b> ist Artikel oder Pronomen; die Konjunktion ist <b>dass</b>.", "<b>das</b> is an article or pronoun; the conjunction \"that\" is <b>dass</b>."),
}
T = """
P|dass|ich denke, dass|Ich denke, ___ das Internet nützlich ist.|dass|das;weil;ob|Я думаю, что интернет полезен.|I think that the internet is useful.
P|dass|ich finde, dass|Ich finde, ___ Fernsehen langweilig ist.|dass|das;weil;wenn|Я считаю, что телевидение скучное.|I find that TV is boring.
T|dass|ich glaube, dass|Ich glaube, ___ er heute nicht kommt.||Я думаю, что он сегодня не придёт.|I believe he isn't coming today.
E|dass|ich weiß, dass|Ich weiß, ob du recht hast.|ob|dass|Я знаю, что ты прав.|I know that you're right.
P|dass|es ist wichtig, dass|Es ist wichtig, ___ Kinder genug schlafen.|dass|das;weil;denn|Важно, чтобы дети высыпались.|It's important that children get enough sleep.
T|dass|ich hoffe, dass|Ich hoffe, ___ das Wetter morgen schön ist.||Надеюсь, что завтра будет хорошая погода.|I hope the weather is nice tomorrow.
P|dass|er sagt, dass|Er sagt, ___ er keine Zeit hat.|dass|das;weil;ob|Он говорит, что у него нет времени.|He says he has no time.
E|dass|ich finde, dass|Ich finde, weil Handys zu teuer sind.|weil|dass|Я считаю, что телефоны слишком дорогие.|I think that mobiles are too expensive.
P|dass|ich bin sicher, dass|Ich bin sicher, ___ du die Prüfung schaffst.|dass|das;ob;wenn|Я уверен, что ты сдашь экзамен.|I'm sure that you'll pass the exam.
T|dass|es ist schön, dass|Es ist schön, ___ du da bist.||Здорово, что ты здесь.|It's nice that you're here.
P|dass|ich freue mich, dass|Ich freue mich, ___ ihr kommt.|dass|das;ob;was|Я рад, что вы придёте.|I'm glad you're coming.
P|dass|meinst du, dass|Meinst du, ___ das eine gute Idee ist?|dass|das;weil;wenn|Ты думаешь, что это хорошая идея?|Do you think that's a good idea?
T|dass|schade, dass|Schade, ___ du nicht mitkommen kannst.||Жаль, что ты не можешь пойти.|It's a pity you can't come along.
E|dass|ich hoffe, dass|Ich hoffe, wenn es dir gut geht.|wenn|dass|Надеюсь, что у тебя всё хорошо.|I hope you're well.
P|dass|viele Leute sagen, dass|Viele Leute sagen, ___ Social Media gefährlich ist.|dass|das;weil;ob|Многие говорят, что соцсети опасны.|Many people say that social media is dangerous.
P|Ende|dass … Verb|Ich denke, dass das Internet nützlich ___.|ist|sind;sein;bin|Я думаю, что интернет полезен.|I think the internet is useful.
T|Ende|dass … Verb|Er sagt, dass er morgen ___. (kommen)|kommt||Он говорит, что придёт завтра.|He says he's coming tomorrow.
O|Ende|dass … Verb|Meinung: Das Buch ist spannend.|Ich finde, dass das Buch spannend ist.||Мнение: книга захватывающая. — Я считаю, что книга захватывающая.|Opinion: the book is exciting. — I think the book is exciting.
O|Ende|dass … Verb|Meinung: Er hat recht.|Ich glaube, dass er recht hat.||Мнение: он прав. — Я думаю, что он прав.|Opinion: he's right. — I believe he's right.
P|Ende|dass … Modalverb|Ich weiß, dass ich mehr lernen ___.|muss|müssen;musst;gemusst|Я знаю, что мне нужно больше учиться.|I know I have to study more.
T|Ende|dass … Perfekt|Ich glaube, dass er schon gegessen ___.|hat||Я думаю, что он уже поел.|I think he's already eaten.
O|Ende|dass … Verb|Hoffnung: Du bist bald wieder gesund.|Ich hoffe, dass du bald gesund bist.||Надежда: ты скоро поправишься. — Надеюсь, что ты скоро поправишься.|Hope: you'll be well soon. — I hope you're well again soon.
P|Ende|dass … trennbar|Sie sagt, dass der Kurs morgen ___.|anfängt|fängt an;anfangen;angefangen|Она говорит, что курс начинается завтра.|She says the course starts tomorrow.
O|Ende|dass … Verb|Meinung: Fernsehen ist langweilig.|Ich finde, dass Fernsehen langweilig ist.||Мнение: телевизор — скучно. — Я считаю, что телевизор скучный.|Opinion: TV is boring. — I find TV boring.
T|Ende|dass … Verb|Es ist wichtig, dass man viel Wasser ___. (trinken)|trinkt||Важно пить много воды.|It's important to drink a lot of water.
O|Ende|dass … Modalverb|Information: Wir können früher gehen.|Der Chef sagt, dass wir früher gehen können.||Информация: можно уйти раньше. — Начальник говорит, что можно уйти раньше.|Information: we can leave earlier. — The boss says we can leave earlier.
P|Ende|dass … Verb|Ich finde es gut, dass du Deutsch ___.|lernst|lernen;lernt;gelernt|Мне нравится, что ты учишь немецкий.|I think it's good that you're learning German.
T|Ende|dass … Perfekt|Schade, dass du die Party verpasst ___.|hast||Жаль, что ты пропустил вечеринку.|It's a pity you missed the party.
O|Ende|dass … Verb|Wissen: Das Büro ist heute geschlossen.|Ich weiß, dass das Büro geschlossen ist.||Знание: офис сегодня закрыт. — Я знаю, что офис закрыт.|Knowledge: the office is closed today. — I know the office is closed.
P|Ende|dass … Verb|Glaubst du, dass es heute noch ___?|regnet|regnen;geregnet;regne|Думаешь, сегодня ещё пойдёт дождь?|Do you think it'll rain today?
P|das|das / dass|Ich glaube, ___ das stimmt.|dass|das;des;dess|Я думаю, что это правда.|I think that's true.
P|das|das / dass|___ Buch ist spannend.|Das|Dass;Der;Die|Книга захватывающая.|The book is exciting.
T|das|das / dass|Weißt du, ___ ich morgen Geburtstag habe?|dass||Ты знаешь, что у меня завтра день рождения?|Do you know that it's my birthday tomorrow?
E|das|das / dass|Ich denke, das du recht hast.|das|dass|Я думаю, что ты прав.|I think you're right.
P|das|das / dass|___ ist eine gute Idee!|Das|Dass;Der;Die|Это хорошая идея!|That's a good idea!
P|das|das / dass|Ich finde, ___ das Auto zu teuer ist.|dass|das;der;des|Я считаю, что машина слишком дорогая.|I think the car is too expensive.
E|das|das / dass|Dass Wetter ist heute schön.|Dass|Das|Сегодня хорошая погода.|The weather is nice today.
T|das|das / dass|Ich hoffe, ___ das Paket heute kommt.|dass||Надеюсь, что посылка придёт сегодня.|I hope the parcel comes today.
P|das|das / dass|Das Kind, ___ dort spielt, ist mein Sohn.|das|dass;der;die|Ребёнок, который там играет, — мой сын.|The child playing over there is my son.
E|das|das / dass|Es ist gut, das du hier bist.|das|dass|Хорошо, что ты здесь.|It's good that you're here.
P|das|das / dass|Hast du gehört, ___ Anna ein Baby bekommen hat?|dass|das;weil;wenn|Ты слышал, что у Анны родился ребёнок?|Have you heard that Anna has had a baby?
T|das|das / dass|Ich weiß, ___ du das kannst.|dass||Я знаю, что ты это можешь.|I know you can do it.
P|das|das / dass|Ich nehme ___ Fahrrad, nicht das Auto.|das|dass;den;der|Я возьму велосипед, а не машину.|I'll take the bike, not the car.
E|das|das / dass|Er hat gesagt, das er später kommt.|das|dass|Он сказал, что придёт позже.|He said he'd come later.
O|dass|dass|Meinung: Das Internet ist nützlich.|Ich denke, dass das Internet nützlich ist.||Мнение: интернет полезен. — Я думаю, что интернет полезен.|Opinion: the internet is useful. — I think that the internet is useful.
O|dass|dass|Hoffnung: Es klappt.|Ich hoffe, dass es klappt.||Надежда: всё получится. — Надеюсь, что всё получится.|Hope: it works out. — I hope it works out.
P|dass|es ist schade, dass|Es ist schade, ___ der Urlaub schon vorbei ist.|dass|das;weil;ob|Жаль, что отпуск уже закончился.|It's a pity the holiday is already over.
T|dass|ich weiß, dass|Ich weiß, ___ du viel Arbeit hast.||Я знаю, что у тебя много работы.|I know you have a lot of work.
P|dass|wir hoffen, dass|Wir hoffen, ___ ihr bald wiederkommt.|dass|das;ob;weil|Мы надеемся, что вы скоро приедете снова.|We hope you'll come again soon.
O|dass|dass|Information: Der Zug hat Verspätung.|Er sagt, dass der Zug Verspätung hat.||Информация: поезд опаздывает. — Он говорит, что поезд опаздывает.|Information: the train is late. — He says the train is late.
"""
TAB = lambda h: table(h[:2], [["Ich denke,", "<b>dass</b> das Internet nützlich <b>ist</b>."], ["Es ist wichtig,", "<b>dass</b> Kinder genug <b>schlafen</b>."], ["Ich glaube,", "<b>dass</b> er heute nicht <b>kommt</b>."]])
def B(lang):
    t = {"ru": ["Главная часть", "Придаточное с dass"], "de": ["Hauptsatz", "dass-Satz"], "en": ["Main clause", "dass clause"]}[lang]
    if lang == "ru":
        return ("<p><b>dass</b> = «что» после глаголов мнения, знания, чувства: ich finde, ich denke, ich glaube, ich weiß, ich hoffe, er sagt, es ist wichtig, schade … "
                "Глагол в придаточном — <b>в конце</b> (Ende). Перед dass — запятая. Не путай: <b>das</b> (одна s) — артикль или «это», <b>dass</b> (две s) — союз «что».</p>" + TAB(t),
                ["Мнение, знание, надежда + «что» → <b>dass</b>.", "После dass: подлежащее, …, глагол в конец: dass das Internet nützlich <b>ist</b>.",
                 "Можно заменить на «это / который»? → <b>das</b>. Это «что» после «я думаю / знаю»? → <b>dass</b>.", "Перед dass всегда запятая."],
                [("Ich denke, dass das Internet nützlich ist.", "Я думаю, что интернет полезен."), ("Ich hoffe, dass du bald gesund bist.", "Надеюсь, что ты скоро поправишься."),
                 ("Es ist wichtig, dass Kinder genug schlafen.", "Важно, чтобы дети высыпались."), ("Ich glaube, dass das stimmt.", "Думаю, что это правда.")],
                ["✗ Ich denke, <b>das</b> du recht hast → ✓ <b>dass</b>", "✗ dass das Internet <b>ist</b> nützlich → ✓ dass das Internet nützlich <b>ist</b>",
                 "✗ Ich finde, <b>weil</b> … (мнение) → ✓ Ich finde, <b>dass</b> …", "✗ <b>Dass</b> Wetter ist schön → ✓ <b>Das</b> Wetter …"])
    if lang == "de":
        return ("<p><b>dass</b> steht nach Verben der Meinung, des Wissens und des Gefühls: ich finde, ich denke, ich glaube, ich weiß, ich hoffe, er sagt, es ist wichtig, schade … "
                "Das Verb steht <b>am Ende</b>. Vor dass steht ein Komma. Nicht verwechseln: <b>das</b> — Artikel oder Pronomen, <b>dass</b> — Konjunktion.</p>" + TAB(t),
                ["Meinung, Wissen, Hoffnung + Inhalt → <b>dass</b>.", "Nach dass: Subjekt, …, Verb am Ende: dass das Internet nützlich <b>ist</b>.",
                 "Kann man „dies / welches“ sagen? → <b>das</b>. Sonst nach ich denke / weiß → <b>dass</b>.", "Vor dass immer ein Komma."],
                [("Ich denke, dass das Internet nützlich ist.", ""), ("Ich hoffe, dass du bald gesund bist.", ""), ("Es ist wichtig, dass Kinder genug schlafen.", ""), ("Ich glaube, dass das stimmt.", "")],
                ["✗ Ich denke, <b>das</b> du recht hast → ✓ <b>dass</b>", "✗ dass das Internet <b>ist</b> nützlich → ✓ dass das Internet nützlich <b>ist</b>",
                 "✗ Ich finde, <b>weil</b> … (Meinung) → ✓ Ich finde, <b>dass</b> …", "✗ <b>Dass</b> Wetter ist schön → ✓ <b>Das</b> Wetter …"])
    return ("<p><b>dass</b> = \"that\" after verbs of opinion, knowledge and feeling: ich finde, ich denke, ich glaube, ich weiß, ich hoffe, er sagt, es ist wichtig, schade … "
            "The verb goes to the <b>end</b> (Ende). A comma goes before dass. Don't mix up: <b>das</b> (one s) — article or \"this/which\", <b>dass</b> (two s) — the conjunction \"that\".</p>" + TAB(t),
            ["Opinion, knowledge, hope + \"that\" → <b>dass</b>.", "After dass: subject, …, verb at the end: dass das Internet nützlich <b>ist</b>.",
             "Can you say \"this / which\"? → <b>das</b>. \"that\" after I think / know? → <b>dass</b>.", "Always a comma before dass."],
            [("Ich denke, dass das Internet nützlich ist.", "I think that the internet is useful."), ("Ich hoffe, dass du bald gesund bist.", "I hope you're well soon."),
             ("Es ist wichtig, dass Kinder genug schlafen.", "It's important that children sleep enough."), ("Ich glaube, dass das stimmt.", "I believe that's true.")],
            ["✗ Ich denke, <b>das</b> du recht hast → ✓ <b>dass</b>", "✗ dass das Internet <b>ist</b> nützlich → ✓ dass das Internet nützlich <b>ist</b>",
             "✗ Ich finde, <b>weil</b> … (an opinion) → ✓ Ich finde, <b>dass</b> …", "✗ <b>Dass</b> Wetter ist schön → ✓ <b>Das</b> Wetter …"])

RULE = rule(ELS, T, "Ich finde, dass Fernsehen langweilig ist.", {l: B(l) for l in ("ru", "de", "en")})
