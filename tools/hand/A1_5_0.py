# A1.5.0 Trennbare Verben
from _lib import rule, note, table

ELS = {
 "auf": note("В утверждении приставка уходит в <b>конец</b>: aufstehen → Ich stehe um 7 <b>auf</b>.", "Im Aussagesatz: Präfix ans Ende: Ich stehe um 7 <b>auf</b>.", "In a statement the prefix goes to the <b>end</b>: aufstehen → Ich stehe um 7 <b>auf</b>."),
 "Fragen": note("В вопросах тоже: глагол впереди, приставка в конце: Rufst du mich <b>an</b>? Wann kommst du <b>an</b>? (Fragen)", "Fragen: Präfix am Ende: Rufst du mich <b>an</b>?", "Questions (Fragen) too: verb first, prefix at the end: Rufst du mich <b>an</b>? Wann kommst du <b>an</b>?"),
 "zusammen": note("С модальным глаголом — инфинитив в конце <b>слитно</b>: Ich muss früh <b>aufstehen</b>. (zusammen)", "Mit Modalverb: Infinitiv am Ende <b>zusammen</b>: Ich muss früh aufstehen.", "With a modal verb the infinitive goes to the end as <b>one word</b> (zusammen): Ich muss früh <b>aufstehen</b>."),
 "Präfixe": note("Частые <b>Präfixe</b>: an-, auf-, aus-, ein-, mit-, zu-, fern-, ab-, vor-. Приставка меняет смысл: einkaufen ≠ verkaufen.", "Häufige <b>Präfixe</b>: an-, auf-, aus-, ein-, mit-, zu-, fern-, ab-, vor-.", "Common prefixes (<b>Präfixe</b>): an-, auf-, aus-, ein-, mit-, zu-, fern-, ab-, vor-. The prefix changes the meaning."),
}
T = """
P|auf|aufstehen|Ich stehe jeden Tag um sieben ___.|auf|ab;aus;ein|Я встаю каждый день в семь.|I get up at seven every day.
P|auf|einkaufen|Wir kaufen am Samstag ___.|ein|an;auf;mit|Мы делаем покупки в субботу.|We go shopping on Saturday.
T|auf|anrufen|Ich rufe dich morgen ___. (anrufen)|an||Я позвоню тебе завтра.|I'll call you tomorrow.
E|auf|aufstehen|Ich stehe um sechs aus.|aus|auf|Я встаю в шесть.|I get up at six.
O|auf|fernsehen|abends — er — fernsehen|Er sieht abends fern.|Abends sieht er fern.|Вечером — он — смотреть ТВ. — Вечером он смотрит телевизор.|In the evening — he — watch TV. — He watches TV in the evening.
P|auf|aufräumen|Lena ___ ihr Zimmer auf.|räumt|aufräumt;räumen;aufräumen|Лена убирает свою комнату.|Lena tidies her room.
T|auf|mitkommen|Ich komme gern ___. (mitkommen)|mit||Я с удовольствием пойду с вами.|I'd love to come along.
O|auf|einkaufen|im Supermarkt — wir — einkaufen|Wir kaufen im Supermarkt ein.|Im Supermarkt kaufen wir ein.|В супермаркете — мы — делать покупки. — Мы делаем покупки в супермаркете.|At the supermarket — we — shop. — We do our shopping at the supermarket.
E|auf|anfangen|Der Kurs fängt um neun auf.|auf|an|Курс начинается в девять.|The course starts at nine.
P|auf|abfahren|Der Zug fährt um 8:15 ___.|ab|mit;auf;zu|Поезд отправляется в 8:15.|The train leaves at 8:15.
T|auf|zumachen|Mach bitte die Tür ___. (zumachen)|zu||Закрой, пожалуйста, дверь.|Please close the door.
O|auf|aufstehen|am Sonntag — ich — spät — aufstehen|Am Sonntag stehe ich spät auf.|Ich stehe am Sonntag spät auf.|В воскресенье — я — поздно — вставать. — В воскресенье я встаю поздно.|On Sunday — I — late — get up. — On Sundays I get up late.
P|auf|ankommen|Der Bus ___ um zehn an.|kommt|ankommt;kommen;ankommen|Автобус прибывает в десять.|The bus arrives at ten.
P|Fragen|anrufen|Rufst du mich heute ___?|an|auf;mit;ein|Ты позвонишь мне сегодня?|Will you call me today?
P|Fragen|ankommen|Wann ___ der Zug an?|kommt|ankommt;kommen;ankommen|Когда прибывает поезд?|When does the train arrive?
T|Fragen|mitkommen|Kommst du ___? (mitkommen)|mit||Ты идёшь с нами?|Are you coming along?
E|Fragen|aufstehen|Wann stehst du morgen ab?|ab|auf|Когда ты завтра встаёшь?|When are you getting up tomorrow?
O|Fragen|einkaufen|Frage: du — heute — einkaufen|Kaufst du heute ein?||Вопрос: ты — сегодня — делать покупки. — Ты сегодня идёшь за покупками?|Question: you — today — shop. — Are you going shopping today?
P|Fragen|fernsehen|Siehst du oft ___?|fern|an;aus;ein|Ты часто смотришь телевизор?|Do you often watch TV?
T|Fragen|anfangen|Wann ___ der Film an? (anfangen)|fängt||Когда начинается фильм?|When does the film start?
O|Fragen|aufräumen|Frage: ihr — die Küche — aufräumen|Räumt ihr die Küche auf?||Вопрос: вы — кухню — убирать. — Вы убираете кухню?|Question: you (all) — the kitchen — tidy. — Are you tidying the kitchen?
E|Fragen|abholen|Holst du mich vom Bahnhof an?|an|ab|Ты заберёшь меня с вокзала?|Will you pick me up from the station?
P|Fragen|aufhören|Wann ___ der Kurs auf?|hört|aufhört;hören;aufhören|Когда заканчивается курс?|When does the course finish?
T|Fragen|einladen|Lädst du Anna auch ___? (einladen)|ein||Ты Анну тоже пригласишь?|Are you inviting Anna too?
O|Fragen|ausgehen|Frage: wir — heute Abend — ausgehen|Gehen wir heute Abend aus?||Вопрос: мы — сегодня вечером — выходить. — Пойдём сегодня вечером куда-нибудь?|Question: we — this evening — go out. — Shall we go out this evening?
P|zusammen|Modalverb + Infinitiv|Ich muss morgen früh ___.|aufstehen|stehe auf;aufstehe;steht auf|Мне завтра надо рано вставать.|I have to get up early tomorrow.
P|zusammen|Modalverb + Infinitiv|Kannst du mich heute ___?|anrufen|rufst an;anrufst;an rufen|Ты можешь мне сегодня позвонить?|Can you call me today?
T|zusammen|Modalverb + Infinitiv|Wir müssen heute noch ___. (einkaufen)|einkaufen||Нам сегодня ещё нужно сходить за покупками.|We still have to go shopping today.
E|zusammen|Modalverb + Infinitiv|Du musst dein Zimmer aufräumst.|aufräumst|aufräumen|Тебе нужно убрать комнату.|You have to tidy your room.
O|zusammen|Modalverb + Infinitiv|möchten — ich — heute — fernsehen|Ich möchte heute fernsehen.|Heute möchte ich fernsehen.|Хотеть — я — сегодня — смотреть ТВ. — Я хочу сегодня посмотреть телевизор.|Would like — I — today — watch TV. — I'd like to watch TV today.
P|zusammen|Modalverb + Infinitiv|Willst du ___?|mitkommen|kommst mit;mitkommst;kommen mit|Хочешь пойти с нами?|Do you want to come along?
T|zusammen|Modalverb + Infinitiv|Du darfst heute lange ___. (aufbleiben)|aufbleiben||Тебе сегодня можно долго не ложиться.|You can stay up late today.
O|zusammen|Modalverb + Infinitiv|müssen — er — die Kinder — abholen|Er muss die Kinder abholen.||Надо — он — детей — забрать. — Ему нужно забрать детей.|Must — he — the children — pick up. — He has to pick up the children.
E|zusammen|Modalverb + Infinitiv|Ich kann dich morgen anrufe.|anrufe|anrufen|Я могу позвонить тебе завтра.|I can call you tomorrow.
P|zusammen|Modalverb + Infinitiv|Wann sollen wir ___?|anfangen|fangen an;anfangen wir;fangt an|Когда нам начинать?|When should we start?
T|zusammen|Modalverb + Infinitiv|Ich möchte dich zur Party ___. (einladen)|einladen||Я хочу пригласить тебя на вечеринку.|I'd like to invite you to the party.
O|zusammen|Modalverb + Infinitiv|können — wir — jetzt — anfangen|Wir können jetzt anfangen.|Jetzt können wir anfangen.|Можем — мы — сейчас — начать. — Мы можем начинать.|Can — we — now — start. — We can start now.
P|zusammen|Modalverb + Infinitiv|Du sollst das Licht ___.|ausmachen|machst aus;ausmachst;macht aus|Тебе нужно выключить свет.|You're supposed to turn off the light.
P|Präfixe|an-|Ich ___ meine Mutter jeden Sonntag an.|rufe|kaufe;stehe;komme|Я звоню маме каждое воскресенье.|I call my mother every Sunday.
P|Präfixe|ein-|Ich kaufe im Supermarkt ___.|ein|an;auf;mit|Я покупаю продукты в супермаркете.|I do my shopping at the supermarket.
T|Präfixe|aus-|Mach bitte den Computer ___. (ausmachen)|aus||Выключи, пожалуйста, компьютер.|Please turn off the computer.
E|Präfixe|ab-|Ich hole dich um fünf an.|an|ab|Я заберу тебя в пять.|I'll pick you up at five.
P|Präfixe|zu-|Hör bitte ___! Das ist wichtig.|zu|an;ab;ein|Послушай, пожалуйста! Это важно.|Listen, please! It's important.
O|Präfixe|vor-|der Lehrer — sich — vorstellen|Der Lehrer stellt sich vor.||Учитель — представляться. — Учитель представляется.|The teacher — introduce himself. — The teacher introduces himself.
T|Präfixe|an-|Mach bitte das Licht ___. (anmachen)|an||Включи, пожалуйста, свет.|Please turn on the light.
E|Präfixe|ein-|Ich lade dich zu meinem Geburtstag aus.|aus|ein|Я приглашаю тебя на свой день рождения.|I'm inviting you to my birthday.
P|Präfixe|fern-|Abends sehen wir ___.|fern|an;auf;aus|Вечером мы смотрим телевизор.|We watch TV in the evening.
O|Präfixe|mit-|ich — einen Kuchen — mitbringen|Ich bringe einen Kuchen mit.||Я — пирог — принести с собой. — Я принесу пирог.|I — a cake — bring along. — I'll bring a cake.
P|Präfixe|auf-|Der Film hört um elf ___.|auf|an;ab;mit|Фильм заканчивается в одиннадцать.|The film ends at eleven.
T|Präfixe|ab-|Der Bus fährt in fünf Minuten ___. (abfahren)|ab||Автобус отправляется через пять минут.|The bus leaves in five minutes.
P|Präfixe|aus-|Am Samstag gehen wir ___.|aus|ab;zu;vor|В субботу мы идём развлекаться.|We're going out on Saturday.
"""
TAB = lambda h: table(h[:2], [["Aussage", "aufstehen → Ich <b>stehe</b> um 7 <b>auf</b>."], ["Fragen", "<b>Rufst</b> du mich <b>an</b>?"], ["Modalverb", "Ich muss früh <b>aufstehen</b>. (zusammen)"], ["Präfixe", "an- · auf- · aus- · ein- · mit- · zu- · fern- · ab- · vor-"]])
def B(lang):
    t = {"ru": ["Где", "Пример"], "de": ["Wo", "Beispiel"], "en": ["Where", "Example"]}[lang]
    if lang == "ru":
        return ("<p>У отделяемых глаголов есть ударная приставка (an-, auf-, ein-, mit-, fern- …). В предложении глагол стоит на своём месте, а приставка уходит в самый <b>конец</b>: aufstehen → Ich <b>stehe</b> um 7 <b>auf</b>. "
                "В вопросах так же. С модальным глаголом (können, müssen …) инфинитив в конце пишется <b>слитно</b>: Ich muss früh aufstehen.</p>" + TAB(t),
                ["Глагол на 2-м месте, приставка — в конце.", "Вопрос: <b>Rufst</b> du mich <b>an</b>?", "С модальным — целиком в конце: … <b>anrufen</b>.", "Приставка меняет смысл: an = включить, aus = выключить, ein = в, ab = от."],
                [("Ich stehe um 7 auf.", "Я встаю в 7."), ("Wir kaufen am Samstag ein.", "Мы делаем покупки в субботу."), ("Rufst du mich an?", "Ты мне позвонишь?"), ("Ich muss früh aufstehen.", "Мне надо рано вставать.")],
                ["✗ Ich <b>aufstehe</b> um sechs → ✓ Ich <b>stehe</b> um sechs <b>auf</b>", "✗ Der Kurs <b>anfängt</b> → ✓ Der Kurs <b>fängt</b> … <b>an</b>", "✗ Ich kann dich <b>rufen an</b> → ✓ … <b>anrufen</b>", "✗ Ich hole dich <b>an</b> → ✓ Ich hole dich <b>ab</b>"])
    if lang == "de":
        return ("<p>Trennbare Verben: Das Präfix geht ans <b>Ende</b>: Ich stehe um 7 auf. Auch in Fragen. Mit Modalverb steht der Infinitiv am Ende <b>zusammen</b>: Ich muss früh aufstehen.</p>" + TAB(t),
                ["Verb auf Position 2, Präfix am Ende.", "Fragen: <b>Rufst</b> du mich <b>an</b>?", "Modalverb → Infinitiv zusammen am Ende.", "Präfixe ändern die Bedeutung."],
                [("Ich stehe um 7 auf.", ""), ("Wir kaufen am Samstag ein.", ""), ("Rufst du mich an?", ""), ("Ich muss früh aufstehen.", "")],
                ["✗ Ich <b>aufstehe</b> um sechs → ✓ Ich <b>stehe</b> um sechs <b>auf</b>", "✗ Der Kurs <b>anfängt</b> → ✓ Der Kurs <b>fängt</b> … <b>an</b>", "✗ Ich kann dich <b>rufen an</b> → ✓ … <b>anrufen</b>", "✗ Ich hole dich <b>an</b> → ✓ Ich hole dich <b>ab</b>"])
    return ("<p>Separable verbs have a stressed prefix (an-, auf-, ein-, mit-, fern- …). In a sentence the verb stays in its usual place and the prefix goes to the very <b>end</b>: aufstehen → Ich <b>stehe</b> um 7 <b>auf</b>. "
            "Questions work the same way. With a modal verb (können, müssen …) the infinitive at the end is written as <b>one word</b>: Ich muss früh aufstehen.</p>" + TAB(t),
            ["Verb in position 2, prefix at the end.", "Question: <b>Rufst</b> du mich <b>an</b>?", "With a modal — the whole verb at the end: … <b>anrufen</b>.", "The prefix changes the meaning: an = on, aus = off, ein = in, ab = away."],
            [("Ich stehe um 7 auf.", "I get up at 7."), ("Wir kaufen am Samstag ein.", "We go shopping on Saturday."), ("Rufst du mich an?", "Will you call me?"), ("Ich muss früh aufstehen.", "I have to get up early.")],
            ["✗ Ich <b>aufstehe</b> um sechs → ✓ Ich <b>stehe</b> um sechs <b>auf</b>", "✗ Der Kurs <b>anfängt</b> → ✓ Der Kurs <b>fängt</b> … <b>an</b>", "✗ Ich kann dich <b>rufen an</b> → ✓ … <b>anrufen</b>", "✗ Ich hole dich <b>an</b> → ✓ Ich hole dich <b>ab</b>"])

RULE = rule(ELS, T, "aufstehen → Ich stehe um 7 auf.", {l: B(l) for l in ("ru", "de", "en")})
