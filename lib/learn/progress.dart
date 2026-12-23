import '../fx.dart';

import 'dart:async';
import 'dart:convert';
import 'dart:math';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'data.dart';
import 'merge.dart';

/// Review intervals by box (0 … 5), as in Wortkreis.
const iv = [Duration.zero, Duration(hours: 4), Duration(days: 1), Duration(days: 3), Duration(days: 7), Duration(days: 21)];

/// A rule counts as learned from this level on (as words: box 2+ = known).
const ruleLearnedBox = 2;

/// Level name of a box (words and rules): 0–1 learning, 2–3 know, 4–5 solid.
String levelName(int b, String lang) {
  final i = b >= 4 ? 2 : (b >= 2 ? 1 : 0);
  const names = {
    'de': ['lerne', 'kann', 'sicher'],
    'ru': ['учу', 'знаю', 'закреплено'],
    'en': ['learning', 'know', 'solid'],
  };
  return (names[lang] ?? names['de']!)[i];
}

class Box {
  int b;
  int due; // ms since epoch

  /// How easy this word is for this learner, in percent: stretches or shortens the time until the
  /// next review. Grows with every clean round, drops with every miss.
  int e;

  /// When this box last changed ([Progress.stamp]); 0 = before stamps (old copies).
  int t;
  Box(this.b, this.due, [this.e = 100, this.t = 0]);
  Map<String, dynamic> toJson() => {'b': b, 'due': due, if (e != 100) 'e': e, if (t != 0) 't': t};
}

const easeMin = 50, easeMax = 250;

String dayStr(DateTime d) => '${d.year}-${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';

final _rnd = Random();
List<T> shuffled<T>(Iterable<T> it) => it.toList()..shuffle(_rnd);

/// Everything a learner has done. Kept on the phone and mirrored to Firestore (wk/{key}).
class Progress extends ChangeNotifier {
  Map<String, Box> prog = {};
  int xp = 0, streak = 0, dn = 0, ts = 0;
  String day = '';

  /// XP per learning day ("2026-12-09" → 40). A day with 0 was learnt on, but before days were
  /// counted (the streak was filled in backwards).
  Map<String, int> days = {};

  /// The longest streak so far.
  int bestStreak = 0;

  /// Answers per word / rule element: key → [right, wrong]. Collected for a later, data-based
  /// difficulty; not used yet. Words by their key, rule elements as "r:{rule}|{element}".
  Map<String, List<int>> st = {};

  /// XP of the last finished run (shown on its result screen).
  int lastGain = 0;
  List<Word> own = [];

  /// Handwritten rule tasks seen lately, per rule (oldest first), so runs don't repeat them.
  Map<String, List<String>> hseen = {};

  void markSeen(String ruleId, Iterable<String> ids) {
    final l = hseen[ruleId] ??= [];
    for (final id in ids) {
      if (id.isEmpty) continue;
      l.remove(id);
      l.add(id);
    }
    if (l.length > 80) l.removeRange(0, l.length - 80);
  }

  /// Words starred in the dictionary (by key).
  Set<String> fav = {};
  Map<String, int> rclean = {}; // rule id → level 0 … 5 (old data: clean runs, capped at 5)
  Map<String, int> rdue = {}; // rule id → when to repeat (ms); set once a rule was practised

  /// Per rule, what was practised in it (e.g. "vp:sich freuen über", "a:akk:m"): -1 = last answer
  /// wrong, 1 = right once, 2 = right twice (mastered). A rule counts as learned only when every
  /// element of it is mastered ([ruleElements] says which elements a rule has).
  Map<String, Map<String, int>> rel = {};

  /// The elements of a rule (set by tasks.dart).
  static List<String> Function(String ruleId)? ruleElements;
  Map<String, int> best = {}; // trainer records
  Map<String, List<int>> tstat = {}; // trainer topic → [answered, right at first try]
  int rsize = 12;
  bool voice = true;

  // ---------- sync bookkeeping (merge rules in merge.dart) ----------
  /// When each rule (level, repeat time, elements) last changed.
  Map<String, int> rt = {};

  /// Starred words: key → when starred (+ms) or unstarred (−ms). [fav] follows from it.
  Map<String, int> favt = {};

