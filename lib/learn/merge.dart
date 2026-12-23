// Merging two copies of a learner's progress (phone, web, the cloud, an admin fix) into one.
//
// Every rule below is a "join": merge(a, b) == merge(b, a), merge(a, merge(b, c)) ==
// merge(merge(a, b), c), merge(a, a) == a. So it does not matter which device syncs first, how
// often, or whether an old copy turns up again: an older change never replaces a newer one, and
// nothing one device did is lost because another device saved later.
import 'dart:convert';
import 'dart:math';

/// Format of merge-aware copies: field "m" in the progress JSON and in the cloud document.
const syncFormat = 3;

typedef Json = Map<String, dynamic>;

// Same values as easeMin / easeMax / ruleLearnedBox in progress.dart.
const _easeMin = 50, _easeMax = 250, _ruleLearnedBox = 2;

int _int(Object? v) => v is num ? v.toInt() : 0;
Json _map(Object? v) => v is Map ? {for (final e in v.entries) '${e.key}': e.value} : <String, dynamic>{};
Map<String, int> _ints(Object? v) => {
  for (final e in _map(v).entries)
    if (e.value is num) e.key: (e.value as num).toInt(),
};
Map<String, List<int>> _pairs(Object? v) => {
  for (final e in _map(v).entries)
    if (e.value is List && (e.value as List).length == 2 && (e.value as List).every((x) => x is num))
      e.key: [_int((e.value as List)[0]), _int((e.value as List)[1])],
};

/// JSON with sorted keys: the same progress always gives the same text.
String canon(Object? v) => jsonEncode(_sorted(v));
Object? _sorted(Object? v) {
  if (v is Map) {
    final ks = [for (final k in v.keys) '$k']..sort();
    return {for (final k in ks) k: _sorted(v[k])};
  }
  if (v is List) return [for (final x in v) _sorted(x)];
  return v;
}

/// Same progress (after bringing both to today's form)?
bool sameProgress(Json a, Json b) => canon(normalizeProgress(a)) == canon(normalizeProgress(b));

// ---------- days (UTC calendar maths: no daylight-saving gaps) ----------
DateTime? _parseDay(String s) {
  final p = s.split('-');
  if (p.length != 3) return null;
  final y = int.tryParse(p[0]), m = int.tryParse(p[1]), d = int.tryParse(p[2]);
  return y == null || m == null || d == null ? null : DateTime.utc(y, m, d);
}

String _dayStr(DateTime d) => '${d.year}-${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';

String _shift(String s, int n) {
  final d = _parseDay(s)!;
  return _dayStr(DateTime.utc(d.year, d.month, d.day + n));
}

/// Learning days in a row up to and including [day].
int _runEndingAt(Set<String> days, String day) {
  if (_parseDay(day) == null) return 0;
  var n = 0;
  while (days.contains(_shift(day, -n))) {
    n++;
  }
  return n;
}

/// The longest run of learning days in a row.
int _longestRun(Set<String> days) {
  var best = 0;
  for (final s in days) {
    if (_parseDay(s) == null || days.contains(_shift(s, -1))) continue; // not the start of a run
    var n = 1;
    while (days.contains(_shift(s, n))) {
      n++;
    }
    best = max(best, n);
  }
  return best;
}

// ---------- helpers ----------
Json _box(int b, int due, int e, int t) => {'b': b, 'due': due, if (e != 100) 'e': e, if (t != 0) 't': t};

/// An own word is the same word only in the same chapter: then a chapter deletion removes every
/// copy of it or none, whatever order copies are merged in.
String _ownKey(List<Object> w) => '${w[3]}|${(((w[0] as String).isNotEmpty ? '${w[0]} ' : '') + (w[1] as String)).toLowerCase()}';

/// The one of [a], [b] with the larger [key] (compared field by field). Keys contain the whole
/// value, so a tie means both are equal and either may be returned.
T _pick<T>(T a, T b, List<Comparable> Function(T) key) {
  final ka = key(a), kb = key(b);
  for (var i = 0; i < ka.length; i++) {
    final c = ka[i].compareTo(kb[i]);
    if (c != 0) return c > 0 ? a : b;
  }
  return a;
}

Map<String, V> _byKey<V>(Map<String, V> a, Map<String, V> b, V Function(V, V) join) {
  final out = Map<String, V>.of(a);
  b.forEach((k, y) {
    final x = out[k];
    out[k] = x == null ? y : join(x, y);
  });
  return out;
}

List<int> _pairMax(List<int> p, List<int> q) => [max(p[0], q[0]), max(p[1], q[1])];

