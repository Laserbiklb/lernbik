# A1.7.2 Präpositionen mit Dativ: aus, bei, mit, nach, von, zu
from _lib import rule, note, table

ELS = {
 "zum": note("<b>zu</b> (к кому/куда): zu + dem = <b>zum</b>, zu + der = <b>zur</b>: zum Arzt, zur Arbeit.", "<b>zu</b>: zu dem = <b>zum</b>, zu der = <b>zur</b>.", "<b>zu</b> (to a person/place): zu + dem = <b>zum</b>, zu + der = <b>zur</b>: zum Arzt, zur Arbeit."),
 "beim": note("<b>bei</b> (у кого, на месте): bei + dem = <b>beim</b>: beim Arzt, bei der Arbeit, bei meiner Oma.", "<b>bei</b>: bei dem = <b>beim</b>, bei der …", "<b>bei</b> (at someone's / at a place): bei + dem = <b>beim</b>: beim Arzt, bei der Arbeit, bei meiner Oma."),
 "vom": note("<b>von</b> (от кого, откуда): von + dem = <b>vom</b>: vom Büro, von der Arbeit, von meinem Bruder.", "<b>von</b>: von dem = <b>vom</b>.", "<b>von</b> (from a person/place): von + dem = <b>vom</b>: vom Büro, von der Arbeit, von meinem Bruder."),
 "aus": note("<b>aus</b> — из (страны, здания): aus der Ukraine, aus dem Haus. <b>nach</b> — в город/страну без артикля и домой: nach Berlin, nach Hause.", "<b>aus</b>: aus der Türkei, aus dem Haus. <b>nach</b>: nach Berlin, nach Hause.", "<b>aus</b> — out of / from (a country, a building): aus der Ukraine, aus dem Haus. <b>nach</b> — to a city/country without an article, and home: nach Berlin, nach Hause."),
}
T = """
P|zum|zu + dem|Ich gehe ___ Arzt.|zum|zur;zu den;zu der|Я иду к врачу.|I'm going to the doctor.
P|zum|zu + der|Wir fahren ___ Arbeit.|zur|zum;zu die;zu den|Мы едем на работу.|We're going to work.
T|zum|zu + dem|Wie komme ich ___ Bahnhof? (zu + der Bahnhof)|zum||Как мне пройти к вокзалу?|How do I get to the station?
E|zum|zu + der|Die Kinder gehen zum Schule.|zum|zur|Дети идут в школу.|The children are going to school.
P|zum|zu + dem|Kommst du heute ___ Training?|zum|zur;zu das;zu den|Ты придёшь сегодня на тренировку?|Are you coming to training today?
T|zum|zu + der|Ich bringe das Paket ___ Post. (zu + die Post)|zur||Я несу посылку на почту.|I'm taking the parcel to the post office.
O|zum|zu + dem|Supermarkt — ich — gehen|Ich gehe zum Supermarkt.||Супермаркет — я — идти. — Я иду в супермаркет.|Supermarket — I — go. — I'm going to the supermarket.
E|zum|zu + dem|Ich fahre morgen zur Flughafen.|zur|zum|Я завтра еду в аэропорт.|I'm going to the airport tomorrow.
P|zum|zu + der|Wir gehen heute ___ Party von Lisa.|zur|zum;zu die;zu dem|Мы сегодня идём на вечеринку к Лизе.|We're going to Lisa's party today.
T|zum|zu + dem|Ich muss ___ Zahnarzt. (zu + der Zahnarzt)|zum||Мне нужно к зубному.|I have to go to the dentist.
P|zum|zu + Person|Ich gehe heute zu ___ Oma.|meiner|meine;meinem;meinen|Я сегодня иду к бабушке.|I'm going to my grandma's today.
O|zum|zu + der|die Apotheke — wir — gehen|Wir gehen zur Apotheke.||Аптека — мы — идти. — Мы идём в аптеку.|The chemist's — we — go. — We're going to the chemist's.
P|zum|zu + dem|Ist das der Weg ___ Rathaus?|zum|zur;zu das;zu den|Это дорога к ратуше?|Is this the way to the town hall?
P|beim|bei + dem|Ich bin ___ Arzt.|beim|bei der;bei den;bei das|Я у врача.|I'm at the doctor's.
P|beim|bei + der|Er arbeitet ___ Post.|bei der|beim;bei die;bei den|Он работает на почте.|He works at the post office.
T|beim|bei + dem|Ich warte ___ Bäcker. (bei + der Bäcker)|beim||Я жду у пекаря.|I'm waiting at the baker's.
E|beim|bei + Person|Ich wohne bei meinen Tante.|meinen|meiner|Я живу у тёти.|I'm living at my aunt's.
P|beim|bei + Person|Wir essen heute ___ Eltern.|bei meinen|bei meine;zu meinen;beim|Мы сегодня едим у родителей.|We're eating at my parents' today.
T|beim|bei + dem|Er ist noch ___ Friseur. (bei + der Friseur)|beim||Он ещё у парикмахера.|He's still at the hairdresser's.
O|beim|bei + der|die Bank — sie — arbeiten|Sie arbeitet bei der Bank.||Банк — она — работать. — Она работает в банке.|The bank — she — work. — She works at the bank.
E|beim|bei + dem|Ich war gestern bei den Arzt.|den|dem|Вчера я был у врача.|I was at the doctor's yesterday.
P|beim|bei + dem|Was machst du ___ Frühstück? — Ich lese.|beim|bei der;bei den;bei das|Что ты делаешь за завтраком? — Читаю.|What do you do at breakfast? — I read.
T|beim|bei + Person|Ich übernachte heute ___ Freundin. (bei + meine)|bei meiner||Я сегодня ночую у подруги.|I'm staying the night at my friend's.
O|beim|bei + dem|der Zahnarzt — ich — einen Termin haben|Ich habe einen Termin beim Zahnarzt.||Зубной врач — я — запись иметь. — У меня запись к зубному.|The dentist — I — have an appointment. — I have an appointment at the dentist's.
P|beim|bei + Firma|Mein Mann arbeitet ___ Siemens.|bei|beim;zu;bei der|Мой муж работает в Siemens.|My husband works at Siemens.
P|vom|von + dem|Ich komme gerade ___ Arzt.|vom|von der;von den;aus dem|Я только что от врача.|I've just come from the doctor's.
P|vom|von + der|Sie kommt um fünf ___ Arbeit.|von der|vom;von die;aus der|Она приходит с работы в пять.|She gets home from work at five.
T|vom|von + dem|Das Geschenk ist ___ Chef. (von + der Chef)|vom||Подарок от шефа.|The present is from the boss.
E|vom|von + Person|Der Brief ist von meine Schwester.|meine|meiner|Письмо от моей сестры.|The letter is from my sister.
P|vom|von + dem|Ich hole die Kinder ___ Kindergarten ab.|vom|von der;von den;aus der|Я забираю детей из детского сада.|I pick the children up from nursery.
T|vom|von + der|Wann kommst du ___ Schule? (von + die Schule)|von der||Когда ты придёшь из школы?|When are you coming home from school?
O|vom|von + dem|der Bahnhof — der Bus — kommen|Der Bus kommt vom Bahnhof.||Вокзал — автобус — идти. — Автобус идёт от вокзала.|The station — the bus — come. — The bus is coming from the station.
E|vom|von + dem|Ich komme gerade von das Training.|das|dem|Я только что с тренировки.|I've just come from training.
P|vom|von + Person|Ist die Mail ___ Lehrerin?|von der|vom;von die;aus der|Это письмо от учительницы?|Is the email from the teacher?
T|vom|von + dem|Ich habe das ___ Nachbarn gehört. (von + der Nachbar)|vom||Я слышал это от соседа.|I heard it from the neighbour.
O|vom|von + der|die Party — wir — spät — kommen|Wir kommen spät von der Party.||Вечеринка — мы — поздно — приходить. — Мы поздно возвращаемся с вечеринки.|The party — we — late — come. — We're coming back late from the party.
P|vom|von + Firma|Das Paket ist ___ Amazon.|von|vom;aus dem;zum|Посылка от Amazon.|The parcel is from Amazon.
P|aus|aus + Land|Ich komme ___ Ukraine.|aus der|aus;von der;nach der|Я из Украины.|I'm from Ukraine.
P|aus|aus + Land|Er kommt ___ Polen.|aus|aus dem;von;nach|Он из Польши.|He's from Poland.
T|aus|aus + dem|Sie kommt gerade ___ Haus. (aus + das Haus)|aus dem||Она как раз выходит из дома.|She's just coming out of the house.
E|aus|aus + Land|Meine Kollegin kommt von der Türkei.|von|aus|Моя коллега из Турции.|My colleague is from Turkey.
P|aus|nach + Stadt|Wir fahren morgen ___ Hamburg.|nach|zu;in der;zum|Завтра мы едем в Гамбург.|We're going to Hamburg tomorrow.
T|aus|nach Hause|Ich gehe jetzt ___ Hause.|nach||Я сейчас иду домой.|I'm going home now.
O|aus|nach + Land|Spanien — wir — im Sommer — fliegen|Wir fliegen im Sommer nach Spanien.|Im Sommer fliegen wir nach Spanien.|Испания — мы — летом — лететь. — Летом мы летим в Испанию.|Spain — we — in summer — fly. — We're flying to Spain in the summer.
E|aus|nach Hause|Wann kommst du zu Hause?|zu|nach|Когда ты придёшь домой?|When are you coming home?
P|aus|aus + dem|Trinkst du ___ Flasche?|aus der|aus die;von der;mit der|Ты пьёшь из бутылки?|Are you drinking out of the bottle?
T|aus|aus + Land|Woher kommst du? — ___ dem Iran.|Aus||Откуда ты? — Из Ирана.|Where are you from? — Iran.
O|aus|aus + Land|Syrien — mein Nachbar — kommen|Mein Nachbar kommt aus Syrien.||Сирия — мой сосед — быть родом. — Мой сосед из Сирии.|Syria — my neighbour — come. — My neighbour is from Syria.
P|aus|nach + Stadt|Fährt der Zug ___ Lüneburg?|nach|zu;in;zum|Этот поезд идёт в Люнебург?|Does this train go to Lüneburg?
P|aus|aus + dem|Er nimmt das Handy ___ Tasche.|aus der|aus die;von die;zur|Он достаёт телефон из сумки.|He takes the phone out of the bag.
T|aus|nach Hause|Nach der Arbeit fahre ich ___ Hause.|nach||После работы я еду домой.|After work I go home.
"""
TAB = lambda h: table(h[:2], [["zu", "<b>zum</b> Arzt (zu + dem) · <b>zur</b> Arbeit (zu + der) · zu meiner Oma"], ["bei", "<b>beim</b> Arzt (bei + dem) · bei der Post · bei meinen Eltern"], ["von", "<b>vom</b> Chef (von + dem) · von der Arbeit"], ["aus / nach", "<b>aus</b> der Ukraine · aus Polen · <b>nach</b> Berlin · nach Hause"], ["mit", "mit dem Bus · mit der Kollegin"]])
def B(lang):
    t = {"ru": ["Предлог", "Пример"], "de": ["Präposition", "Beispiel"], "en": ["Preposition", "Example"]}[lang]
    if lang == "ru":
        return ("<p>После <b>aus, bei, mit, nach, von, zu</b> всегда <b>Dativ</b> (dem / der / den …n). Часто сливаются: zu dem = <b>zum</b>, zu der = <b>zur</b>, bei dem = <b>beim</b>, von dem = <b>vom</b>.</p>" + TAB(t) +
                "<p>Куда? к человеку/в учреждение → <b>zu</b> · Где? у человека/на работе → <b>bei</b> · Откуда? от человека/с места → <b>von</b> · из страны/здания → <b>aus</b> · в город/страну, домой → <b>nach</b></p>",
                ["К врачу → <b>zum</b> Arzt, на работу → <b>zur</b> Arbeit.", "У врача → <b>beim</b> Arzt. От врача → <b>vom</b> Arzt.", "Из страны → <b>aus</b>: aus Polen, aus der Ukraine.", "В город и домой → <b>nach</b>: nach Hamburg, nach Hause. Дома = zu Hause."],
                [("Ich gehe zum Arzt.", "Я иду к врачу."), ("Er arbeitet bei der Post.", "Он работает на почте."), ("Ich komme vom Büro.", "Я иду из офиса."), ("Ich komme aus der Ukraine.", "Я из Украины.")],
                ["✗ <b>zum</b> Schule → ✓ <b>zur</b> Schule (die)", "✗ bei <b>meinen</b> Tante → ✓ bei <b>meiner</b> Tante", "✗ <b>von</b> der Türkei (родом) → ✓ <b>aus</b> der Türkei", "✗ <b>zu</b> Hause gehen (идти домой) → ✓ <b>nach</b> Hause gehen"])
    if lang == "de":
        return ("<p>Nach <b>aus, bei, mit, nach, von, zu</b> steht immer der <b>Dativ</b>. Kurzformen: <b>zum</b>, <b>zur</b>, <b>beim</b>, <b>vom</b>.</p>" + TAB(t) +
                "<p>Wohin? zu Personen/Orten → <b>zu</b> · Wo? → <b>bei</b> · Woher? → <b>von</b> · Land/Gebäude → <b>aus</b> · Stadt/Land, nach Hause → <b>nach</b></p>",
                ["<b>zum</b> Arzt, <b>zur</b> Arbeit.", "<b>beim</b> Arzt, <b>vom</b> Arzt.", "<b>aus</b> Polen, aus der Ukraine.", "<b>nach</b> Hamburg, nach Hause (aber: zu Hause sein)."],
                [("Ich gehe zum Arzt.", ""), ("Er arbeitet bei der Post.", ""), ("Ich komme vom Büro.", ""), ("Ich komme aus der Ukraine.", "")],
                ["✗ <b>zum</b> Schule → ✓ <b>zur</b> Schule", "✗ bei <b>meinen</b> Tante → ✓ bei <b>meiner</b> Tante", "✗ <b>von</b> der Türkei → ✓ <b>aus</b> der Türkei", "✗ <b>zu</b> Hause gehen → ✓ <b>nach</b> Hause gehen"])
    return ("<p><b>aus, bei, mit, nach, von, zu</b> are always followed by the <b>dative</b> (dem / der / den …n). They often merge: zu dem = <b>zum</b>, zu der = <b>zur</b>, bei dem = <b>beim</b>, von dem = <b>vom</b>.</p>" + TAB(t) +
            "<p>Where to? a person/an institution → <b>zu</b> · Where? at someone's/at work → <b>bei</b> · Where from? a person/a place → <b>von</b> · out of a country/building → <b>aus</b> · to a city/country, home → <b>nach</b></p>",
            ["To the doctor → <b>zum</b> Arzt, to work → <b>zur</b> Arbeit.", "At the doctor's → <b>beim</b> Arzt. From the doctor's → <b>vom</b> Arzt.", "From a country → <b>aus</b>: aus Polen, aus der Ukraine.", "To a city and home → <b>nach</b>: nach Hamburg, nach Hause. At home = zu Hause."],
            [("Ich gehe zum Arzt.", "I'm going to the doctor."), ("Er arbeitet bei der Post.", "He works at the post office."), ("Ich komme vom Büro.", "I'm coming from the office."), ("Ich komme aus der Ukraine.", "I'm from Ukraine.")],
            ["✗ <b>zum</b> Schule → ✓ <b>zur</b> Schule (die)", "✗ bei <b>meinen</b> Tante → ✓ bei <b>meiner</b> Tante", "✗ <b>von</b> der Türkei (origin) → ✓ <b>aus</b> der Türkei", "✗ <b>zu</b> Hause gehen (go home) → ✓ <b>nach</b> Hause gehen"])

RULE = rule(ELS, T, "zum Arzt · beim Chef · vom Büro", {l: B(l) for l in ("ru", "de", "en")})
