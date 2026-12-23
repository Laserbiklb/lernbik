# A1.11.2 für + Akkusativ
from _lib import rule, note, table

ELS = {
 "für den": note("Мужской род меняется: der → <b>für den</b>, ein → für <b>einen</b>, mein → für <b>meinen</b>.", "Maskulin ändert sich: der → <b>für den</b>, für einen, für meinen.", "Masculine changes: der → <b>für den</b>, für <b>einen</b>, für <b>meinen</b>."),
 "für die": note("die / das / множественное число не меняются: <b>für die</b> Mutter, für das Kind, für die Kinder.", "die / das / Plural bleiben: <b>für die</b> Mutter, für das Kind.", "die / das / plural stay the same: <b>für die</b> Mutter, für das Kind, für die Kinder."),
 "für mich": note("Местоимения в Akkusativ: <b>für mich</b>, für dich, für ihn, für sie, für uns, für euch, für Sie.", "Pronomen im Akkusativ: <b>für mich</b>, für dich, für ihn …", "Accusative pronouns: <b>für mich</b>, für dich, für ihn, für sie, für uns, für euch, für Sie."),
 "wen": note("Вопрос «для кого?» → Für <b>wen</b>? (не wem).", "Frage: Für <b>wen</b>? (nicht wem).", "Question \"for whom?\" → Für <b>wen</b>? (not wem)."),
}
T = """
P|für den|für + den|Ich koche für ___ Mann.|meinen|meinem;mein;meiner|Я готовлю для мужа.|I'm cooking for my husband.
P|für den|für + den|Die Blumen sind für ___ Lehrer.|den|dem;der;des|Цветы для учителя.|The flowers are for the teacher.
T|für den|für + einen|Ich suche ein Geschenk für ___ Freund. (ein)|einen||Я ищу подарок для друга.|I'm looking for a present for a friend.
E|für den|für + den|Der Brief ist für deinem Bruder.|deinem|deinen|Письмо для твоего брата.|The letter is for your brother.
P|für den|für + den|Wir kaufen einen Ball für ___ Sohn.|unseren|unserem;unser;unserer|Мы покупаем мяч для нашего сына.|We're buying a ball for our son.
O|für den|für + den|das Geschenk — der Opa|Das Geschenk ist für den Opa.||Подарок — дедушка. — Подарок для дедушки.|The present — Grandpa. — The present is for Grandpa.
T|für den|für + den|Ich brauche einen Termin für ___ Hund. (mein)|meinen||Мне нужна запись для моей собаки.|I need an appointment for my dog.
P|für den|für + den|Das Zimmer ist für ___ Gast.|den|dem;der;die|Комната для гостя.|The room is for the guest.
E|für den|für + den|Ist das Wasser für der Chef?|der|den|Вода для шефа?|Is the water for the boss?
T|für den|für + den|Wir sammeln Geld für ___ Kindergarten. (der)|den||Мы собираем деньги для детского сада.|We're collecting money for the nursery.
O|für den|für + einen|ein Tisch — ein Kunde — reservieren|Ich reserviere einen Tisch für einen Kunden.|Ich reserviere für einen Kunden einen Tisch.|Столик — клиент — зарезервировать. — Я резервирую столик для клиента.|A table — a customer — reserve. — I'm reserving a table for a customer.
P|für den|für + den|Ich habe ein Foto für ___ Vater.|deinen|deinem;dein;deiner|У меня есть фото для твоего папы.|I have a photo for your father.
P|für die|für + die|Das Geschenk ist für ___ Mutter.|meine|meiner;meinen;meinem|Подарок для моей мамы.|The present is for my mother.
P|für die|für + das|Ich kaufe Milch für ___ Baby.|das|dem;den;der|Я покупаю молоко для малыша.|I'm buying milk for the baby.
T|für die|für + die|Die Torte ist für ___ Party. (die)|die||Торт для вечеринки.|The cake is for the party.
E|für die|für + die|Ich kaufe Bücher für meiner Tochter.|meiner|meine|Я покупаю книги для дочери.|I'm buying books for my daughter.
P|für die|für + Plural|Die Süßigkeiten sind für ___ Kinder.|die|den;der;dem|Сладости для детей.|The sweets are for the children.
O|für die|für + die|ein Kuchen — die Oma — backen|Ich backe einen Kuchen für die Oma.|Ich backe für die Oma einen Kuchen.|Пирог — бабушка — испечь. — Я пеку пирог для бабушки.|A cake — Grandma — bake. — I'm baking a cake for Grandma.
T|für die|für + die|Wir planen den Urlaub für ___ Familie. (unser)|unsere||Мы планируем отпуск для нашей семьи.|We're planning the holiday for our family.
E|für die|für + das|Das Spielzeug ist für dem Kind.|dem|das|Игрушка для ребёнка.|The toy is for the child.
P|für die|für + die|Danke für ___ Einladung!|die|der;den;dem|Спасибо за приглашение!|Thanks for the invitation!
T|für die|für + Plural|Ich koche für ___ Gäste. (die)|die||Я готовлю для гостей.|I'm cooking for the guests.
O|für die|für + Plural|die Fahrkarten — die Kinder|Die Fahrkarten sind für die Kinder.||Билеты — дети. — Билеты для детей.|The tickets — the children. — The tickets are for the children.
P|für die|für + das|Hast du Zeit für ___ Spiel?|das|dem;den;der|У тебя есть время для игры?|Have you got time for the game?
P|für mich|für + mich|Ist das Paket für ___?|mich|mir;ich;mein|Посылка для меня?|Is the parcel for me?
P|für mich|für + dich|Ich habe ein Geschenk für ___.|dich|dir;du;dein|У меня есть подарок для тебя.|I have a present for you.
T|für mich|für + ihn|Tom hat Geburtstag. Ich kaufe etwas für ___. (er)|ihn||У Тома день рождения. Я покупаю что-то для него.|It's Tom's birthday. I'm buying something for him.
E|für mich|für + uns|Kochst du heute für wir?|wir|uns|Ты сегодня готовишь для нас?|Are you cooking for us today?
P|für mich|für + sie|Anna ist krank. Ich gehe für ___ einkaufen.|sie|ihr;ihm;ihn|Анна болеет. Я хожу за покупками для неё.|Anna is ill. I go shopping for her.
T|für mich|für + euch|Kinder, die Pizza ist für ___! (ihr)|euch||Дети, пицца для вас!|Kids, the pizza is for you!
O|für mich|für + Sie|ein Brief — Sie, Frau Lang|Hier ist ein Brief für Sie.||Письмо — вы, госпожа Ланг. — Вот письмо для вас.|A letter — you, Mrs Lang. — Here's a letter for you.
E|für mich|für + mich|Hast du heute Zeit für mir?|mir|mich|У тебя сегодня есть время для меня?|Do you have time for me today?
P|für mich|für + ihn|Der Kaffee ist für Herrn Braun. Der Kaffee ist für ___.|ihn|ihm;er;sein|Кофе для господина Брауна. Кофе для него.|The coffee is for Mr Braun. The coffee is for him.
T|für mich|für + uns|Unser Nachbar arbeitet für ___. (wir)|uns||Наш сосед работает на нас.|Our neighbour works for us.
P|für mich|für + Sie|Herr Doktor, das ist für ___.|Sie|Ihnen;Ihr;Ihre|Доктор, это для вас.|Doctor, this is for you.
O|für mich|für + mich|Tee — ich — bitte|Einen Tee für mich, bitte.|Für mich einen Tee, bitte.;Für mich bitte einen Tee.;Bitte einen Tee für mich.|Чай — я — пожалуйста. — Чай для меня, пожалуйста.|Tea — me — please. — A tea for me, please.
T|für mich|für + dich|Ich mache das nur für ___. (du)|dich||Я делаю это только для тебя.|I'm only doing this for you.
P|wen|Für wen?|Für ___ ist das Geschenk?|wen|wem;wer;wessen|Для кого подарок?|Who is the present for?
T|wen|Für wen?|Für ___ kochst du heute? — Für meine Freunde.|wen||Для кого ты сегодня готовишь? — Для друзей.|Who are you cooking for today? — For my friends.
E|wen|Für wen?|Für wem sind die Blumen?|wem|wen|Для кого цветы?|Who are the flowers for?
P|wen|Für wen?|___ wen arbeiten Sie?|Für|Mit;Bei;Zu|На кого вы работаете?|Who do you work for?
O|wen|Für wen?|die Karten — wer?|Für wen sind die Karten?||Билеты — кто? — Для кого билеты?|The tickets — who? — Who are the tickets for?
T|wen|Für wen?|Für ___ ist der Kuchen? — Für dich! (wer)|wen||Для кого пирог? — Для тебя!|Who's the cake for? — For you!
P|wen|Für wen?|Für wen ist der Brief? — Für ___ Chef.|den|dem;der;wen|Для кого письмо? — Для шефа.|Who's the letter for? — For the boss.
E|wen|Für wen?|Für wer ist der Tee?|wer|wen|Для кого чай?|Who is the tea for?
O|wen|Für wen?|kaufen — du — wer — die Schokolade?|Für wen kaufst du die Schokolade?||Покупать — ты — кто — шоколад? — Для кого ты покупаешь шоколад?|Buy — you — who — the chocolate? — Who are you buying the chocolate for?
P|wen|Für wen?|Für ___ ist der Platz reserviert?|wen|wem;wer;wessen|Для кого зарезервировано место?|Who is the seat reserved for?
T|wen|Für wen?|Für ___ machst du das? — Für meinen Sohn.|wen||Для кого ты это делаешь? — Для сына.|Who are you doing that for? — For my son.
P|für den|für + einen|Ich habe heute keine Zeit für ___ Kaffee.|einen|einem;ein;einer|У меня сегодня нет времени на кофе.|I don't have time for a coffee today.
P|für mich|für + euch|Die Plätze sind für ___, Anna und Ben.|euch|ihr;eure;euer|Места для вас, Анна и Бен.|The seats are for you, Anna and Ben.
"""
TAB = lambda h: table(["", "für + Akkusativ"], [["der", "<b>für den</b> Vater · für <b>einen</b> Freund · für <b>meinen</b> Sohn"], ["die / das / Plural", "<b>für die</b> Mutter · für das Kind · für die Kinder"], ["Pronomen", "<b>für mich</b> · dich · ihn · sie · es · uns · euch · sie / Sie"], ["Frage", "Für <b>wen</b>?"]])
def B(lang):
    if lang == "ru":
        return ("<p>После <b>für</b> (для, за) всегда <b>Akkusativ</b>. Меняется только мужской род: der → <b>den</b>, ein → <b>einen</b>, mein → <b>meinen</b>. "
                "Местоимения: mich, dich, ihn, sie, uns, euch, Sie. Вопрос — Für <b>wen</b>?</p>" + TAB(None),
                ["für → Akkusativ, всегда.", "Мужской род: <b>für den / einen / meinen</b>.", "die, das, множественное число — без изменений.", "Для меня = <b>für mich</b> (не für mir)."],
                [("Das Geschenk ist für meinen Vater.", "Подарок для моего папы."), ("Ich koche für die Kinder.", "Я готовлю для детей."), ("Ist das für mich?", "Это для меня?"), ("Für wen ist der Kuchen?", "Для кого пирог?")],
                ["✗ für <b>deinem</b> Bruder → ✓ für <b>deinen</b> Bruder", "✗ für <b>mir</b> → ✓ für <b>mich</b>", "✗ für <b>dem</b> Kind → ✓ für <b>das</b> Kind", "✗ Für <b>wem</b>? → ✓ Für <b>wen</b>?"])
    if lang == "de":
        return ("<p>Nach <b>für</b> steht immer der <b>Akkusativ</b>. Nur maskulin ändert sich: der → <b>den</b>, ein → einen, mein → meinen. "
                "Pronomen: mich, dich, ihn, sie, uns, euch, Sie. Frage: Für <b>wen</b>?</p>" + TAB(None),
                ["für → Akkusativ.", "Maskulin: <b>für den / einen / meinen</b>.", "die, das, Plural bleiben.", "<b>für mich</b>, nicht für mir."],
                [("Das Geschenk ist für meinen Vater.", ""), ("Ich koche für die Kinder.", ""), ("Ist das für mich?", ""), ("Für wen ist der Kuchen?", "")],
                ["✗ für <b>deinem</b> Bruder → ✓ für <b>deinen</b> Bruder", "✗ für <b>mir</b> → ✓ für <b>mich</b>", "✗ für <b>dem</b> Kind → ✓ für <b>das</b> Kind", "✗ Für <b>wem</b>? → ✓ Für <b>wen</b>?"])
    return ("<p><b>für</b> (for) is always followed by the <b>accusative</b>. Only the masculine changes: der → <b>den</b>, ein → <b>einen</b>, mein → <b>meinen</b>. "
            "Pronouns: mich, dich, ihn, sie, uns, euch, Sie. The question is Für <b>wen</b>?</p>" + TAB(None),
            ["für → accusative, always.", "Masculine: <b>für den / einen / meinen</b>.", "die, das, plural — no change.", "For me = <b>für mich</b> (not für mir)."],
            [("Das Geschenk ist für meinen Vater.", "The present is for my father."), ("Ich koche für die Kinder.", "I'm cooking for the children."), ("Ist das für mich?", "Is that for me?"), ("Für wen ist der Kuchen?", "Who is the cake for?")],
            ["✗ für <b>deinem</b> Bruder → ✓ für <b>deinen</b> Bruder", "✗ für <b>mir</b> → ✓ für <b>mich</b>", "✗ für <b>dem</b> Kind → ✓ für <b>das</b> Kind", "✗ Für <b>wem</b>? → ✓ Für <b>wen</b>?"])

RULE = rule(ELS, T, "für meinen Sohn · für dich", {l: B(l) for l in ("ru", "de", "en")})