// ---------- normalize ----------
/// Any stored copy (an old app version, this one, a hand-made fix) in today's form, with the
/// worked-out fields (xp, days, streak, bestStreak, fav) computed from the stored ones. Always
/// returns fresh maps and lists (never shares anything with [o]).
Json normalizeProgress(Json o) {
  final legacy = o['m'] != syncFormat;
  final ts = _int(o['ts']);

  final prog = <String, Json>{};
  _map(o['prog']).forEach((k, v) {
    if (v is Map && v['b'] is num) {
      prog[k] = _box(_int(v['b']), _int(v['due']), v['e'] is num ? _int(v['e']).clamp(_easeMin, _easeMax) : 100, _int(v['t']));
    }
  });

  final rclean = _ints(o['rclean']);
  // Before rule format 3 clean runs piled up without spacing: those levels start again from "known".
  if (o['rv'] != 3) rclean.updateAll((_, b) => min(b, _ruleLearnedBox));
  final rel = <String, Map<String, int>>{
    for (final e in _map(o['rel']).entries)
      if (e.value is Map) e.key: _ints(e.value),
  };

  final day = o['day'] is String ? o['day'] as String : '';
  final Map<String, int> days0;
  final int xp0;
  final Map<String, Map<String, int>> dd;
  if (legacy) {
    // Old copies: their total and per-day XP become the fixed starting point; the streak's days get
    // a flame (from before days were counted).
    days0 = _ints(o['days']);
    if (_parseDay(day) != null) {
      for (var i = 0; i < min(_int(o['streak']), 3650); i++) {
        days0.putIfAbsent(_shift(day, -i), () => 0);
      }
    }
    xp0 = _int(o['xp']);
    dd = {};
  } else {
    days0 = _ints(o['days0']);
    xp0 = _int(o['xp0']);
    dd = {for (final e in _map(o['dd']).entries) e.key: _ints(e.value)};
  }

  final own = <List<Object>>[];
  final rawOwn = o['own'] is List ? o['own'] as List : const <Object?>[];
  for (var i = 0; i < rawOwn.length; i++) {
    final w = rawOwn[i];
    if (w is! List || w.length < 4) continue;
    // Old copies have no times: their order stands in (any real deletion is far later).
    final t = w.length >= 5 && w[4] is num ? _int(w[4]) : (legacy ? i + 1 : 0);
    own.add(<Object>['${w[0]}', '${w[1]}', '${w[2]}', '${w[3]}', t]);
  }

  final rs = _int(o['rsize']);
  return _finish({
    'v': 2,
    'm': syncFormat,
    'rv': 3,
    'epoch': _int(o['epoch']),
    'ts': ts,
    'prog': prog,
    'rclean': rclean,
    'rdue': _ints(o['rdue']),
    'rel': rel,
    // A rule time of 0 says nothing (= no time): dropped, so 0 and missing are the same.
    'rt': legacy ? <String, int>{} : (_ints(o['rt'])..removeWhere((_, t) => t == 0)),
    'xp0': xp0,
    'days0': days0,
    'dd': dd,
    'day': day,
    'dn': _int(o['dn']),
    'bestStreak': _int(o['bestStreak']),
    'own': own,
    'odel': legacy ? <String, int>{} : _ints(o['odel']),
    'favt': legacy ? <String, int>{for (final k in (o['fav'] is List ? o['fav'] as List : const <Object?>[])) '$k': 1} : _ints(o['favt']),
    'rsize': const [6, 12, 20].contains(rs) ? rs : 12,
    'voice': o['voice'] != false,
    'anim': o['anim'] != false,
    // Old copies: the settings count as changed when the copy was saved.
    'sett': legacy ? ts : _int(o['sett']),
    'hseen': <String, List<String>>{
      for (final e in _map(o['hseen']).entries)
        if (e.value is List) e.key: [for (final x in e.value as List) '$x'],
    },
    'best': _ints(o['best']),
    'st': _pairs(o['st']),
    'tstat': _pairs(o['tstat']),
  });
}

/// Adds the worked-out fields, applies own-word deletions and dedupes own words.
Json _finish(Json n) {
  final days = Map<String, int>.of(n['days0'] as Map<String, int>);
  var xp = n['xp0'] as int;
  for (final perDay in (n['dd'] as Map<String, Map<String, int>>).values) {
    perDay.forEach((d, x) {
      days[d] = (days[d] ?? 0) + x;
      xp += x;
    });
  }
  final learnt = days.keys.toSet();
  final streak = _runEndingAt(learnt, n['day'] as String);

  final odel = n['odel'] as Map<String, int>;
  final byKey = <String, List<Object>>{};
  for (final w in n['own'] as List<List<Object>>) {
    final k = _ownKey(w);
    final x = byKey[k];
    byKey[k] = x == null ? w : _pick(x, w, (v) => <Comparable>[v[4] as int, canon(v)]);
  }
  final own = byKey.values.where((w) => (w[4] as int) > (odel[w[3]] ?? -1)).toList()
    ..sort((a, b) {
      final c = (a[4] as int).compareTo(b[4] as int);
      return c != 0 ? c : _ownKey(a).compareTo(_ownKey(b));
    });

  // ts never lags behind a change it contains (also for hand-made fixes that forgot it).
  var ts = n['ts'] as int;
  for (final b in (n['prog'] as Map<String, Json>).values) {
    ts = max(ts, _int(b['t']));
  }
  for (final t in (n['rt'] as Map<String, int>).values) {
    ts = max(ts, t);
  }
  for (final t in (n['favt'] as Map<String, int>).values) {
    ts = max(ts, t.abs());
  }
  for (final t in odel.values) {
    ts = max(ts, t);
  }
  for (final w in own) {
    ts = max(ts, w[4] as int);
  }
  ts = max(ts, n['sett'] as int);

  final fav = [
    for (final e in (n['favt'] as Map<String, int>).entries)
      if (e.value > 0) e.key,
  ]..sort();
  n['ts'] = ts;
  n['own'] = own;
  n['xp'] = xp;
  n['days'] = days;
  n['streak'] = streak;
  n['bestStreak'] = max(max(n['bestStreak'] as int, streak), _longestRun(learnt));
  n['fav'] = fav;
  return n;
}

