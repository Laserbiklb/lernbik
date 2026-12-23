# A2.4.1 Modalverben im Präteritum
from _lib import rule, note, table

ELS = {
 "konnte": note("können → <b>konnte</b> (без умлаута + -te).", "können → <b>konnte</b> (ohne Umlaut + -te).", "können → <b>konnte</b> (no umlaut + -te)."),
 "musste": note("müssen → <b>musste</b>.", "müssen → <b>musste</b>.", "müssen → <b>musste</b>."),
 "wollte": note("wollen → <b>wollte</b>.", "wollen → <b>wollte</b>.", "wollen → <b>wollte</b>."),
 "durfte": note("dürfen → <b>durfte</b>.", "dürfen → <b>durfte</b>.", "dürfen → <b>durfte</b>."),
 "sollte": note("sollen → <b>sollte</b>.", "sollen → <b>sollte</b>.", "sollen → <b>sollte</b>."),
 "Endung": note("Окончания: ich/er <b>-te</b>, du <b>-test</b>, wir/sie/Sie <b>-ten</b>, ihr <b>-tet</b>.", "Endungen: ich/er <b>-te</b>, du <b>-test</b>, wir/sie/Sie <b>-ten</b>, ihr <b>-tet</b>.", "Endings: ich/er <b>-te</b>, du <b>-test</b>, wir/sie/Sie <b>-ten</b>, ihr <b>-tet</b>."),
}
T = """
P|konnte|können|Früher ___ ich kein Deutsch sprechen.|konnte|könnte;kann;konnten|Раньше я не мог говорить по-немецки.|I couldn't speak German before.
P|konnte|können|Gestern ___ er nicht kommen, er war krank.|konnte|könnte;kann;konntest|Вчера он не смог прийти, он болел.|He couldn't come yesterday, he was ill.
T|konnte|können|Als Kind ___ ich gut schwimmen. (können)|konnte||В детстве я хорошо плавал.|As a child I could swim well.
E|konnte|können|Ich könnte gestern nicht schlafen.|könnte|konnte|Вчера я не мог уснуть.|I couldn't sleep yesterday.
P|konnte|können|Gestern ___ wir den Bus nicht mehr erreichen.|konnten|könnten;können;konnte|Вчера мы уже не успели на автобус.|Yesterday we couldn't catch the bus any more.
T|konnte|können|Leider ___ Anna gestern nicht zur Party kommen. (können)|konnte||К сожалению, Анна вчера не смогла прийти на вечеринку.|Unfortunately Anna couldn't come to the party yesterday.
P|konnte|können|___ du die Aufgabe gestern lösen?|Konntest|Konnte;Konntet;Kannst|Ты смог вчера решить задачу?|Were you able to solve the task yesterday?
E|konnte|können|Wir kannten das Problem schnell lösen.|kannten|konnten|Мы быстро смогли решить проблему.|We were able to solve the problem quickly.
P|konnte|können|Im letzten Urlaub ___ ich endlich lange schlafen.|konnte|könnte;kann;konnten|В прошлом отпуске я наконец мог долго спать.|On my last holiday I could finally sleep late.
P|musste|müssen|Früher ___ ich eine Uniform tragen.|musste|müsste;muss;mussten|Раньше мне приходилось носить форму.|I used to have to wear a uniform.
P|musste|müssen|Gestern ___ wir lange warten.|mussten|musste;müssten;müssen|Вчера нам пришлось долго ждать.|Yesterday we had to wait a long time.
T|musste|müssen|Ich ___ gestern früh aufstehen. (müssen)|musste||Вчера мне пришлось рано встать.|I had to get up early yesterday.
E|musste|müssen|Er müsste letzte Woche viel arbeiten.|müsste|musste|На прошлой неделе ему пришлось много работать.|He had to work a lot last week.
P|musste|müssen|___ du gestern lange beim Arzt warten?|Musstest|Musste;Musstet;Musst|Тебе вчера пришлось долго ждать у врача?|Did you have to wait long at the doctor's yesterday?
T|musste|müssen|Früher ___ die Kinder um acht im Bett sein. (müssen)|mussten||Раньше детям нужно было быть в постели в восемь.|The children used to have to be in bed at eight.
P|musste|müssen|Wegen des Staus ___ meine Frau gestern den Zug nehmen.|musste|müsste;muss;mussten|Из-за пробки моей жене вчера пришлось ехать на поезде.|Because of the traffic jam my wife had to take the train yesterday.
E|musste|müssen|Wir muss gestern Überstunden machen.|muss|mussten|Вчера нам пришлось работать сверхурочно.|We had to work overtime yesterday.
P|musste|müssen|Als Schüler ___ ich jeden Tag Hausaufgaben machen.|musste|müsste;muss;musstest|Когда я был школьником, мне каждый день приходилось делать домашку.|As a pupil I had to do homework every day.
P|wollte|wollen|Als Kind ___ ich Pilot werden.|wollte|wollen;will;wolltest|В детстве я хотел стать пилотом.|As a child I wanted to be a pilot.
P|wollte|wollen|Wir ___ ans Meer fahren, aber es hat geregnet.|wollten|wollte;wollen;wolltet|Мы хотели поехать на море, но шёл дождь.|We wanted to go to the seaside, but it rained.
T|wollte|wollen|Er ___ dich gestern anrufen. (wollen)|wollte||Он хотел тебе вчера позвонить.|He wanted to call you yesterday.
E|wollte|wollen|Ich will gestern ins Kino gehen, aber ich hatte keine Zeit.|will|wollte|Вчера я хотел пойти в кино, но не было времени.|I wanted to go to the cinema yesterday, but I had no time.
P|wollte|wollen|Was ___ du als Kind werden?|wolltest|wollte;willst;wolltet|Кем ты хотел стать в детстве?|What did you want to be as a child?
T|wollte|wollen|Meine Eltern ___ schon als Kinder in Deutschland leben. (wollen)|wollten||Мои родители ещё в детстве хотели жить в Германии.|My parents already wanted to live in Germany as children.
P|wollte|wollen|Meine Schwester ___ eigentlich Ärztin werden, aber jetzt ist sie Lehrerin.|wollte|wollen;will;wolltest|Вообще-то моя сестра хотела стать врачом, но теперь она учительница.|My sister actually wanted to become a doctor, but now she's a teacher.
E|wollte|wollen|Ihr wolltest doch früher kommen!|wolltest|wolltet|Вы же хотели прийти раньше!|You wanted to come earlier!
P|wollte|wollen|Ich ___ dir nur kurz Hallo sagen.|wollte|wollen;wolltest;wolltet|Я просто хотел быстро поздороваться.|I just wanted to say hello quickly.
P|durfte|dürfen|Als Kind ___ ich nicht allein in die Stadt fahren.|durfte|dürfte;darf;durften|В детстве мне нельзя было одному ездить в город.|As a child I wasn't allowed to go into town alone.
P|durfte|dürfen|Früher ___ man im Restaurant rauchen.|durfte|dürfte;darf;durften|Раньше в ресторане можно было курить.|You used to be allowed to smoke in restaurants.
T|durfte|dürfen|Letzte Woche im Krankenhaus ___ er keinen Besuch bekommen. (dürfen)|durfte||На прошлой неделе в больнице ему нельзя было принимать посетителей.|Last week in hospital he wasn't allowed visitors.
E|durfte|dürfen|Wir dürften früher nicht lange fernsehen.|dürften|durften|Раньше нам нельзя было долго смотреть телевизор.|We weren't allowed to watch TV for long before.
P|durfte|dürfen|___ du als Kind Süßigkeiten essen?|Durftest|Durfte;Dürftest;Darfst|Тебе в детстве разрешали есть сладкое?|Were you allowed to eat sweets as a child?
T|durfte|dürfen|Gestern ___ die Kinder bis zehn Uhr aufbleiben. (dürfen)|durften||Вчера детям разрешили не спать до десяти.|Yesterday the children were allowed to stay up until ten.
P|durfte|dürfen|Ich ___ gestern früher nach Hause gehen.|durfte|dürfte;darf;durften|Вчера мне разрешили уйти домой пораньше.|I was allowed to go home earlier yesterday.
E|durfte|dürfen|Er darf gestern nicht mitkommen.|darf|durfte|Вчера ему нельзя было пойти с нами.|He wasn't allowed to come along yesterday.
P|sollte|sollen|Ich ___ dich von Anna grüßen.|sollte|sollen;solltest;solltet|Анна просила передать тебе привет.|Anna asked me to say hello to you.
P|sollte|sollen|Der Arzt hat gesagt, ich ___ weniger rauchen.|sollte|sollen;solltest;solltet|Врач сказал, что мне следует меньше курить.|The doctor said I should smoke less.
T|sollte|sollen|Gestern ___ wir um neun im Büro sein. (sollen)|sollten||Вчера мы должны были быть в офисе в девять.|Yesterday we were supposed to be at the office at nine.
E|sollte|sollen|Du solltet doch Brot kaufen!|solltet|solltest|Ты же должен был купить хлеба!|You were supposed to buy bread!
P|sollte|sollen|Was ___ ich mitbringen? Ich habe es vergessen.|sollte|sollten;solltest;solltet|Что я должен был принести? Я забыл.|What was I supposed to bring? I've forgotten.
T|sollte|sollen|Der Zug ___ um acht ankommen, aber er hatte Verspätung. (sollen)|sollte||Поезд должен был прибыть в восемь, но опоздал.|The train was supposed to arrive at eight, but it was late.
P|sollte|sollen|Ihr ___ doch anrufen!|solltet|sollte;solltest;sollten|Вы же должны были позвонить!|You were supposed to call!
P|Endung|du|Warum ___ du nicht kommen? (können)|konntest|konnte;konntet;konnten|Почему ты не смог прийти?|Why couldn't you come?
P|Endung|ihr|___ ihr lange warten? (müssen)|Musstet|Musste;Musstest;Mussten|Вам пришлось долго ждать?|Did you have to wait long?
T|Endung|wir|Wir ___ gestern früh losfahren. (wollen)|wollten||Вчера мы хотели выехать рано.|We wanted to leave early yesterday.
E|Endung|du|Du musste gestern arbeiten, oder?|musste|musstest|Тебе вчера пришлось работать, да?|You had to work yesterday, didn't you?
P|Endung|sie (Pl.)|Die Gäste ___ nicht länger bleiben. (können)|konnten|konnte;konntet;konntest|Гости не смогли остаться дольше.|The guests couldn't stay any longer.
T|Endung|ihr|Was ___ ihr als Kinder nicht machen? (dürfen)|durftet||Что вам нельзя было делать в детстве?|What weren't you allowed to do as children?
E|Endung|ich|Ich wolltet dir helfen.|wolltet|wollte|Я хотел тебе помочь.|I wanted to help you.
O|Endung|Präteritum|Früher: Uniform tragen (müssen)|Früher musste ich eine Uniform tragen.|Ich musste früher eine Uniform tragen.|Раньше: носить форму. — Раньше мне приходилось носить форму.|In the past: wear a uniform. — I used to have to wear a uniform.
O|Endung|Präteritum|Gestern: nicht kommen (können)|Gestern konnte er nicht kommen.|Er konnte gestern nicht kommen.|Вчера: не прийти. — Вчера он не смог прийти.|Yesterday: not come. — Yesterday he couldn't come.
O|Endung|Präteritum|Als Kind: Pilot werden (wollen)|Als Kind wollte ich Pilot werden.|Ich wollte als Kind Pilot werden.|В детстве: стать пилотом. — В детстве я хотел стать пилотом.|As a child: become a pilot. — As a child I wanted to be a pilot.
"""
TAB = lambda h: table(h, [["können", "<b>konnte</b>", "konntest", "konnten"], ["müssen", "<b>musste</b>", "musstest", "mussten"], ["wollen", "<b>wollte</b>", "wolltest", "wollten"], ["dürfen", "<b>durfte</b>", "durftest", "durften"], ["sollen", "<b>sollte</b>", "solltest", "sollten"]])
def B(lang):
    if lang == "ru":
        return ("<p>О прошлом модальные глаголы обычно говорят в <b>Präteritum</b> (не в Perfekt): основа <b>без умлаута</b> + <b>-te</b>: können → <b>konnte</b>, müssen → <b>musste</b>, dürfen → <b>durfte</b>. "
                "Окончания (Endung): ich/er <b>-te</b>, du <b>-test</b>, wir/sie/Sie <b>-ten</b>, ihr <b>-tet</b>. Второй глагол — инфинитив в конце.</p>" + TAB(["", "ich / er", "du", "wir / sie"]),
                ["Убери умлаут: k<b>ö</b>nnen → k<b>o</b>nn-, m<b>ü</b>ssen → m<b>u</b>ss-, d<b>ü</b>rfen → d<b>u</b>rf-.", "Добавь -te: konnte, musste, durfte, wollte, sollte.",
                 "Окончание по лицу: du konnte<b>st</b>, wir konnte<b>n</b>, ihr konnte<b>t</b>.", "С умлаутом (könnte, müsste) — это уже не прошлое, а «мог бы, следовало бы»."],
                [("Früher musste ich eine Uniform tragen.", "Раньше мне приходилось носить форму."), ("Gestern konnte er nicht kommen.", "Вчера он не смог прийти."),
                 ("Als Kind wollte ich Pilot werden.", "В детстве я хотел стать пилотом."), ("Wir durften nicht lange fernsehen.", "Нам нельзя было долго смотреть телевизор.")],
                ["✗ Ich <b>könnte</b> gestern nicht schlafen → ✓ Ich <b>konnte</b> … (könnte = мог бы)", "✗ Er <b>müsste</b> arbeiten (о прошлом) → ✓ Er <b>musste</b> arbeiten",
                 "✗ Du <b>musste</b> … → ✓ Du <b>musstest</b> …", "✗ Ich <b>will</b> gestern … → ✓ Ich <b>wollte</b> gestern …"])
    if lang == "de":
        return ("<p>Über die Vergangenheit sagt man Modalverben meist im <b>Präteritum</b>: Stamm <b>ohne Umlaut</b> + <b>-te</b>: können → <b>konnte</b>, müssen → <b>musste</b>, dürfen → <b>durfte</b>. "
                "Endung: ich/er <b>-te</b>, du <b>-test</b>, wir/sie/Sie <b>-ten</b>, ihr <b>-tet</b>. Das zweite Verb steht als Infinitiv am Ende.</p>" + TAB(["", "ich / er", "du", "wir / sie"]),
                ["Umlaut weg: k<b>ö</b>nnen → k<b>o</b>nn-, m<b>ü</b>ssen → m<b>u</b>ss-, d<b>ü</b>rfen → d<b>u</b>rf-.", "Dann -te: konnte, musste, durfte, wollte, sollte.",
                 "Endung nach Person: du konnte<b>st</b>, wir konnte<b>n</b>, ihr konnte<b>t</b>.", "Mit Umlaut (könnte, müsste) ist es keine Vergangenheit, sondern Konjunktiv."],
                [("Früher musste ich eine Uniform tragen.", ""), ("Gestern konnte er nicht kommen.", ""), ("Als Kind wollte ich Pilot werden.", ""), ("Wir durften nicht lange fernsehen.", "")],
                ["✗ Ich <b>könnte</b> gestern nicht schlafen → ✓ Ich <b>konnte</b> …", "✗ Er <b>müsste</b> arbeiten (Vergangenheit) → ✓ Er <b>musste</b> arbeiten",
                 "✗ Du <b>musste</b> … → ✓ Du <b>musstest</b> …", "✗ Ich <b>will</b> gestern … → ✓ Ich <b>wollte</b> gestern …"])
    return ("<p>For the past, modal verbs are usually in the <b>Präteritum</b>: stem <b>without umlaut</b> + <b>-te</b>: können → <b>konnte</b>, müssen → <b>musste</b>, dürfen → <b>durfte</b>. "
            "Endings (Endung): ich/er <b>-te</b>, du <b>-test</b>, wir/sie/Sie <b>-ten</b>, ihr <b>-tet</b>. The second verb is an infinitive at the end.</p>" + TAB(["", "ich / er", "du", "wir / sie"]),
            ["Drop the umlaut: k<b>ö</b>nnen → k<b>o</b>nn-, m<b>ü</b>ssen → m<b>u</b>ss-, d<b>ü</b>rfen → d<b>u</b>rf-.", "Add -te: konnte, musste, durfte, wollte, sollte.",
             "Ending by person: du konnte<b>st</b>, wir konnte<b>n</b>, ihr konnte<b>t</b>.", "With an umlaut (könnte, müsste) it's not the past but \"could / should\"."],
            [("Früher musste ich eine Uniform tragen.", "I used to have to wear a uniform."), ("Gestern konnte er nicht kommen.", "He couldn't come yesterday."),
             ("Als Kind wollte ich Pilot werden.", "As a child I wanted to be a pilot."), ("Wir durften nicht lange fernsehen.", "We weren't allowed to watch TV for long.")],
            ["✗ Ich <b>könnte</b> gestern nicht schlafen → ✓ Ich <b>konnte</b> … (könnte = could)", "✗ Er <b>müsste</b> arbeiten (past) → ✓ Er <b>musste</b> arbeiten",
             "✗ Du <b>musste</b> … → ✓ Du <b>musstest</b> …", "✗ Ich <b>will</b> gestern … → ✓ Ich <b>wollte</b> gestern …"])

RULE = rule(ELS, T, "Ich musste früh aufstehen.", {l: B(l) for l in ("ru", "de", "en")})
