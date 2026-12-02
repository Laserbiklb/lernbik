import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/learn/data.dart';
import 'package:lernbik/learn/wordinfo.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  test('hints and parts', () async {
    await LearnData.load();
    Word.lang = 'ru';
    final ws = LearnData.i.words;
    var hints = 0, parts = 0;
    final nouns = ws.where((w) => w.a.isNotEmpty).length;
    final ph = <String>[], pp = <String>[];
    for (final w in ws) {
      final h = articleHint(w, 'ru');
      final p = partsOf(w);
      if (h != null) {
        hints++;
        if (hints % 9 == 0) ph.add('${w.a} ${w.d}: $h');
      }
      if (p != null) {
        parts++;
        pp.add(p);
      }
    }
    // ignore: avoid_print
    print('hints $hints of $nouns nouns; parts $parts\n${ph.take(45).join('\n')}\n---\n${pp.join(' | ')}');
    Word f(String d) => ws.firstWhere((w) => w.d == d);
    expect(articleHint(f('Zeitung'), 'ru'), contains('-ung'));
    expect(articleHint(f('Termin'), 'ru'), isNull);
    expect(partsOf(f('einkaufen')), 'einkaufen = ein- + kaufen (покупать)');
  });
}
