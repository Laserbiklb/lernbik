import 'package:material_ui/material_ui.dart';

import 'i18n.dart';
import 'learn/level.dart';
import 'learn/progress.dart';
import 'store.dart';
import 'theme.dart';

const _flame = Color(0xFFFF8A00);

/// Hero level, language estimate, streak record and the flame calendar.
class LevelScreen extends StatefulWidget {
  final AppState s;
  const LevelScreen({super.key, required this.s});
  @override
  State<LevelScreen> createState() => _LevelScreenState();
}

class _LevelScreenState extends State<LevelScreen> {
  late DateTime month = DateTime(DateTime.now().year, DateTime.now().month);
  String l(String de, String ru, String en) => l3(widget.s.lang, de, ru, en);

  @override
  Widget build(BuildContext context) => ListenableBuilder(
    listenable: widget.s.learn,
    builder: (context, _) {
      final p = widget.s.learn;
      final (lv, into, need) = heroLevel(p.xp);
      final e = langEstimate(p);
      final lang = widget.s.lang;
      return SubPage(
        title: l('Niveau', 'Уровень', 'Level'),
        children: [
          // ---- language estimate ----
          Panel(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(l('DEIN SPRACHNIVEAU (UNGEFÄHR)', 'ТВОЙ УРОВЕНЬ ЯЗЫКА (ПРИМЕРНО)', 'YOUR LANGUAGE LEVEL (ROUGHLY)'), style: L.h(13, L.muted).copyWith(letterSpacing: 1.4)),
                const SizedBox(height: 6),
                Text(e.stage.name(lang), style: L.h(34, L.das).copyWith(shadows: L.glow(L.das, 12, .6))),
                const SizedBox(height: 8),
                Bar(e.share, color: L.das, width: double.infinity, height: 7),
                const SizedBox(height: 8),
                Text(
                  e.next == null
                      ? l('Ganzer Stoff von A1 und A2 – bald kommt B1.', 'Весь материал A1 и A2 — скоро появится B1.', 'All of A1 and A2 – B1 is coming soon.')
                      : '${l('Noch', 'Ещё', 'Another')} ${(e.missing * 100).ceil()}% ${l('bis', 'до', 'to')} ${e.next!.name(lang, to: true)}',
                  style: L.b(14),
                ),
                const SizedBox(height: 12),
                _count(l('Wörter', 'Слова', 'Words'), e.words, e.wordsGoal, L.der),
                const SizedBox(height: 8),
                _count(l('Regeln', 'Правила', 'Rules'), e.rules, e.rulesGoal, L.die),
                const SizedBox(height: 10),
                Text(
                  l(
                    'Zählt, was du kannst – egal aus welchem Kapitel. Wörter und Regeln zählen ab Stufe 2 („kann“), je fester, desto mehr. Bald kommt eine Prüfung, die das Niveau bestätigt.',
                    'Считается то, что ты знаешь, из любой главы. Слова и правила идут в зачёт со ступени 2 («знаю»), чем прочнее — тем больше. Позже появится экзамен, который подтвердит уровень.',
                    'Counts what you know, from any chapter. Words and rules count from level 2 (“know”), the more solid the more. An exam to confirm the level comes later.',
                  ),
                  style: L.t(12, c: L.muted),
                ),
              ],
            ),
          ),
          // ---- hero level & streak ----
          Row(
            children: [
              Expanded(
                child: Panel(
                  padding: const EdgeInsets.all(14),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text('${l('Stufe', 'Уровень', 'Level')} $lv', style: L.h(24, L.sign)),
                      const SizedBox(height: 6),
                      Bar(into / need, color: L.sign, width: double.infinity, height: 6),
                      const SizedBox(height: 6),
                      Text('$into / $need XP ${l('bis', 'до', 'to')} ${lv + 1}', style: L.t(12, c: L.muted)),
                    ],
                  ),
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Panel(
                  padding: const EdgeInsets.all(14),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          const Icon(Icons.local_fire_department, size: 22, color: _flame),
                          Text(' ${p.liveStreak}', style: L.h(24, L.fire)),
                        ],
                      ),
                      const SizedBox(height: 6),
                      Text('${l('Rekord', 'Рекорд', 'Best')}: ${p.bestStreak} ${l('Tage', 'дн.', 'days')}', style: L.t(12, c: L.muted)),
                      Text('${p.xp} XP ${l('gesamt', 'всего', 'total')}', style: L.t(12, c: L.muted)),
                    ],
                  ),
                ),
              ),
            ],
          ),
          _calendar(p),
        ],
      );
    },
  );

  Widget _count(String label, int n, int goal, Color c) => Row(
    children: [
      SizedBox(width: 72, child: Text(label, style: L.b(13))),
      Expanded(child: Bar(goal == 0 ? 0 : n / goal, color: c, width: double.infinity)),
      const SizedBox(width: 10),
      Text('$n / $goal', style: L.b(13, c)),
    ],
  );

  Widget _calendar(Progress p) {
    final lang = widget.s.lang;
    final first = month;
    final days = DateUtils.getDaysInMonth(first.year, first.month);
    final lead = (first.weekday + 6) % 7; // Monday first
    final now = DateTime.now();
    final thisMonth = DateTime(now.year, now.month);
    final monthXp = [for (var d = 1; d <= days; d++) p.days[dayStr(DateTime(first.year, first.month, d))] ?? 0].fold<int>(0, (a, b) => a + b);
    final learnt = [for (var d = 1; d <= days; d++) p.days.containsKey(dayStr(DateTime(first.year, first.month, d)))].where((x) => x).length;
    final names = switch (lang) {
      'de' => ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'],
      'en' => ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'],
      _ => ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'],
    };
    final mNames = switch (lang) {
      'de' => ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'],
      'en' => ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
      _ => ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь'],
    };
    return Panel(
      padding: const EdgeInsets.fromLTRB(12, 8, 12, 14),
      child: Column(
        children: [
          Row(
            children: [
              IconButton(
                icon: const Icon(Icons.chevron_left, color: L.muted),
                onPressed: () => setState(() => month = DateTime(month.year, month.month - 1)),
              ),
              Expanded(
                child: Column(
                  children: [
                    Text('${mNames[first.month - 1]} ${first.year}', style: L.h(20)),
                    Text('$learnt ${l('Tage', 'дн.', 'days')} · $monthXp XP', style: L.t(12, c: L.muted)),
                  ],
                ),
              ),
              IconButton(
                icon: Icon(Icons.chevron_right, color: first == thisMonth ? L.line2 : L.muted),
                onPressed: first == thisMonth ? null : () => setState(() => month = DateTime(month.year, month.month + 1)),
              ),
            ],
          ),
          const SizedBox(height: 6),
          Row(children: [for (final n in names) Expanded(child: Center(child: Text(n, style: L.t(11, c: L.muted))))]),
          const SizedBox(height: 4),
          for (var row = 0; row * 7 < lead + days; row++)
            Row(
              children: [
                for (var col = 0; col < 7; col++)
                  Expanded(
                    child: () {
                      final d = row * 7 + col - lead + 1;
                      if (d < 1 || d > days) return const SizedBox(height: 54);
                      final date = DateTime(first.year, first.month, d);
                      final key = dayStr(date);
                      final xp = p.days[key];
                      final today = key == dayStr(now);
                      return _DayCell(day: d, xp: xp, today: today);
                    }(),
                  ),
              ],
            ),
          const SizedBox(height: 6),
          Text(
            l('Je heller die Flamme, desto mehr XP an dem Tag.', 'Чем ярче огонёк, тем больше опыта за день.', 'The brighter the flame, the more XP that day.'),
            style: L.t(11, c: L.muted),
          ),
        ],
      ),
    );
  }
}

