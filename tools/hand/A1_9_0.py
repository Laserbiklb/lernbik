# A1.9.0 mit + Dativ: Verkehrsmittel
from _lib import rule, note, table

ELS = {
 "mit dem": note("der / das → <b>mit dem</b>: mit dem Bus, mit dem Auto, mit dem Fahrrad.", "der / das → <b>mit dem</b>: mit dem Bus, mit dem Auto.", "der / das → <b>mit dem</b>: mit dem Bus, mit dem Auto, mit dem Fahrrad."),
 "mit der": note("die → <b>mit der</b>: mit der U-Bahn, mit der S-Bahn, mit der Straßenbahn.", "die → <b>mit der</b>: mit der U-Bahn, mit der Straßenbahn.", "die → <b>mit der</b>: mit der U-Bahn, mit der S-Bahn, mit der Straßenbahn."),
 "zu Fuß": note("Пешком = <b>zu Fuß</b> (без mit!): Ich gehe zu Fuß.", "Ohne Verkehrsmittel → <b>zu Fuß</b>: Ich gehe zu Fuß.", "On foot = <b>zu Fuß</b> (no mit!): Ich gehe zu Fuß."),
 "Wie": note("Вопрос: <b>Wie</b> kommst du …? / Womit fährst du …? Ответ: mit dem … / mit der … / zu Fuß.", "Frage: <b>Wie</b> kommst du …? / Womit fährst du …?", "Question: <b>Wie</b> kommst du …? / Womit fährst du …? Answer: mit dem … / mit der … / zu Fuß."),
}
T = """
P|mit dem|der → dem|Ich fahre mit ___ Bus zur Arbeit.|dem|der;den;die|Я езжу на работу на автобусе.|I go to work by bus.
P|mit dem|das → dem|Wir fahren mit ___ Auto nach Hamburg.|dem|das;den;der|Мы едем в Гамбург на машине.|We're driving to Hamburg.
T|mit dem|das → dem|Sie fährt mit ___ Fahrrad zur Schule. (das)|dem||Она ездит в школу на велосипеде.|She cycles to school.
E|mit dem|der → dem|Ich fahre mit den Zug nach Berlin.|den|dem|Я еду в Берлин на поезде.|I'm going to Berlin by train.
P|mit dem|das → dem|Fliegst du mit ___ Flugzeug?|dem|das;der;den|Ты летишь на самолёте?|Are you flying?
T|mit dem|der → dem|Er kommt mit ___ Zug. (der)|dem||Он приедет на поезде.|He's coming by train.
O|mit dem|der → dem|zur Arbeit — ich — der Bus|Ich fahre mit dem Bus zur Arbeit.|Mit dem Bus fahre ich zur Arbeit.;Zur Arbeit fahre ich mit dem Bus.|На работу — я — автобус. — Я езжу на работу на автобусе.|To work — I — the bus. — I go to work by bus.
E|mit dem|das → dem|Wir fahren mit das Schiff nach Helgoland.|das|dem|Мы плывём на Гельголанд на корабле.|We're going to Heligoland by boat.
P|mit dem|das → dem|Ich fahre gern mit ___ Rad.|dem|das;der;den|Я люблю ездить на велосипеде.|I like cycling.
T|mit dem|ein → einem|Wir fahren mit ___ Taxi. (ein)|einem||Мы едем на такси.|We're taking a taxi.
O|mit dem|das → dem|in die Stadt — wir — das Auto|Wir fahren mit dem Auto in die Stadt.|Mit dem Auto fahren wir in die Stadt.;In die Stadt fahren wir mit dem Auto.|В город — мы — машина. — Мы едем в город на машине.|Into town — we — the car. — We're driving into town.
P|mit dem|der → dem|Mein Sohn fährt mit ___ Roller.|dem|den;der;das|Мой сын едет на самокате.|My son rides his scooter.
P|mit dem|mein → meinem|Ich fahre mit ___ Auto.|meinem|meinen;mein;meiner|Я еду на своей машине.|I'm going in my car.
T|mit dem|der → dem|Ich fahre mit ___ Bus Nummer 5011. (der)|dem||Я еду на автобусе номер 5011.|I'm taking bus number 5011.
P|mit der|die → der|Ich fahre mit ___ U-Bahn.|der|die;dem;den|Я еду на метро.|I'm taking the underground.
P|mit der|die → der|Wir fahren mit ___ Straßenbahn.|der|die;dem;den|Мы едем на трамвае.|We're taking the tram.
T|mit der|die → der|Sie kommt mit ___ S-Bahn. (die)|der||Она приедет на электричке.|She's coming by suburban train.
E|mit der|die → der|Fährst du mit die U-Bahn?|die|der|Ты едешь на метро?|Are you taking the underground?
P|mit der|die → der|Ich fahre mit ___ Fähre über die Elbe.|der|die;dem;den|Я переправляюсь через Эльбу на пароме.|I'm crossing the Elbe by ferry.
O|mit der|die → der|zum Bahnhof — ich — die Straßenbahn|Ich fahre mit der Straßenbahn zum Bahnhof.|Mit der Straßenbahn fahre ich zum Bahnhof.;Zum Bahnhof fahre ich mit der Straßenbahn.|К вокзалу — я — трамвай. — Я еду к вокзалу на трамвае.|To the station — I — the tram. — I'm taking the tram to the station.
T|mit der|die → der|Fahren Sie mit ___ Linie 5. (die)|der||Поезжайте на линии 5.|Take line 5.
E|mit der|die → der|Wir fahren mit dem Bahn nach München.|dem|der|Мы едем в Мюнхен поездом.|We're going to Munich by train.
P|mit der|die → der|Fährst du mit ___ Bahn oder mit dem Auto?|der|die;dem;den|Ты поедешь поездом или на машине?|Are you going by train or by car?
O|mit der|die → der|zur Uni — sie — die U-Bahn|Sie fährt mit der U-Bahn zur Uni.|Mit der U-Bahn fährt sie zur Uni.;Zur Uni fährt sie mit der U-Bahn.|В университет — она — метро. — Она ездит в университет на метро.|To uni — she — the underground. — She takes the underground to uni.
T|mit der|die → der|Ich fahre nicht gern mit ___ Bahn. (die)|der||Я не люблю ездить поездом.|I don't like going by train.
P|mit der|die → der|Mit ___ S-Bahn sind es nur zehn Minuten.|der|die;dem;den|На электричке всего десять минут.|It's only ten minutes by suburban train.
P|zu Fuß|zu Fuß|Ich gehe ___ Fuß zur Arbeit.|zu|mit;mit dem;auf|Я хожу на работу пешком.|I walk to work.
P|zu Fuß|zu Fuß|Die Schule ist nah. Die Kinder gehen ___.|zu Fuß|mit Fuß;mit dem Fuß;auf Fuß|Школа рядом. Дети ходят пешком.|The school is close. The children walk.
P|zu Fuß|zu Fuß|Wir gehen ___ Fuß.|zu|mit;mit dem;auf|Мы идём пешком.|We're walking.
E|zu Fuß|zu Fuß|Ich gehe mit Fuß zum Supermarkt.|mit|zu|Я хожу в супермаркет пешком.|I walk to the supermarket.
O|zu Fuß|zu Fuß|in den Park — wir — kein Auto|Wir gehen zu Fuß in den Park.|Zu Fuß gehen wir in den Park.;In den Park gehen wir zu Fuß.|В парк — мы — без машины. — Мы идём в парк пешком.|To the park — we — no car. — We're walking to the park.
P|zu Fuß|zu Fuß|Bis zum Markt sind es nur fünf Minuten ___.|zu Fuß|mit Fuß;mit dem Fuß;auf Fuß|До рынка всего пять минут пешком.|It's only five minutes to the market on foot.
P|zu Fuß|zu Fuß|Gehst du ___ Fuß oder fährst du?|zu|mit;mit dem;auf|Ты пойдёшь пешком или поедешь?|Are you walking or driving?
E|zu Fuß|zu Fuß|Er geht immer zu Füße zur Uni.|Füße|Fuß|Он всегда ходит в университет пешком.|He always walks to uni.
O|zu Fuß|zu Fuß|zum Bahnhof — ich — gehen|Ich gehe zu Fuß zum Bahnhof.|Zu Fuß gehe ich zum Bahnhof.;Zum Bahnhof gehe ich zu Fuß.|К вокзалу — я — идти. — Я иду к вокзалу пешком.|To the station — I — walk. — I'm walking to the station.
P|zu Fuß|zu Fuß|Heute ist schönes Wetter, ich gehe ___.|zu Fuß|mit Fuß;mit dem Fuß;bei Fuß|Сегодня хорошая погода, я пойду пешком.|The weather is nice today, I'll walk.
T|zu Fuß|zu Fuß|Ich gehe zu ___. (der Fuß)|Fuß||Я иду пешком.|I'm walking.
P|zu Fuß|zu Fuß|Mein Opa geht jeden Tag ___ Fuß zum Markt.|zu|mit;mit dem;auf dem|Мой дедушка каждый день ходит на рынок пешком.|My grandad walks to the market every day.
P|Wie|Wie?|___ kommst du zur Arbeit? — Mit dem Bus.|Wie|Wo;Wer;Wann|Как ты добираешься до работы? — На автобусе.|How do you get to work? — By bus.
P|Wie|Womit?|___ fährst du nach Berlin? — Mit dem Zug.|Womit|Wo;Wie viel;Wohin mit|На чём ты едешь в Берлин? — На поезде.|What are you taking to Berlin? — The train.
T|Wie|Wie?|___ kommst du nach Hause? — Mit der U-Bahn.|Wie|Womit|Как ты доберёшься домой? — На метро.|How are you getting home? — On the underground.
E|Wie|Wie?|Wo kommst du in die Schule? — Mit dem Rad.|Wo|Wie|Как ты добираешься до школы? — На велосипеде.|How do you get to school? — By bike.
O|Wie|Wie?|Frage: zur Uni — du — kommen|Wie kommst du zur Uni?||Вопрос: в университет — ты — добираться. — Как ты добираешься до университета?|Question: to uni — you — get. — How do you get to uni?
P|Wie|Antwort|Wie kommst du zum Kurs? — Mit ___ Straßenbahn.|der|dem;die;den|Как ты добираешься до курса? — На трамвае.|How do you get to the course? — By tram.
T|Wie|Antwort|Wie fährst du in den Urlaub? — Mit ___ Auto. (das)|dem||Как ты едешь в отпуск? — На машине.|How are you going on holiday? — By car.
O|Wie|Womit?|Frage: nach Hamburg — ihr — fahren — womit|Womit fahrt ihr nach Hamburg?||Вопрос: в Гамбург — вы — ехать — на чём. — На чём вы едете в Гамбург?|Question: to Hamburg — you (all) — go — by what. — How are you going to Hamburg?
P|Wie|Antwort|Wie kommen Sie ins Büro? — ___ Fuß.|Zu|Mit;Mit dem;Auf|Как вы добираетесь в офис? — Пешком.|How do you get to the office? — On foot.
E|Wie|Antwort|Wie kommt ihr zum Bahnhof? — Mit den Bus.|den|dem|Как вы доберётесь до вокзала? — На автобусе.|How are you getting to the station? — By bus.
T|Wie|Wie?|___ kommen Sie nach Lüneburg? — Mit der Bahn.|Wie|Womit|Как вы добираетесь в Люнебург? — Поездом.|How do you get to Lüneburg? — By train.
P|Wie|Antwort|Womit fährst du zum Strand? — Mit ___ Fahrrad.|dem|das;der;den|На чём ты едешь на пляж? — На велосипеде.|How are you getting to the beach? — By bike.
"""
TAB = lambda h: table(h[:2], [["der / das", "<b>mit dem</b> Bus / Zug / Auto / Fahrrad"], ["die", "<b>mit der</b> U-Bahn / S-Bahn / Straßenbahn / Bahn"], ["пешком / zu Fuß / on foot", "<b>zu Fuß</b> gehen"], ["Frage", "<b>Wie</b> kommst du zur Arbeit? · Womit fährst du?"]])
def B(lang):
    t = {"ru": ["Род", "Как сказать"], "de": ["Genus", "So sagt man"], "en": ["Gender", "How to say it"]}[lang]
    if lang == "ru":
        return ("<p>Транспорт: <b>mit</b> + Dativ. der / das → <b>mit dem</b> (Bus, Zug, Auto, Fahrrad), die → <b>mit der</b> (U-Bahn, S-Bahn, Straßenbahn). "
                "Пешком — <b>zu Fuß</b> (без mit). Вопрос — <b>Wie</b> kommst du …? или Womit fährst du …?</p>" + TAB(t),
                ["Автобус, поезд, машина, велосипед → <b>mit dem</b>.", "Метро, электричка, трамвай, Bahn → <b>mit der</b>.", "Пешком → <b>zu Fuß</b> gehen.", "Транспорт → fahren, пешком → gehen."],
                [("Ich fahre mit dem Bus zur Arbeit.", "Я езжу на работу на автобусе."), ("Wir fahren mit der U-Bahn.", "Мы едем на метро."), ("Ich gehe zu Fuß.", "Я иду пешком."), ("Wie kommst du zur Arbeit?", "Как ты добираешься до работы?")],
                ["✗ mit <b>den</b> Zug → ✓ mit <b>dem</b> Zug", "✗ mit <b>die</b> U-Bahn → ✓ mit <b>der</b> U-Bahn", "✗ <b>mit</b> Fuß → ✓ <b>zu</b> Fuß", "✗ mit <b>das</b> Auto → ✓ mit <b>dem</b> Auto"])
    if lang == "de":
        return ("<p>Verkehrsmittel: <b>mit</b> + Dativ. der / das → <b>mit dem</b>, die → <b>mit der</b>. Ohne Verkehrsmittel: <b>zu Fuß</b>. Frage: <b>Wie</b> kommst du …? / Womit …?</p>" + TAB(t),
                ["Bus, Zug, Auto, Fahrrad → <b>mit dem</b>.", "U-Bahn, S-Bahn, Straßenbahn, Bahn → <b>mit der</b>.", "<b>zu Fuß</b> gehen.", "Verkehrsmittel → fahren, zu Fuß → gehen."],
                [("Ich fahre mit dem Bus zur Arbeit.", ""), ("Wir fahren mit der U-Bahn.", ""), ("Ich gehe zu Fuß.", ""), ("Wie kommst du zur Arbeit?", "")],
                ["✗ mit <b>den</b> Zug → ✓ mit <b>dem</b> Zug", "✗ mit <b>die</b> U-Bahn → ✓ mit <b>der</b> U-Bahn", "✗ <b>mit</b> Fuß → ✓ <b>zu</b> Fuß", "✗ mit <b>das</b> Auto → ✓ mit <b>dem</b> Auto"])
    return ("<p>Transport: <b>mit</b> + dative. der / das → <b>mit dem</b> (Bus, Zug, Auto, Fahrrad), die → <b>mit der</b> (U-Bahn, S-Bahn, Straßenbahn). "
            "On foot — <b>zu Fuß</b> (no mit). The question: <b>Wie</b> kommst du …? or Womit fährst du …?</p>" + TAB(t),
            ["Bus, train, car, bike → <b>mit dem</b>.", "Underground, suburban train, tram, Bahn → <b>mit der</b>.", "On foot → <b>zu Fuß</b> gehen.", "Transport → fahren, on foot → gehen."],
            [("Ich fahre mit dem Bus zur Arbeit.", "I go to work by bus."), ("Wir fahren mit der U-Bahn.", "We're taking the underground."), ("Ich gehe zu Fuß.", "I'm walking."), ("Wie kommst du zur Arbeit?", "How do you get to work?")],
            ["✗ mit <b>den</b> Zug → ✓ mit <b>dem</b> Zug", "✗ mit <b>die</b> U-Bahn → ✓ mit <b>der</b> U-Bahn", "✗ <b>mit</b> Fuß → ✓ <b>zu</b> Fuß", "✗ mit <b>das</b> Auto → ✓ mit <b>dem</b> Auto"])

RULE = rule(ELS, T, "mit dem Bus · mit der U-Bahn · zu Fuß", {l: B(l) for l in ("ru", "de", "en")})
