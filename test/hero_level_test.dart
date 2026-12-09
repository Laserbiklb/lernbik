import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/learn/data.dart';
import 'package:lernbik/learn/level.dart';
import 'package:lernbik/learn/progress.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();

  test('hero level: first levels quick, then a bit dearer', () {
    expect(heroLevel(0), (1, 0, 20));
    expect(heroLevel(19).$1, 1);
    expect(heroLevel(20), (2, 0, 35));
    expect(heroLevel(55).$1, 3);
    expect(levelCost(10), greaterThan(levelCost(2)));
  });

  test('streak days are filled in backwards, best streak kept', () {
    final p = Progress();
    final y = DateTime.now().subtract(const Duration(days: 1));
    p.loadJson({'streak': 3, 'day': dayStr(y), 'xp': 100});
    expect(p.days.length, 3);
    expect(p.days[dayStr(y)], 0);
    expect(p.days[dayStr(y.subtract(const Duration(days: 2)))], 0);
    expect(p.bestStreak, 3);
    p.addXp(12);
    expect(p.days[dayStr(DateTime.now())], 12);
    expect(p.liveStreak, 4);
    expect(p.bestStreak, 4);
  });

  test('harder words give more XP; answers are counted', () async {
    await LearnData.load();
    final d = LearnData.i;
    final easy = d.words.firstWhere((w) => d.wordDiff(w.k) == 1);
    final hard = d.words.firstWhere((w) => d.wordDiff(w.k) == 3);
    final p = Progress();
    expect(p.applyRound([easy], {}, 10, 0), 10);
    expect(p.applyRound([hard], {hard.k}, 10, 0), 20);
    expect(p.st[easy.k], [1, 0]);
    expect(p.st[hard.k], [0, 1]);
    expect(d.wdiff.length, greaterThan(800));
  });

  test('language estimate: by what is known, from any chapter', () async {
    await LearnData.load();
    final d = LearnData.i;
    final p = Progress();
    expect(langEstimate(p).stage.cefr, 'A0');
    expect(langEstimate(p).next!.name('ru'), 'начальный A1');
    // Solid A2 words count towards A1 too.
    final a2 = d.words.where((w) => w.level == 'A2').toList();
    for (final w in a2.take(400)) {
      p.prog[w.k] = Box(5, 0);
    }
    final e = langEstimate(p);
    expect(e.stage.cefr, 'A1');
    expect(e.stage.step, 1, reason: 'words alone, no rules: (400/876 + 0)/2 ≈ 23%');
    expect(e.words, 400);
    // Everything solid → solid A2, nothing next.
    for (final w in d.words) {
      p.prog[w.k] = Box(5, 0);
    }
    for (final r in d.rules) {
      p.rclean[r.id] = 5;
      p.rdue[r.id] = 0;
      p.rel[r.id] = {for (final e in (Progress.ruleElements?.call(r.id) ?? const <String>[])) e: 2};
    }
    final top = langEstimate(p);
    expect(top.stage.name('ru'), 'уверенный A2');
    expect(top.next, isNull);
    // "know" (level 2) counts half: all words and rules at level 2 → plain A1, not solid.
    final q = Progress();
    for (final w in d.words.where((w) => w.level == 'A1')) {
      q.prog[w.k] = Box(2, 0);
    }
    for (final r in d.book['A1']!.expand((c) => c.rules)) {
      q.rclean[r.id] = 2;
      q.rdue[r.id] = 0;
    }
    expect(langEstimate(q).stage.name('ru'), 'A1');
  });
}
