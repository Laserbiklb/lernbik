import 'package:material_ui/material_ui.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/fx.dart';
import 'package:lernbik/learn/data.dart';
import 'package:lernbik/learn/progress.dart';
import 'package:lernbik/learn/round.dart';

void main() {
  testWidgets('typo gives a second try; small letters are remarked', (t) async {
    await t.binding.setSurfaceSize(const Size(420, 1400));
    Fx.on = false;
    await t.runAsync(LearnData.load);
    Word.lang = 'ru';
    final w = Word('der', 'Bahnhof', 'вокзал', 'A1 · 9');
    final p = Progress()..voice = false;
    p.prog[w.k] = Box(2, 0);
    await t.pumpWidget(MaterialApp(home: RoundScreen(p: p, pool: [w], mode: 'rev', lang: 'ru')));
    await t.pumpAndSettle();
    Future<void> tap(String s) async {
      await t.tap(find.text(s).last);
      await t.pumpAndSettle();
    }

    // Walk through the earlier games until the text field shows.
    for (var i = 0; i < 12 && find.byType(TextField).evaluate().isEmpty; i++) {
      for (final s in ['ДАЛЬШЕ', 'ПОНЯТНО, К ЗАДАНИЯМ', 'der', w.k]) {
        if (find.text(s).evaluate().isNotEmpty) {
          await tap(s);
          break;
        }
      }
    }
    if (find.byType(TextField).evaluate().isEmpty) {
      // ignore: avoid_print
      print(t.widgetList<Text>(find.byType(Text)).map((x) => x.data ?? x.textSpan?.toPlainText()).toList());
    }
    expect(find.byType(TextField), findsOneWidget);

    await t.enterText(find.byType(TextField), 'der Banhhof');
    await tap('ПРОВЕРИТЬ');
    expect(find.textContaining('Опечатка в одной букве'), findsOneWidget);
    expect(find.textContaining('Мимо'), findsNothing);

    await t.enterText(find.byType(TextField), 'der bahnhof');
    await tap('ПРОВЕРИТЬ');
    expect(find.textContaining('Верно', findRichText: true), findsOneWidget);
    expect(find.textContaining('Существительные пишутся с большой буквы: der Bahnhof'), findsOneWidget);
    expect(p.prog[w.k]!.b, 2); // not applied yet, and no miss recorded
  });

  testWidgets('a second typo is a mistake', (t) async {
    await t.binding.setSurfaceSize(const Size(420, 1400));
    Fx.on = false;
    await t.runAsync(LearnData.load);
    Word.lang = 'ru';
    final w = Word('', 'einkaufen', 'делать покупки', 'A1 · 5');
    final p = Progress()..voice = false;
    p.prog[w.k] = Box(2, 0);
    await t.pumpWidget(MaterialApp(home: RoundScreen(p: p, pool: [w], mode: 'rev', lang: 'ru')));
    await t.pumpAndSettle();
    for (var i = 0; i < 12 && find.byType(TextField).evaluate().isEmpty; i++) {
      for (final s in ['ДАЛЬШЕ', 'ПОНЯТНО, К ЗАДАНИЯМ', w.k]) {
        if (find.text(s).evaluate().isNotEmpty) {
          await t.tap(find.text(s).last);
          await t.pumpAndSettle();
          break;
        }
      }
    }
    await t.enterText(find.byType(TextField), 'einkaufn');
    await t.tap(find.text('ПРОВЕРИТЬ'));
    await t.pumpAndSettle();
    expect(find.textContaining('Опечатка'), findsOneWidget);
    await t.enterText(find.byType(TextField), 'einkafen');
    await t.tap(find.text('ПРОВЕРИТЬ'));
    await t.pumpAndSettle();
    expect(find.textContaining('Мимо', findRichText: true), findsOneWidget);
  });

  testWidgets('a new word is guessed first; a wrong guess is no mistake', (t) async {
    await t.binding.setSurfaceSize(const Size(420, 1400));
    Fx.on = false;
    await t.runAsync(LearnData.load);
    Word.lang = 'ru';
    final w = LearnData.i.words.firstWhere((x) => x.d == 'Zeitung');
    final p = Progress()..voice = false;
    await t.pumpWidget(MaterialApp(home: RoundScreen(p: p, pool: [w], mode: 'new', lang: 'ru')));
    await t.pumpAndSettle();
    expect(find.text('Новое слово — попробуйте угадать'), findsOneWidget); // no intro list
    // Tap a wrong translation.
    final wrong = t.widgetList<Text>(find.byType(Text)).map((x) => x.data).whereType<String>().firstWhere((x) => RegExp(r'^[а-яё]').hasMatch(x) && x != w.r && !x.startsWith('выб'));
    await t.tap(find.text(wrong).last);
    await t.pumpAndSettle();
    expect(find.textContaining('Запомните', findRichText: true), findsOneWidget);
    expect(find.textContaining('Мимо', findRichText: true), findsNothing);
    expect(find.textContaining('Слова на -ung — всегда die'), findsOneWidget);
    await t.tap(find.text('ДАЛЬШЕ'));
    await t.pumpAndSettle();
    // The word comes again; now it is a normal question.
    expect(find.text('Новое слово — попробуйте угадать'), findsNothing);
    await t.tap(find.text(w.r).last);
    await t.pumpAndSettle();
    expect(find.textContaining('Верно', findRichText: true), findsOneWidget);
  });

  test('ease stretches and shortens the intervals', () {
    final p = Progress();
    final a = Word('', 'leicht', 'лёгкий', 'A1 · 1'), b = Word('', 'schwer', 'тяжёлый', 'A1 · 1');
    for (var i = 0; i < 4; i++) {
      p.applyRound([a, b], {if (i < 2) b.k}, 0, 0);
    }
    expect(p.prog[a.k]!.e, 160);
    expect(p.prog[b.k]!.e, 80);
    expect(p.prog[a.k]!.b, 4);
    final now = DateTime.now().millisecondsSinceEpoch;
    expect((p.prog[a.k]!.due - now) / iv[4].inMilliseconds, closeTo(1.6, .01));
    expect((p.prog[b.k]!.due - now) / iv[p.prog[b.k]!.b].inMilliseconds, closeTo(.8, .01));
  });
}
