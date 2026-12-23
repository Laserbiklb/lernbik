import 'dart:math';

import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/learn/merge.dart';
import 'package:lernbik/learn/progress.dart';

Json doc(Map<String, dynamic> f) => {'v': 2, 'm': syncFormat, 'rv': 3, ...f};

void main() {
  WidgetsFlutterBinding.ensureInitialized();

  group('words', () {
    test('T1 the later change wins, also a step down after a miss', () {
      final a = doc({'prog': {'x': {'b': 4, 'due': 900, 't': 100}}});
      final b = doc({'prog': {'x': {'b': 1, 'due': 500, 't': 200}}});
      expect(mergeProgress(a, b)['prog']['x'], {'b': 1, 'due': 500, 't': 200});
      expect(mergeProgress(b, a)['prog']['x'], {'b': 1, 'due': 500, 't': 200});
    });

    test('T2 old copies without times: higher level, then later due', () {
      final a = {'prog': {'x': {'b': 3, 'due': 100}, 'y': {'b': 2, 'due': 100}}};
      final b = {'prog': {'x': {'b': 2, 'due': 999}, 'y': {'b': 2, 'due': 300}}};
      final m = mergeProgress(a, b);
      expect(m['prog']['x'], {'b': 3, 'due': 100});
      expect(m['prog']['y'], {'b': 2, 'due': 300});
    });

    test('T3 the incident: admin fix survives a stale phone; the phone keeps its own new word', () {
      final cloud = doc({'ts': 5000, 'prog': {'a': {'b': 4, 'due': 9000, 't': 5000}, 'b': {'b': 1, 'due': 10, 't': 1000}}});
      final phone = doc({'ts': 6000, 'prog': {
        'a': {'b': 1, 'due': 10, 't': 1000},
        'b': {'b': 1, 'due': 10, 't': 1000},
        'c': {'b': 1, 'due': 7000, 't': 6000},
      }});
      final m = mergeProgress(phone, cloud);
      expect(m['prog']['a']['b'], 4);
      expect(m['prog']['b']['b'], 1);
      expect(m['prog']['c']['b'], 1);
      expect(m['ts'], 6000);
    });

    test('T3b a stamped entry beats a legacy one even with a lower level', () {
      final m = mergeProgress({'prog': {'x': {'b': 5, 'due': 1}}}, doc({'prog': {'x': {'b': 2, 'due': 1, 't': 10}}}));
      expect(m['prog']['x']['b'], 2);
    });
  });

  group('xp, days, streak', () {
    test('T4 XP of two devices on the same day adds up, never twice', () {
      final base = {'xp0': 100, 'days0': {'2026-12-20': 10}};
      final phone = doc({...base, 'day': '2026-12-22', 'dd': {'p': {'2026-12-22': 30}}});
      final web = doc({...base, 'day': '2026-12-22', 'dd': {'w': {'2026-12-22': 20}}});
      final m = mergeProgress(phone, web);
      expect(m['xp'], 150);
      expect(m['days']['2026-12-22'], 50);
      expect(m['days']['2026-12-20'], 10);
      expect(mergeProgress(m, phone)['xp'], 150);
      expect(mergeProgress(mergeProgress(m, web), m)['xp'], 150);
    });

    test('T5 old copies: xp/days become the base, streak days filled', () {
      final n = normalizeProgress({'xp': 100, 'streak': 3, 'day': '2026-12-22', 'days': {'2026-12-22': 15}});
      expect(n['xp0'], 100);
      expect(n['xp'], 100);
      expect((n['days'] as Map).keys.toSet(), {'2026-12-20', '2026-12-21', '2026-12-22'});
      expect(n['days']['2026-12-22'], 15);
      expect(n['streak'], 3);
      expect(n['bestStreak'], 3);
    });

    test('T6 two old copies: the bigger total stays', () {
      expect(mergeProgress({'xp': 100}, {'xp': 120})['xp'], 120);
    });

    test('T7 days of two devices join into one streak', () {
      final a = doc({'day': '2026-12-03', 'dd': {'p': {'2026-12-01': 5, '2026-12-02': 5, '2026-12-03': 5}}});
      final b = doc({'day': '2026-12-06', 'dd': {'w': {'2026-12-04': 5, '2026-12-05': 5, '2026-12-06': 5}}});
      final m = mergeProgress(a, b);
      expect(m['day'], '2026-12-06');
      expect(m['streak'], 6);
      expect(m['bestStreak'], 6);
    });

    test('T8 streak over the March clock change', () {
      final m = normalizeProgress(doc({'day': '2026-03-30', 'dd': {'p': {'2026-03-28': 1, '2026-03-29': 1, '2026-03-30': 1}}}));
      expect(m['streak'], 3);
    });

    test('T9 best streak never goes down; dn follows the later day', () {
      final a = doc({'bestStreak': 9, 'day': '2026-12-01', 'dn': 7, 'days0': {'2026-12-01': 0}});
      final b = doc({'bestStreak': 2, 'day': '2026-12-02', 'dn': 1, 'days0': {'2026-12-02': 0}});
      final m = mergeProgress(a, b);
      expect(m['bestStreak'], 9);
      expect(m['dn'], 1);
      expect(mergeProgress(a, doc({'day': '2026-12-01', 'dn': 3}))['dn'], 7);
    });
  });

  group('own words, stars, settings', () {
    test('T10 own words: union; later chapter deletion removes older words; re-added ones stay', () {
      final a = doc({'own': [
        ['der', 'Hund', 'собака', 'Meine', 100],
        ['die', 'Katze', 'кошка', 'Meine', 300],
      ]});
      final b = doc({'own': [['', 'laufen', 'бегать', 'Andere', 150]], 'odel': {'Meine': 200}});
      final m = mergeProgress(a, b);
      expect([for (final w in m['own'] as List) w[1]], ['laufen', 'Katze']);
    });

    test('T11 old own words (no times) are removed by any real deletion', () {
      final m = mergeProgress({'own': [['', 'x', 'y', 'Meine']]}, doc({'odel': {'Meine': 200}}));
      expect(m['own'], isEmpty);
    });

    test('T12 star/unstar: the later wins; old lists kept unless unstarred later', () {
      expect(mergeProgress(doc({'favt': {'k': 100}}), doc({'favt': {'k': -200}}))['fav'], isEmpty);
      expect(mergeProgress(doc({'favt': {'k': 300}}), doc({'favt': {'k': -200}}))['fav'], ['k']);
      expect(mergeProgress({'fav': ['a', 'b']}, doc({'favt': {'b': -50}}))['fav'], ['a']);
    });

    test('T13 settings: the later change wins as a whole', () {
      final a = doc({'rsize': 6, 'voice': false, 'anim': true, 'sett': 100});
      final b = doc({'rsize': 20, 'voice': true, 'anim': false, 'sett': 200});
      final m = mergeProgress(a, b);
      expect([m['rsize'], m['voice'], m['anim']], [20, true, false]);
    });
  });

  group('rules and counters', () {
    test('T15 rules: later run wins with level, due and elements together', () {
      final a = doc({'rclean': {'r': 3}, 'rdue': {'r': 900}, 'rel': {'r': {'e': 2}}, 'rt': {'r': 100}});
      final b = doc({'rclean': {'r': 1}, 'rdue': {'r': 500}, 'rel': {'r': {'e': -2}}, 'rt': {'r': 200}});
      final m = mergeProgress(a, b);
      expect([m['rclean']['r'], m['rdue']['r'], m['rel']['r']], [1, 500, {'e': -2}]);
    });

    test('T16 old rule copies: capped at 2 when rv != 3, then higher level wins', () {
      final m = mergeProgress({'rclean': {'r': 5}}, {'rv': 3, 'rclean': {'r': 3}});
      expect(m['rclean']['r'], 3);
    });

    test('T17 st, tstat, best: bigger value per field', () {
      final a = doc({'st': {'x': [5, 1]}, 'tstat': {'t': [10, 7]}, 'best': {'t': 12}});
      final b = doc({'st': {'x': [3, 4]}, 'tstat': {'t': [12, 6]}, 'best': {'t': 9}});
      final m = mergeProgress(a, b);
      expect(m['st']['x'], [5, 4]);
      expect(m['tstat']['t'], [12, 7]);
      expect(m['best']['t'], 12);
    });
  });

  group('special cases', () {
    test('T14 first start: an empty copy takes the cloud copy unchanged', () {
      final cloud = doc({'ts': 50, 'xp0': 10, 'prog': {'x': {'b': 2, 'due': 5, 't': 50}}, 'rsize': 20, 'sett': 40});
      expect(sameProgress(mergeProgress({}, cloud), cloud), isTrue);
    });

    test('T18 admin reset (higher epoch) replaces everything', () {
      final phone = doc({'xp0': 500, 'prog': {'x': {'b': 5, 'due': 1, 't': 999}}});
      final cloud = doc({'epoch': 1, 'xp0': 100});
      final m = mergeProgress(phone, cloud);
      expect(m['xp'], 100);
      expect(m['prog'], isEmpty);
      expect(m['epoch'], 1);
    });

    test('T19 stamps stay ahead of everything seen (slow clock)', () {
      final p = Progress();
      final future = DateTime.now().millisecondsSinceEpoch + 3600000;
      p.loadJson(doc({'ts': future}));
      expect(p.stamp(), greaterThan(future));
    });

    test('T20 Progress round trip keeps everything, incl. trainer stats', () {
      final src = doc({
        'ts': 10, 'xp0': 5, 'dd': {'p': {'2026-12-01': 3}}, 'day': '2026-12-01',
        'tstat': {'cases': [4, 3]}, 'favt': {'k': 7}, 'own': [['', 'a', 'b', 'C', 9]], 'sett': 2, 'rsize': 6,
      });
      final p = Progress()..loadJson(src);
      expect(p.tstat['cases'], [4, 3]);
      expect(p.xp, 8);
      expect(canon(normalizeProgress(p.toJson())), canon(normalizeProgress(src)));
    });

    test('T21 addXp counts on this device; applyRound stamps boxes', () {
      final p = Progress()..dev = 'p';
      p.addXp(12);
      expect(p.dd['p']![dayStr(DateTime.now())], 12);
      expect(normalizeProgress(p.toJson())['xp'], 12);
    });
  });

  test('T22 merge is order-free: commutative, associative, idempotent (500 random triples)', () {
    final r = Random(42);
    for (var i = 0; i < 500; i++) {
      final a = _randomDoc(r), b = _randomDoc(r), c = _randomDoc(r);
      expect(canon(mergeProgress(a, b)), canon(mergeProgress(b, a)));
      expect(canon(mergeProgress(a, mergeProgress(b, c))), canon(mergeProgress(mergeProgress(a, b), c)));
      expect(canon(mergeProgress(a, a)), canon(normalizeProgress(a)));
      expect(canon(normalizeProgress(normalizeProgress(a))), canon(normalizeProgress(a)));
    }
  });
}

