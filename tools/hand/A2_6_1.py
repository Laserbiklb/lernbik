# A2.6.1 Reflexive Verben
from _lib import rule, note, table

ELS = {
 "mich": note("ich → <b>mich</b>.", "ich → <b>mich</b>.", "ich → <b>mich</b>."),
 "dich": note("du → <b>dich</b>.", "du → <b>dich</b>.", "du → <b>dich</b>."),
 "sich": note("er, sie, es, sie (они), Sie → <b>sich</b>.", "er, sie, es, sie (Plural), Sie → <b>sich</b>.", "er, sie, es, sie (they), Sie → <b>sich</b>."),
 "uns": note("wir → <b>uns</b>.", "wir → <b>uns</b>.", "wir → <b>uns</b>."),
 "euch": note("ihr → <b>euch</b>.", "ihr → <b>euch</b>.", "ihr → <b>euch</b>."),
}
T = """
P|mich|sich freuen|Ich freue ___ auf das Wochenende.|mich|sich;dich;mir|Я жду выходных.|I'm looking forward to the weekend.
P|mich|sich interessieren|Ich interessiere ___ für Kunst.|mich|sich;mir;dich|Я интересуюсь искусством.|I'm interested in art.
T|mich|sich ausruhen|Nach der Arbeit ruhe ich ___ aus.||После работы я отдыхаю.|After work I have a rest.
E|mich|sich ärgern|Ich ärgere sich über den Stau.|sich|mich|Я злюсь из-за пробки.|I'm annoyed about the traffic jam.
P|mich|sich beeilen|Ich muss ___ beeilen, der Bus kommt!|mich|sich;dich;uns|Мне надо поторопиться, автобус идёт!|I have to hurry, the bus is coming!
T|mich|sich erinnern|Ich erinnere ___ gut an meine Kindheit.||Я хорошо помню своё детство.|I remember my childhood well.
P|mich|sich fühlen|Heute fühle ich ___ nicht gut.|mich|sich;mir;dich|Сегодня я плохо себя чувствую.|I don't feel well today.
E|mich|sich anziehen|Ich ziehe sich schnell an.|sich|mich|Я быстро одеваюсь.|I get dressed quickly.
P|mich|sich bewerben|Ich bewerbe ___ um die Stelle.|mich|sich;mir;dich|Я подаю заявку на это место.|I'm applying for the job.
T|mich|sich duschen|Ich dusche ___ jeden Morgen.||Я принимаю душ каждое утро.|I have a shower every morning.
P|dich|sich freuen|Freust du ___ auf die Ferien?|dich|sich;mich;dir|Ты ждёшь каникул?|Are you looking forward to the holidays?
P|dich|sich beeilen|Beeil ___, wir sind spät dran!|dich|sich;mich;euch|Поторопись, мы опаздываем!|Hurry up, we're late!
T|dich|sich interessieren|Interessierst du ___ für Fußball?||Ты интересуешься футболом?|Are you interested in football?
E|dich|sich treffen|Triffst du sich heute mit Anna?|sich|dich|Ты сегодня встречаешься с Анной?|Are you meeting Anna today?
P|dich|sich erinnern|Erinnerst du ___ an mich?|dich|sich;mich;dir|Ты меня помнишь?|Do you remember me?
T|dich|sich setzen|Setz ___ bitte!||Садись, пожалуйста!|Sit down, please!
P|dich|sich ärgern|Warum ärgerst du ___ so?|dich|sich;mir;dir|Почему ты так злишься?|Why are you so annoyed?
E|dich|sich entschuldigen|Du musst sich bei ihr entschuldigen.|sich|dich|Тебе нужно извиниться перед ней.|You have to apologise to her.
P|dich|sich fühlen|Wie fühlst du ___ heute?|dich|sich;mich;dir|Как ты себя сегодня чувствуешь?|How are you feeling today?
T|dich|sich ausruhen|Ruh ___ ein bisschen aus!||Отдохни немного!|Have a little rest!
P|sich|sich freuen|Sie freut ___ über das Geschenk.|sich|ihr;sie;mich|Она радуется подарку.|She's happy about the present.
P|sich|sich interessieren|Er interessiert ___ für Politik.|sich|ihn;ihm;dich|Он интересуется политикой.|He's interested in politics.
T|sich|sich treffen|Die Kollegen treffen ___ jeden Freitag.||Коллеги встречаются каждую пятницу.|The colleagues meet every Friday.
E|sich|sich verabreden|Meine Freunde verabreden uns fürs Kino.|uns|sich|Мои друзья договариваются пойти в кино.|My friends are arranging to go to the cinema.
P|sich|sich setzen|Bitte setzen Sie ___!|sich|Sie;Ihnen;euch|Садитесь, пожалуйста!|Please sit down!
T|sich|sich ärgern|Der Chef ärgert ___ über die Verspätung.||Начальник злится из-за опоздания.|The boss is annoyed about the delay.
P|sich|sich kümmern|Die Oma kümmert ___ um die Kinder.|sich|ihr;sie;uns|Бабушка заботится о детях.|Grandma looks after the children.
E|sich|sich streiten|Die Kinder streiten euch oft.|euch|sich|Дети часто ссорятся.|The children often argue.
P|sich|sich entschuldigen|Er entschuldigt ___ für den Fehler.|sich|ihm;ihr;er|Он извиняется за ошибку.|He apologises for the mistake.
T|sich|sich anziehen|Das Kind zieht ___ allein an.||Ребёнок одевается сам.|The child gets dressed by himself.
P|sich|sich bewerben|Viele Leute bewerben ___ um die Wohnung.|sich|uns;euch;ihnen|Многие подают заявки на квартиру.|Many people are applying for the flat.
P|uns|sich freuen|Wir freuen ___ auf euren Besuch.|uns|sich;euch;wir|Мы ждём вашего приезда.|We're looking forward to your visit.
P|uns|sich treffen|Wir treffen ___ um acht am Bahnhof.|uns|sich;unser;wir|Встречаемся в восемь на вокзале.|We're meeting at eight at the station.
T|uns|sich streiten|Wir streiten ___ nie.||Мы никогда не ссоримся.|We never argue.
E|uns|sich verabreden|Wir haben sich für Samstag verabredet.|sich|uns|Мы договорились на субботу.|We've arranged to meet on Saturday.
P|uns|sich beeilen|Wir müssen ___ beeilen!|uns|sich;euch;wir|Нам надо поторопиться!|We have to hurry!
T|uns|sich kennen|Wir kennen ___ seit zehn Jahren.||Мы знаем друг друга десять лет.|We've known each other for ten years.
P|uns|sich interessieren|Wir interessieren ___ für die Wohnung.|uns|sich;euch;wir|Нас интересует квартира.|We're interested in the flat.
E|uns|sich ausruhen|Am Sonntag ruhen wir euch aus.|euch|uns|В воскресенье мы отдыхаем.|On Sunday we have a rest.
T|uns|sich erinnern|Erinnern wir ___ noch an den Weg?||Мы ещё помним дорогу?|Do we still remember the way?
P|euch|sich freuen|Freut ihr ___ auf die Reise?|euch|sich;uns;ihr|Вы ждёте поездки?|Are you looking forward to the trip?
P|euch|sich beeilen|Kinder, beeilt ___!|euch|sich;uns;dich|Дети, поторопитесь!|Children, hurry up!
T|euch|sich treffen|Wo trefft ihr ___ heute?||Где вы сегодня встречаетесь?|Where are you meeting today?
E|euch|sich setzen|Setzt sich bitte, das Essen ist fertig!|sich|euch|Садитесь, пожалуйста, еда готова!|Sit down, please, the food is ready!
P|euch|sich streiten|Warum streitet ihr ___ schon wieder?|euch|sich;uns;ihr|Почему вы опять ссоритесь?|Why are you arguing again?
T|euch|sich interessieren|Interessiert ihr ___ für Musik?||Вы интересуетесь музыкой?|Are you interested in music?
P|euch|sich anmelden|Habt ihr ___ schon für den Kurs angemeldet?|euch|sich;mir;ihr|Вы уже записались на курс?|Have you already signed up for the course?
E|euch|sich waschen|Wascht uns die Hände vor dem Essen!|uns|euch|Мойте руки перед едой!|Wash your hands before eating!
T|euch|sich ärgern|Ärgert ihr ___ über das Wetter?||Вас злит погода?|Are you annoyed about the weather?
O|mich|sich freuen|Bald sind Ferien.|Ich freue mich auf die Ferien.||Скоро каникулы. — Я жду каникул.|The holidays are coming. — I'm looking forward to the holidays.
O|sich|sich interessieren|Sein Hobby: Geschichte|Er interessiert sich für Geschichte.||Его хобби — история. — Он интересуется историей.|His hobby: history. — He's interested in history.
O|uns|sich treffen|Freitag, 18 Uhr, Café|Wir treffen uns im Café.|Im Café treffen wir uns.|Пятница, 18 часов, кафе. — Мы встречаемся в кафе.|Friday, 6 pm, café. — We're meeting at the café.
"""
TAB = lambda h: table(h, [["ich", "<b>mich</b>", "Ich freue <b>mich</b>."], ["du", "<b>dich</b>", "Du freust <b>dich</b>."], ["er / sie / es", "<b>sich</b>", "Sie freut <b>sich</b>."], ["wir", "<b>uns</b>", "Wir freuen <b>uns</b>."], ["ihr", "<b>euch</b>", "Ihr freut <b>euch</b>."], ["sie / Sie", "<b>sich</b>", "Sie freuen <b>sich</b>."]])
def B(lang):
    if lang == "ru":
        return ("<p>Возвратные глаголы (как русские на -ся) имеют местоимение, которое <b>меняется по лицам</b>: ich → <b>mich</b>, du → <b>dich</b>, er/sie/es/Sie → <b>sich</b>, wir → <b>uns</b>, ihr → <b>euch</b>. "
                "Возвратный ли глагол, видно по словарю: <b>sich</b> freuen, <b>sich</b> interessieren — но warten (без sich). Местоимение стоит сразу после спрягаемого глагола, а если подлежащее-местоимение стоит после глагола — сразу после него: Heute fühle ich <b>mich</b> gut.</p>" + TAB(["Кто", "Местоимение", "Пример"]),
                ["Найди подлежащее: ich, du, wir …", "Подбери местоимение: ich → mich, du → dich, wir → uns, ihr → euch, все остальные → <b>sich</b>.",
                 "sich — только для 3-го лица и Sie: Ich freue <b>mich</b>, не «ich freue sich».", "Ставь его сразу после глагола (или после ich/du после глагола): Ich freue <b>mich</b> … · Freust du <b>dich</b>?"],
                [("Ich freue mich auf das Wochenende.", "Я жду выходных."), ("Interessierst du dich für Fußball?", "Ты интересуешься футболом?"),
                 ("Wir treffen uns um acht.", "Встречаемся в восемь."), ("Bitte setzen Sie sich!", "Садитесь, пожалуйста!")],
                ["✗ Ich ärgere <b>sich</b> → ✓ Ich ärgere <b>mich</b>", "✗ Du musst <b>sich</b> entschuldigen → ✓ Du musst <b>dich</b> entschuldigen",
                 "✗ Wir haben <b>sich</b> verabredet → ✓ Wir haben <b>uns</b> verabredet", "✗ Setzt <b>sich</b>! (ihr) → ✓ Setzt <b>euch</b>!"])
    if lang == "de":
        return ("<p>Reflexive Verben haben ein Pronomen, das sich <b>mit der Person ändert</b>: ich → <b>mich</b>, du → <b>dich</b>, er/sie/es/Sie → <b>sich</b>, wir → <b>uns</b>, ihr → <b>euch</b>. "
                "Ob ein Verb reflexiv ist, steht im Wörterbuch: <b>sich</b> freuen, <b>sich</b> interessieren — aber warten (ohne sich). Das Pronomen steht direkt nach dem konjugierten Verb; steht das Subjekt-Pronomen nach dem Verb, direkt danach: Heute fühle ich <b>mich</b> gut.</p>" + TAB(["Person", "Pronomen", "Beispiel"]),
                ["Finde das Subjekt: ich, du, wir …", "Wähle das Pronomen: ich → mich, du → dich, wir → uns, ihr → euch, alle anderen → <b>sich</b>.",
                 "sich nur bei er/sie/es, sie (Plural) und Sie: Ich freue <b>mich</b>.", "Es steht direkt nach dem Verb (oder nach ich/du hinter dem Verb): Ich freue <b>mich</b> … · Freust du <b>dich</b>?"],
                [("Ich freue mich auf das Wochenende.", ""), ("Interessierst du dich für Fußball?", ""), ("Wir treffen uns um acht.", ""), ("Bitte setzen Sie sich!", "")],
                ["✗ Ich ärgere <b>sich</b> → ✓ Ich ärgere <b>mich</b>", "✗ Du musst <b>sich</b> entschuldigen → ✓ Du musst <b>dich</b> entschuldigen",
                 "✗ Wir haben <b>sich</b> verabredet → ✓ Wir haben <b>uns</b> verabredet", "✗ Setzt <b>sich</b>! (ihr) → ✓ Setzt <b>euch</b>!"])
    return ("<p>Reflexive verbs have a pronoun that <b>changes with the person</b>: ich → <b>mich</b>, du → <b>dich</b>, er/sie/es/Sie → <b>sich</b>, wir → <b>uns</b>, ihr → <b>euch</b>. "
            "The dictionary tells you if a verb is reflexive: <b>sich</b> freuen, <b>sich</b> interessieren — but warten (no sich). The pronoun comes right after the conjugated verb; if a subject pronoun follows the verb, it comes right after that: Heute fühle ich <b>mich</b> gut.</p>" + TAB(["Person", "Pronoun", "Example"]),
            ["Find the subject: ich, du, wir …", "Pick the pronoun: ich → mich, du → dich, wir → uns, ihr → euch, everyone else → <b>sich</b>.",
             "sich only for er/sie/es, sie (they) and Sie: Ich freue <b>mich</b>.", "Put it right after the verb (or after ich/du when they follow the verb): Ich freue <b>mich</b> … · Freust du <b>dich</b>?"],
            [("Ich freue mich auf das Wochenende.", "I'm looking forward to the weekend."), ("Interessierst du dich für Fußball?", "Are you interested in football?"),
             ("Wir treffen uns um acht.", "We're meeting at eight."), ("Bitte setzen Sie sich!", "Please sit down!")],
            ["✗ Ich ärgere <b>sich</b> → ✓ Ich ärgere <b>mich</b>", "✗ Du musst <b>sich</b> entschuldigen → ✓ Du musst <b>dich</b> entschuldigen",
             "✗ Wir haben <b>sich</b> verabredet → ✓ Wir haben <b>uns</b> verabredet", "✗ Setzt <b>sich</b>! (ihr) → ✓ Setzt <b>euch</b>!"])

RULE = rule(ELS, T, "Ich freue mich. · Wir streiten uns.", {l: B(l) for l in ("ru", "de", "en")})
