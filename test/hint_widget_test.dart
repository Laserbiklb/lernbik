import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/fx.dart';
import 'package:lernbik/learn/data.dart';
import 'package:lernbik/learn/exercise.dart';
import 'package:lernbik/learn/progress.dart';
import 'package:lernbik/learn/tasks.dart';
import 'package:material_ui/material_ui.dart';

void main() {
  testWidgets('the translation of a handmade task is a hint', (t) async {
    await t.binding.setSurfaceSize(const Size(420, 1400));
    Fx.on = false;
    await t.runAsync(LearnData.load);
    final r = LearnData.i.rules.firstWhere((r) => r.hand != null);
    final h = r.hand!.tasks.firstWhere((x) => x.kind == 'pick');
    final task = handTask(r.hand!, h, 'ru');
    await t.pumpWidget(MaterialApp(home: ExerciseScreen(title: 'x', lang: 'ru', p: Progress()..voice = false, make: () => [task])));
    await t.pumpAndSettle();
    expect(find.text(h.tr['ru']!), findsNothing);
    await t.tap(find.text('Подсказка: перевод'));
    await t.pumpAndSettle();
    expect(find.text(h.tr['ru']!), findsOneWidget);
  });
}