  /// When a setting (round size, voice, animations) last changed.
  int sett = 0;
  String _sett0 = '';
  String _settingsSig() => '$rsize|$voice|$anim';

  /// Deleted own-word chapters: chapter → when. Words added before that stay deleted everywhere.
  Map<String, int> odel = {};

  /// Own words: "chapter|key" (key in lower case) → when added.
  Map<String, int> ownT = {};
  static String _ok(Word w) => '${w.c}|${w.k.toLowerCase()}';

  /// XP and per-day XP from before per-device counting (fixed), and XP per device per day since
  /// then (each device only ever adds to its own entry, so copies can be merged without loss).
  int xp0 = 0;
  Map<String, int> days0 = {};
  Map<String, Map<String, int>> dd = {};

  /// Raised by an admin to replace every device's copy with the cloud one.
  int epoch = 0;

  /// This install's id (SharedPreferences "dev").
  String dev = 'local';

  StreamSubscription<DocumentSnapshot<Map<String, dynamic>>>? _sub;
  Future<void> _queue = Future.value();
  bool _waiting = false;
  Duration _retry = const Duration(seconds: 30);

  /// A time for a change: the clock, but always later than everything this copy has seen, so a
  /// change made after loading someone else's newer data counts as newer even with a slow clock.
  int stamp() {
    final t = max(DateTime.now().millisecondsSinceEpoch, ts + 1);
    ts = t;
    return t;
  }

  /// Neon animations on/off (mirrored into [Fx.on]).
  bool get anim => Fx.on;
  set anim(bool v) => Fx.on = v;

  /// The database (a fake one in tests).
  static FirebaseFirestore Function() db = () => FirebaseFirestore.instance;

  String _key = '';
  DocumentReference<Map<String, dynamic>>? _cloud;
  DocumentReference<Map<String, dynamic>>? _member;
  String _nick = '';
  SharedPreferences? _prefs;
  Timer? _push, _stats;

  LearnData get data => LearnData.i;
  List<Word> get allWords => [...data.words, ...own];

  // ---------- persistence ----------
  Map<String, dynamic> toJson() => {
    'v': 2,
    'm': syncFormat,
    'rv': 3,
    'epoch': epoch,
    'ts': ts,
    'prog': prog.map((k, v) => MapEntry(k, v.toJson())),
    'rclean': rclean,
    'rdue': rdue,
    'rel': rel,
    'rt': rt,
    'xp0': xp0,
    'days0': days0,
    'dd': dd,
    'day': day,
    'dn': dn,
    'bestStreak': bestStreak,
    'own': [
      for (final w in own) [w.a, w.d, w.ru, w.c, ownT[_ok(w)] ?? 0],
    ],
    'odel': odel,
    'favt': favt,
    'rsize': rsize,
    'voice': voice,
    'anim': anim,
    'sett': sett,
    'hseen': hseen,
    'best': best,
    'st': st,
    'tstat': tstat, // was missing: trainer stats were never saved
    // Worked out from the fields above (merge.dart); kept for older app versions and remind.mjs.
    'xp': xp,
    'days': days,
    'streak': streak,
    'fav': fav.toList()..sort(),
  };

  @visibleForTesting
  void loadJson(Map<String, dynamic> o) => _fromJson(o);