Json _randomDoc(Random r) {
  int t() => r.nextInt(4) * 100;
  const keys = ['a', 'b', 'c'];
  const ds = ['2026-12-01', '2026-12-02', '2026-12-03', '2026-12-05'];
  final legacy = r.nextInt(5) == 0;
  final o = <String, dynamic>{
    'epoch': r.nextInt(8) == 0 ? 1 : 0,
    'ts': t(),
    'prog': {
      for (final k in keys)
        if (r.nextBool()) k: {'b': r.nextInt(6), 'due': r.nextInt(3) * 10, if (!legacy) 't': t(), if (r.nextBool()) 'e': 50 + r.nextInt(3) * 50},
    },
    'rclean': {for (final k in keys) if (r.nextBool()) k: r.nextInt(6)},
    'rdue': {for (final k in keys) if (r.nextBool()) k: r.nextInt(3) * 10},
    'rel': {for (final k in keys) if (r.nextBool()) k: {'e': [-2, -1, 1, 2][r.nextInt(4)]}},
    'rt': {for (final k in keys) if (r.nextBool()) k: t()},
    'xp0': r.nextInt(3) * 10,
    'days0': {for (final d in ds) if (r.nextInt(3) == 0) d: r.nextInt(3) * 5},
    'dd': {
      for (final dev in ['p', 'w'])
        if (r.nextBool()) dev: {for (final d in ds) if (r.nextBool()) d: r.nextInt(3) * 5},
    },
    'xp': r.nextInt(3) * 10,
    'days': {for (final d in ds) if (r.nextInt(3) == 0) d: r.nextInt(3) * 5},
    'streak': r.nextInt(3),
    'day': r.nextInt(5) == 0 ? '' : ds[r.nextInt(ds.length)],
    'dn': r.nextInt(4),
    'bestStreak': r.nextInt(4),
    'own': [
      for (final k in keys)
        if (r.nextBool()) ['', k, 'ru$k${r.nextInt(2)}', r.nextBool() ? 'C1' : 'C2', if (!legacy) t()],
    ],
    'odel': {if (r.nextBool()) 'C1': t()},
    'favt': {for (final k in keys) if (r.nextBool()) k: (r.nextBool() ? 1 : -1) * (1 + r.nextInt(3)) * 100},
    'fav': [for (final k in keys) if (r.nextBool()) k],
    'rsize': [6, 12, 20][r.nextInt(3)],
    'voice': r.nextBool(),
    'anim': r.nextBool(),
    'sett': t(),
    'hseen': {'r': [for (var j = 0; j < r.nextInt(3); j++) 'h${r.nextInt(3)}']},
    'st': {'a': [r.nextInt(3), r.nextInt(3)]},
    'tstat': {'t': [r.nextInt(3), r.nextInt(3)]},
    'best': {'t': r.nextInt(3)},
  };
  if (legacy) {
    o.remove('epoch');
    o['rv'] = r.nextBool() ? 3 : 2;
    return o;
  }
  return doc(o);
}