class _DayCell extends StatelessWidget {
  final int day;
  final int? xp; // null: no learning that day; 0: learnt, XP unknown (before days were counted)
  final bool today;
  const _DayCell({required this.day, required this.xp, required this.today});

  @override
  Widget build(BuildContext context) {
    final on = xp != null;
    // Brightness by XP: a little (≤ 20) is dim, 100+ is full.
    final v = !on ? 0.0 : (xp == 0 ? .5 : (.35 + (xp! / 100).clamp(0.0, 1.0) * .65));
    return Container(
      height: 50,
      margin: const EdgeInsets.all(2),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(10),
        border: today ? Border.all(color: L.line2) : null,
        color: on ? _flame.withValues(alpha: .08 + v * .12) : null,
      ),
      child: on
          ? Stack(
              children: [
                Positioned(left: 5, top: 3, child: Text('$day', style: L.t(9, c: L.muted))),
                Center(
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      const SizedBox(height: 4),
                      Icon(Icons.local_fire_department, size: 16 + v * 6, color: _flame.withValues(alpha: v), shadows: v > .8 ? L.glow(_flame, 8, .6) : null),
                      if (xp! > 0) Text('$xp', style: L.b(10, L.fire)),
                    ],
                  ),
                ),
              ],
            )
          : Center(child: Text('$day', style: L.t(12, c: L.line2))),
    );
  }
}