  void _fromJson(Map<String, dynamic> o) {
    final n = normalizeProgress(o);
    prog = {
      for (final e in (n['prog'] as Map<String, Json>).entries)
        e.key: Box(e.value['b'] as int, e.value['due'] as int, (e.value['e'] ?? 100) as int, (e.value['t'] ?? 0) as int),
    };
    rclean = Map.of(n['rclean'] as Map<String, int>);
    rdue = Map.of(n['rdue'] as Map<String, int>);
    rel = {for (final e in (n['rel'] as Map<String, Map<String, int>>).entries) e.key: Map.of(e.value)};
    rt = Map.of(n['rt'] as Map<String, int>);
    xp0 = n['xp0'] as int;
    days0 = Map.of(n['days0'] as Map<String, int>);
    dd = {for (final e in (n['dd'] as Map<String, Map<String, int>>).entries) e.key: Map.of(e.value)};
    xp = n['xp'] as int;
    days = Map.of(n['days'] as Map<String, int>);
    streak = n['streak'] as int;
    bestStreak = n['bestStreak'] as int;
    day = n['day'] as String;
    dn = n['dn'] as int;
    ts = n['ts'] as int;
    epoch = n['epoch'] as int;
    own = [];
    ownT = {};
    for (final w in n['own'] as List<List<Object>>) {
      final word = Word(w[0] as String, w[1] as String, w[2] as String, w[3] as String, own: true);
      own.add(word);
      ownT[_ok(word)] = w[4] as int;
    }
    odel = Map.of(n['odel'] as Map<String, int>);
    favt = Map.of(n['favt'] as Map<String, int>);
    fav = {...n['fav'] as List<String>};
    rsize = n['rsize'] as int;
    voice = n['voice'] as bool;
    anim = n['anim'] as bool;
    sett = n['sett'] as int;
    _sett0 = _settingsSig();
    hseen = {for (final e in (n['hseen'] as Map<String, List<String>>).entries) e.key: List.of(e.value)};
    best = Map.of(n['best'] as Map<String, int>);
    st = {for (final e in (n['st'] as Map<String, List<int>>).entries) e.key: List.of(e.value)};
    tstat = {for (final e in (n['tstat'] as Map<String, List<int>>).entries) e.key: List.of(e.value)};
  }

  void _count(String key, bool ok) {
    final c = st[key] ??= [0, 0];
    c[ok ? 0 : 1]++;
  }

  /// Adds XP (to the total and to today) and remembers it for the result screen.
  int _gain(num n) {
    final g = n.round();
    lastGain = g;
    xp += g;
    final t = dayStr(DateTime.now());
    days[t] = (days[t] ?? 0) + g;
    final mine = dd[dev] ??= {};
    mine[t] = (mine[t] ?? 0) + g;
    return g;
  }

  /// The member document of the current group (stats for the ranking); null when in no group.
  void setMember(DocumentReference<Map<String, dynamic>>? member) {
    _member = member;
    _statsSoon();
  }

  /// Load local progress for this account and start syncing.
  Future<void> attach(String key, String nick, DocumentReference<Map<String, dynamic>>? member) async {
    detach();
    _prefs ??= await SharedPreferences.getInstance();
    dev = _prefs!.getString('dev') ?? '';
    if (dev.isEmpty) {
      dev = _newId();
      _prefs!.setString('dev', dev);
    }
    _key = key;
    _nick = nick;
    _member = member;
    _fromJson({});
    final raw = _prefs!.getString('learn:$key');
    if (raw != null) {
      try {
        _fromJson(jsonDecode(raw) as Map<String, dynamic>);
      } catch (_) {}
    }
    notifyListeners();
    if (key.isEmpty) return;
    _cloud = db().collection('wk').doc(key);
    _listen();
    await syncNow();
    _statsSoon();
  }

  /// Stop syncing this account (log out, other account). A change still waiting is sent once more
  /// (merged, never overwriting); it also stays on the phone and goes up with the next sync.
  void detach() {
    final pending = _push?.isActive ?? false;
    _push?.cancel();
    _push = null;
    _sub?.cancel();
    _sub = null;
    final ref = _cloud;
    _cloud = null;
    if (pending && ref != null) {
      final snap = toJson();
      unawaited(_mergeInto(ref, () => snap).then((_) {}, onError: (_) {}));
    }
  }

  /// The app is in front again: listen anew (a listener may have died in the background) and sync.
  void resume() {
    if (_cloud == null) return;
    _listen();
    syncNow();
  }

  /// The app goes to the background: send a waiting change now, not in 2 seconds.
  void flush() {
    if (_push?.isActive ?? false) {
      _push!.cancel();
      syncNow();
    }
  }

  /// Stops hearing about changes elsewhere, as a listener that died in the background would.
  @visibleForTesting
  void pauseListening() {
    _sub?.cancel();
    _sub = null;
  }

  void _listen() {
    _sub?.cancel();
    _sub = _cloud?.snapshots().listen(_onRemote, onError: (_) {});
  }

  void setNick(String n) {
    _nick = n;
    _statsSoon();
  }

  void save() {
    final t = stamp();
    final sig = _settingsSig();
    if (sig != _sett0) {
      sett = t;
      _sett0 = sig;
    }
    _prefs?.setString('learn:$_key', jsonEncode(toJson()));
    notifyListeners();
    _schedulePush(const Duration(seconds: 2));
    _statsSoon();
  }