// ---------- merge ----------
/// One copy holding everything of both (see the rules at the top of the file).
Json mergeProgress(Json x, Json y) {
  final a = normalizeProgress(x), b = normalizeProgress(y);
  // An admin reset (higher epoch) replaces everything older.
  final ea = a['epoch'] as int, eb = b['epoch'] as int;
  if (ea != eb) return ea > eb ? a : b;

  Map<String, T> f<T>(Json s, String k) => s[k] as Map<String, T>;

  // Words: the later change wins (old copies without times: higher level, then later due).
  final prog = _byKey<Json>(
    f(a, 'prog'),
    f(b, 'prog'),
    (p, q) => _pick(p, q, (w) => <Comparable>[_int(w['t']), _int(w['b']), _int(w['due']), w['e'] is num ? _int(w['e']) : 100]),
  );

  // Rules: level, repeat time and elements move together, from the copy with the later change.
  final rclean = <String, int>{}, rdue = <String, int>{}, rt = <String, int>{};
  final rel = <String, Map<String, int>>{};
  final ids = <String>{};
  for (final s in [a, b]) {
    for (final k in ['rclean', 'rdue', 'rel', 'rt']) {
      ids.addAll((s[k] as Map<String, Object>).keys);
    }
  }
  for (final id in ids) {
    final w = _pick(a, b, (s) => <Comparable>[
      f<int>(s, 'rt')[id] ?? 0,
      f<int>(s, 'rclean')[id] ?? -1,
      f<int>(s, 'rdue')[id] ?? -1,
      canon(f<Map<String, int>>(s, 'rel')[id]),
    ]);
    final c = f<int>(w, 'rclean')[id], d = f<int>(w, 'rdue')[id], t = f<int>(w, 'rt')[id];
    final r = f<Map<String, int>>(w, 'rel')[id];
    if (c != null) rclean[id] = c;
    if (d != null) rdue[id] = d;
    if (t != null) rt[id] = t;
    if (r != null) rel[id] = Map.of(r);
  }

  final da = a['day'] as String, db = b['day'] as String;
  final day = da.compareTo(db) >= 0 ? da : db;
  final dn = da == db ? max(a['dn'] as int, b['dn'] as int) : (day == da ? a['dn'] : b['dn']) as int;

  final set = _pick(a, b, (s) => <Comparable>[s['sett'] as int, canon([s['rsize'], s['voice'], s['anim']])]);

  return _finish({
    'v': 2,
    'm': syncFormat,
    'rv': 3,
    'epoch': ea,
    'ts': max(a['ts'] as int, b['ts'] as int),
    'prog': prog,
    'rclean': rclean,
    'rdue': rdue,
    'rel': rel,
    'rt': rt,
    'xp0': max(a['xp0'] as int, b['xp0'] as int),
    'days0': _byKey<int>(f(a, 'days0'), f(b, 'days0'), max),
    'dd': _byKey<Map<String, int>>(f(a, 'dd'), f(b, 'dd'), (p, q) => _byKey<int>(p, q, max)),
    'day': day,
    'dn': dn,
    'bestStreak': max(a['bestStreak'] as int, b['bestStreak'] as int),
    'own': <List<Object>>[...a['own'] as List<List<Object>>, ...b['own'] as List<List<Object>>],
    'odel': _byKey<int>(f(a, 'odel'), f(b, 'odel'), max),
    'favt': _byKey<int>(f(a, 'favt'), f(b, 'favt'), (p, q) => _pick(p, q, (v) => <Comparable>[v.abs(), v])),
    'rsize': set['rsize'],
    'voice': set['voice'],
    'anim': set['anim'],
    'sett': set['sett'],
    'hseen': _byKey<List<String>>(f(a, 'hseen'), f(b, 'hseen'), (p, q) => _pick(p, q, (l) => <Comparable>[l.length, canon(l)])),
    'best': _byKey<int>(f(a, 'best'), f(b, 'best'), max),
    'st': _byKey<List<int>>(f(a, 'st'), f(b, 'st'), _pairMax),
    'tstat': _byKey<List<int>>(f(a, 'tstat'), f(b, 'tstat'), _pairMax),
  });
}
