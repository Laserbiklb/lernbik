import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/learn/data.dart';
import 'package:lernbik/learn/progress.dart';
import 'package:lernbik/learn/tasks.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  test('handwritten rules are well-formed', () async {
    await LearnData.load();
    final problems = <String>[];
    for (final r in LearnData.i.rules.where((r) => r.hand != null)) {
      final h = r.hand!;
      void bad(String s) => problems.add('${r.id}: $s');
      if (h.tasks.length < 50) bad('only ${h.tasks.length} tasks');
      final text = '${r.b('de')} ${r.ex}'.replaceAll(RegExp('<[^>]*>'), ' ');
      for (final l in h.els.keys) {
        if (!wordIn(elementWord(l), text)) bad('part "$l" is not in the rule text');
        for (final lang in ['ru', 'de', 'en']) {
          if ((h.els[l]![lang] ?? '').isEmpty) bad('part "$l" has no $lang note');
        }
        final n = h.tasks.where((t) => t.el == l).length;
        if (n < 5) bad('part "$l" has only $n tasks');
      }
      for (final lang in ['ru', 'de', 'en']) {
        if ((h.body[lang] ?? '').isEmpty) bad('no $lang explanation');
      }
      final ids = <String>{}, sentences = <String>{};
      for (final t in h.tasks) {
        final w = '${t.id} (${t.kind})';
        if (!ids.add(t.id)) bad('$w: id twice');
        if (!h.els.containsKey(t.el)) bad('$w: unknown part ${t.el}');
        if ((t.tr['ru'] ?? '').isEmpty || (t.tr['en'] ?? '').isEmpty) bad('$w: translation missing');
        final s = t.kind == 'order' ? t.answer : t.text;
        if (!sentences.add(s.toLowerCase())) bad('$w: same sentence twice: $s');
        switch (t.kind) {
          case 'pick':
            if ('___'.allMatches(t.text).length > 1) bad('$w: more than one ___');
            if (t.wrong.length < 2 || t.wrong.contains(t.answer) || t.wrong.toSet().length != t.wrong.length) bad('$w: options');
          case 'type':
            if ('___'.allMatches(t.text).length != 1) bad('$w: needs one ___');
          case 'order':
            final n = t.answer.split(RegExp(r'\s+')).length;
            if (n < 3 || n > 9) bad('$w: $n words to order');
            for (final a in t.alts) {
              final x = (a.toLowerCase().replaceAll(RegExp(r'[.,!?]'), '').split(' ')..sort()).join(' ');
              final y = (t.answer.toLowerCase().replaceAll(RegExp(r'[.,!?]'), '').split(' ')..sort()).join(' ');
              if (x != y) bad('$w: alternative "$a" has other words');
            }
          case 'error':
            final toks = t.text.split(RegExp(r'\s+')).map((x) => x.replaceAll(RegExp(r'[.,!?]'), '')).toList();
            if (t.wrong.length != 1 || toks.where((x) => x == t.wrong.first).length != 1) bad('$w: the wrong word must be there once');
          default:
            bad('$w: unknown kind');
        }
        // Builds into a task in every language.
        for (final lang in ['ru', 'de', 'en']) {
          final x = handTask(h, t, lang);
          if (x.why.isEmpty) bad('$w: no explanation in $lang');
        }
      }
    }
    expect(problems, isEmpty, reason: problems.join('\n'));
  });

  test('handwritten runs: no repeats until the bank is used up, weakest parts first', () async {
    await LearnData.load();
    for (final r in LearnData.i.rules.where((r) => r.hand != null)) {
      final p = Progress();
      final h = r.hand!;
      final seen = <String>{};
      // (one run less than the bank allows: a run never takes the same sentence twice)
      final runs = h.tasks.length ~/ 6 - 1;
      for (var i = 0; i < runs; i++) {
        final ts = tasksForRule(r, 'ru', got: p.rel[r.id], recent: p.hseen[r.id] ?? const []);
        expect(ts.length, 6);
        for (final t in ts) {
          expect(seen.add(t.hid), isTrue, reason: '${r.id}: task ${t.hid} repeated in run ${i + 1}');
        }
        p.markSeen(r.id, ts.map((t) => t.hid));
        p.recordElements(r.id, [for (final t in ts) (elementOf(t), true)]);
      }
      expect(p.ruleCovered(r.id), isTrue);
      // A missed part comes first in the next run.
      final el = h.els.keys.first;
      p.recordElements(r.id, [(handEl(el), false)]);
      final next = tasksForRule(r, 'ru', got: p.rel[r.id], recent: p.hseen[r.id] ?? const []);
      expect(next.map(elementOf), contains(handEl(el)));
    }
  });
}