  void _schedulePush(Duration d) {
    _push?.cancel();
    _push = Timer(d, syncNow);
  }

  /// Read the cloud copy, merge, write back only if something changed, and take the result.
  /// Calls run one after another; a call while one is waiting to start joins it.
  Future<void> syncNow() {
    if (_waiting) return _queue;
    _waiting = true;
    return _queue = _queue.catchError((_) {}).then((_) {
      _waiting = false;
      return _syncOnce();
    });
  }

  Future<void> _syncOnce() async {
    final ref = _cloud, key = _key;
    if (ref == null || key.isEmpty) return;
    try {
      final merged = await _mergeInto(ref, toJson);
      if (key != _key || ref != _cloud) return; // account switched meanwhile
      _absorb(merged);
      _retry = const Duration(seconds: 30);
    } catch (_) {
      // Offline or refused: try again later (the listener also triggers a push when back online).
      if (key == _key) _schedulePush(_retry);
      _retry = _retry * 2 > const Duration(minutes: 30) ? const Duration(minutes: 30) : _retry * 2;
    }
  }

  /// One transaction: cloud = merge(cloud, mine()). Never writes without having read.
  static Future<Map<String, dynamic>> _mergeInto(DocumentReference<Map<String, dynamic>> ref, Map<String, dynamic> Function() mine) =>
      ref.firestore.runTransaction<Map<String, dynamic>>((tx) async {
        final s = await tx.get(ref);
        final d = s.data();
        final remote = _cloudJson(d);
        final m0 = mine();
        final m = remote == null ? normalizeProgress(m0) : mergeProgress(m0, remote);
        final write = remote == null ? (m['ts'] as int) > 0 : (d!['m'] != syncFormat || !sameProgress(m, remote));
        if (write) tx.set(ref, {'v': 2, 'm': syncFormat, 'ts': m['ts'], 'json': jsonEncode(m)});
        return m;
      }, timeout: const Duration(seconds: 20));

  /// The progress in a cloud document, or null when there is none this version can read.
  static Map<String, dynamic>? _cloudJson(Map<String, dynamic>? d) {
    if (d == null || d['v'] != 2 || d['json'] is! String) return null;
    try {
      return jsonDecode(d['json'] as String) as Map<String, dynamic>;
    } catch (_) {
      return null;
    }
  }

  /// Someone else changed the cloud copy (other device, admin): take it in at once.
  void _onRemote(DocumentSnapshot<Map<String, dynamic>> s) {
    if (s.metadata.hasPendingWrites) return;
    final remote = _cloudJson(s.data());
    if (remote == null) return;
    _absorb(remote);
    // This copy has something the cloud lacks (e.g. made offline): send it.
    if (!sameProgress(toJson(), remote)) _schedulePush(const Duration(seconds: 2));
  }

  /// local = merge(local, other); saved and shown only if that changed anything.
  void _absorb(Map<String, dynamic> other) {
    final mine = toJson();
    final m = mergeProgress(mine, other);
    if (sameProgress(m, mine)) return;
    _fromJson(m);
    _prefs?.setString('learn:$_key', jsonEncode(toJson()));
    notifyListeners();
    _statsSoon();
  }

  static String _newId() {
    final r = Random.secure();
    const a = 'abcdefghijkmnpqrstuvwxyz23456789';
    return List.generate(8, (_) => a[r.nextInt(a.length)]).join();
  }

  void _statsSoon() {
    _stats?.cancel();
    _stats = Timer(const Duration(milliseconds: 1500), () {
      _member
          ?.set({
            'nick': _nick,
            'words': knownWords,
            'topics': learnedRules,
            'streak': liveStreak,
            'xp': xp,
            'day': day,
            'updated': FieldValue.serverTimestamp(),
          }, SetOptions(merge: true))
          .catchError((_) {});
    });
  }

  // ---------- numbers ----------
  int box(Word w) => prog[w.k]?.b ?? -1;
  int get knownWords => allWords.where((w) => box(w) >= 2).length;
  int get learnedRules => rclean.keys.where(learned).length;

  /// Level of a rule (0 … 5), -1 when it was never practised.
  int ruleBox(String ruleId) {
    final b = _rawBox(ruleId);
    // Not every element mastered yet: at most "learning", however many clean runs.
    return b >= ruleLearnedBox && !ruleCovered(ruleId) ? ruleLearnedBox - 1 : b;
  }

  int _rawBox(String ruleId) => rdue.containsKey(ruleId) || rclean.containsKey(ruleId) ? min(5, rclean[ruleId] ?? 0) : -1;

  /// (mastered, all) elements of a rule.
  (int, int) ruleCoverage(String ruleId) {
    final els = ruleElements?.call(ruleId) ?? const <String>[];
    final got = rel[ruleId] ?? const {};
    return (els.where((e) => (got[e] ?? 0) >= 2).length, els.length);
  }

  bool ruleCovered(String ruleId) {
    final (m, n) = ruleCoverage(ruleId);
    return m >= n;
  }

  /// Records the answers of a run: a right answer counts once per run and element. A wrong one
  /// turns the element red: a never-green element then needs two right answers again, a green one
  /// that slipped (-2) is green again after one.
  void recordElements(String ruleId, Iterable<(String, bool)> answers) {
    rt[ruleId] = stamp();
    final got = rel[ruleId] ??= {};
    final wrong = {for (final (e, ok) in answers) if (!ok) e};
    final right = {for (final (e, ok) in answers) if (ok) e}..removeAll(wrong);
    for (final (e, ok) in answers) {
      _count('r:$ruleId|$e', ok);
    }
    for (final e in wrong) {
      final g = got[e] ?? 0;
      got[e] = g >= 2 || g == -2 ? -2 : -1;
    }
    for (final e in right) {
      got[e] = got[e] == -2 ? 2 : min(2, max(0, got[e] ?? 0) + 1);
    }
  }
  bool learned(String ruleId) => ruleBox(ruleId) >= ruleLearnedBox;
  bool ruleDue(String ruleId) => rdue.containsKey(ruleId) && rdue[ruleId]! <= DateTime.now().millisecondsSinceEpoch;

  /// The streak only counts if the last learning day was today or yesterday.
  int get liveStreak {
    final now = DateTime.now();
    final y = now.subtract(const Duration(days: 1));
    return day == dayStr(now) || day == dayStr(y) ? streak : 0;
  }

  int dueCount([Iterable<Word>? ws]) {
    final now = DateTime.now().millisecondsSinceEpoch;
    return (ws ?? allWords).where((w) => prog[w.k] != null && prog[w.k]!.due <= now).length;
  }

  int get seenCount => allWords.where((w) => prog[w.k] != null).length;

  List<Word> wordsOf(String chapterId) => allWords.where((w) => w.c == chapterId).toList();

  /// Share of a chapter done: words known (box ≥ 2) and rules learned, half and half.
  double chapterDone(Chapter c) {
    final ws = wordsOf(c.id);
    final wPart = ws.isEmpty ? 1.0 : ws.where((w) => box(w) >= 2).length / ws.length;
    if (c.rules.isEmpty) return wPart;
    final rPart = c.rules.where((r) => learned(r.id)).length / c.rules.length;
    return (wPart + rPart) / 2;
  }

  void touchDay() {
    final now = DateTime.now();
    final today = dayStr(now);
    final y = dayStr(now.subtract(const Duration(days: 1)));
    if (day != today) {
      streak = day == y ? streak + 1 : 1;
      day = today;
      dn = 0;
    }
    dn++;
    days.putIfAbsent(today, () => 0);
    (dd[dev] ??= {}).putIfAbsent(today, () => 0);
    bestStreak = max(bestStreak, streak);
  }

  // ---------- word rounds ----------
  /// Picks the words for a round (Wortkreis pickBatch).
  /// mode "new": new words first, then weak ones. "rev": only seen words, due first. Otherwise mixed.
  List<Word> pickBatch(List<Word> pool, int n, String mode) {
    final now = DateTime.now().millisecondsSinceEpoch;
    final p = shuffled(pool);
    int rank(Word w) {
      final g = prog[w.k];
      if (g == null) return 1;
      if (g.due <= now) return 0;
      return 2 + g.b;
    }

    // New words: chapter by chapter as in the book, inside a chapter the easy ones first.
    final chapterStart = <String, int>{};
    for (final w in pool) {
      chapterStart[w.c] = min(chapterStart[w.c] ?? w.o, w.o);
    }
    List<Word> byBook(Iterable<Word> a) => a.toList()
      ..sort((x, y) {
        final c = chapterStart[x.c]!.compareTo(chapterStart[y.c]!);
        if (c != 0) return c;
        final e = x.ease.compareTo(y.ease);
        return e != 0 ? e : x.o.compareTo(y.o);
      });
    p.sort((x, y) => rank(x).compareTo(rank(y)));

    // Fill up in order of priority, but never two easily confused words in one round.
    final out = <Word>[];
    void take(Iterable<Word> ws, int upTo) {
      for (final w in ws) {
        if (out.length >= upTo) return;
        if (!out.any((o) => similarWords(o, w))) out.add(w);
      }
    }

    // No other words left: fill the round up to its full size with similar ones rather than
    // starting a shorter round.
    List<Word> done(Iterable<Word> rest) {
      for (final w in rest) {
        if (out.length >= n) break;
        if (!out.contains(w)) out.add(w);
      }
      return shuffled(out);
    }

    if (mode == 'rev') {
      final seen = p.where((w) => prog[w.k] != null).toList()..sort((x, y) => rank(x).compareTo(rank(y)));
      take(seen, n);
      return done(seen);
    }
    if (mode == 'new') {
      final fresh = byBook(p.where((w) => prog[w.k] == null));
      final learning = p.where((w) => prog[w.k] != null && prog[w.k]!.b < 2).toList()..sort((x, y) => prog[x.k]!.b.compareTo(prog[y.k]!.b));
      take(fresh, n);
      take(learning, n);
      take(p, n);
      return done([...fresh, ...learning, ...p]);
    }
    final due = p.where((w) => rank(w) == 0).toList();
    final nw = byBook(p.where((w) => rank(w) == 1));
    final rest = p.where((w) => rank(w) > 1).toList();
    final minNew = min(nw.length, (n / 3).ceil());
    take(due, n - minNew);
    take(nw, n);
    take(due, n);
    take(rest, n);
    return done([...due, ...nw, ...rest]);
  }

  /// After a round: words answered without a miss go up a box, missed ones go down.
  int applyRound(Iterable<Word> answered, Set<String> missed, int right, int bonus) {
    final now = DateTime.now().millisecondsSinceEpoch;
    var n = 0;
    var mul = 0.0;
    final t = stamp();
    for (final w in answered) {
      mul += xpMul(LearnData.loaded ? data.wordDiff(w.k) : 1);
      _count(w.k, !missed.contains(w.k));
      final g = prog[w.k] ?? Box(0, 0);
      final miss = missed.contains(w.k);
      final b = miss ? max(0, g.b - 1) : min(5, g.b + 1);
      // Words that keep slipping come back sooner, words that never do come back later.
      final e = miss ? max(easeMin, g.e - 25) : min(easeMax, g.e + 15);
      prog[w.k] = Box(b, miss ? now : now + (iv[b].inMilliseconds * e / 100).round(), e, t);
      n++;
    }
    // Harder words give more XP: each right answer counts with the round's average difficulty.
    final g = _gain(right * (n == 0 ? 1 : mul / n) + bonus);
    if (n > 0 || right > 0) {
      touchDay();
      save();
    }
    return g;
  }

  /// "I know these already": words answered right in the quick check count as known (box 2) and
  /// come back for review in a week. No XP — it is a check, not learning.
  /// Words passed in the quick check count as fully learned (top level) and come back in 3 weeks.
  void markKnown(Iterable<Word> ws) {
    final top = iv.length - 1;
    final due = DateTime.now().add(iv[top]).millisecondsSinceEpoch;
    var n = 0;
    int? t;
    for (final w in ws) {
      if ((prog[w.k]?.b ?? -1) >= top) continue;
      prog[w.k] = Box(top, due, 100, t ??= stamp());
      n++;
    }
    if (n > 0) save();
  }

  // ---------- rules ----------
  /// One run of a rule's exercises, as words: a run without mistakes moves the rule up a level and
  /// it comes back later (iv); a run with a mistake keeps the level and the rule is due again at once.
  void _ruleRun(String ruleId, bool clean) {
    final now = DateTime.now().millisecondsSinceEpoch;
    final b0 = max(0, _rawBox(ruleId));
    final hasEls = (ruleElements?.call(ruleId) ?? const <String>[]).isNotEmpty;
    final wasDue = !rdue.containsKey(ruleId) || rdue[ruleId]! <= now;
    int b;
    if (b0 < ruleLearnedBox) {
      // Before "known": with elements, clean runs don't pile up — "known" comes exactly when
      // every element is green. Rules without elements still need clean runs.
      if (hasEls) {
        b = ruleCovered(ruleId) ? ruleLearnedBox : min(ruleLearnedBox - 1, clean ? b0 + 1 : b0);
      } else {
        b = clean ? b0 + 1 : b0;
      }
    } else {
      // Above "known" only through clean reviews once the rule is due again (spaced).
      b = clean && wasDue ? min(5, b0 + 1) : b0;
    }
    rclean[ruleId] = b;
    if (!clean) {
      rdue[ruleId] = now;
    } else if (b != b0 || wasDue) {
      rdue[ruleId] = now + iv[b].inMilliseconds;
    }
    rt[ruleId] = stamp();
  }

  void applyRuleRun(String ruleId, bool clean, int right) {
    _ruleRun(ruleId, clean);
    _gain(right * xpMul(LearnData.loaded ? data.ruleDiff(ruleId) : 1));
    touchDay();
    save();
  }

  /// A review run over several rules: each rule moves on its own (clean = none of its tasks missed).
  void applyRuleReview(Map<String, bool> cleanByRule, int right) {
    cleanByRule.forEach(_ruleRun);
    final ids = cleanByRule.keys;
    _gain(right * (ids.isEmpty ? 1 : ids.map((r) => xpMul(LearnData.loaded ? data.ruleDiff(r) : 1)).reduce((a, b) => a + b) / ids.length));
    touchDay();
    save();
  }

  void trainerRun(String topic, int first, int total, int right) {
    final s = tstat[topic] ?? [0, 0];
    tstat[topic] = [s[0] + total, s[1] + first];
    addXp(right);
  }

  void addXp(int n) {
    _gain(n);
    touchDay();
    save();
  }

  void toggleFav(String key) {
    final t = stamp();
    if (fav.remove(key)) {
      favt[key] = -t;
    } else {
      fav.add(key);
      favt[key] = t;
    }
    save();
  }

  // ---------- own words ----------
  /// "der Tisch — стол" per line. Returns (added, duplicates, unreadable).
  (int, int, int) addWords(String chapter, String text) {
    final have = {for (final w in allWords) w.k.toLowerCase()};
    var added = 0, dup = 0, bad = 0;
    final t0 = stamp();
    for (var line in text.split('\n')) {
      line = line.trim();
      if (line.isEmpty) continue;
      final m = line.split(RegExp(r'\s*(?:—|–|=|;|\t)\s*|\s+-\s+'));
      if (m.length < 2 || m[0].isEmpty || m[1].isEmpty) {
        bad++;
        continue;
      }
      var de = m[0].trim();
      if (de.length > 60) de = de.substring(0, 60);
      var ru = m.sublist(1).join(', ').trim();
      if (ru.length > 80) ru = ru.substring(0, 80);
      var a = '';
      final am = RegExp(r'^(der|die|das)\s+(.+)$', caseSensitive: false).firstMatch(de);
      if (am != null) {
        a = am.group(1)!.toLowerCase();
        de = am.group(2)!.trim();
      }
      final k = ((a.isNotEmpty ? '$a ' : '') + de).toLowerCase();
      if (have.contains(k)) {
        dup++;
        continue;
      }
      have.add(k);
      final w = Word(a, de, ru, chapter, own: true);
      own.add(w);
      ownT[_ok(w)] = t0 + added;
      added++;
    }
    ts = max(ts, t0 + added);
    if (added > 0) save();
    return (added, dup, bad);
  }

  void deleteOwnChapter(String chapter) {
    odel[chapter] = stamp();
    own.removeWhere((w) => w.c == chapter);
    ownT.removeWhere((k, _) => !own.any((w) => _ok(w) == k));
    save();
  }
}
