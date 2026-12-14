import 'package:material_ui/material_ui.dart';

import '../fx.dart';
import '../i18n.dart';
import '../theme.dart';
import 'data.dart';
import 'progress.dart';
import 'round.dart' show say;
import 'widgets.dart';

/// "I know these already": a quick check of a chapter's new words. The translation is shown, the
/// German word is picked out of four. Right ones count as known, the rest stay new.
class KnowScreen extends StatefulWidget {
  final Progress p;
  final List<Word> words;
  final String lang;
  const KnowScreen({super.key, required this.p, required this.words, required this.lang});
  @override
  State<KnowScreen> createState() => _KnowScreenState();
}

class _KnowScreenState extends State<KnowScreen> {
  late final List<Word> queue = shuffled(widget.words.where((w) => widget.p.prog[w.k] == null && w.hasTr));
  final known = <Word>[];
  int i = 0, unknown = 0;
  List<Word> opts = [];
  int? picked;
  bool done = false, saved = false;

  String l(String de, String ru, String en) => l3(widget.lang, de, ru, en);
  Word get cur => queue[i];

  @override
  void initState() {
    super.initState();
    if (queue.isEmpty) {
      done = true;
    } else {
      _ask();
    }
  }

  void _ask() {
    final w = cur;
    picked = null;
    // Wrong options: first from the same chapter and of the same kind (noun or not), so that the
    // answer can't be told by its looks.
    final all = widget.p.allWords.where((x) => x.k != w.k && x.r != w.r).toList();
    bool phrase(Word x) => x.d.trim().contains(' ');
    bool like(Word x) => x.a.isEmpty == w.a.isEmpty && phrase(x) == phrase(w);
    final tiers = [
      all.where((x) => x.c == w.c && like(x)),
      all.where((x) => x.level == w.level && like(x)),
      all.where((x) => x.c == w.c && x.a.isEmpty == w.a.isEmpty),
      all.where((x) => x.level == w.level && x.a.isEmpty == w.a.isEmpty),
      all.where((x) => x.a.isEmpty == w.a.isEmpty),
      all,
    ];
    final op = <Word>[w];
    for (final t in tiers) {
      for (final x in shuffled(t.toList())) {
        if (op.length < 4 && !op.any((o) => o.k == x.k)) op.add(x);
      }
    }
    opts = shuffled(op);
  }

  void _pick(int j) {
    if (picked != null) return;
    final ok = opts[j].k == cur.k;
    setState(() => picked = j);
    if (ok) {
      known.add(cur);
      // Right: straight on, it is a quick check.
      Future.delayed(Fx.d(280), () {
        if (mounted && picked == j) _next();
      });
    } else {
      unknown++;
    }
  }

  void _skip() {
    if (picked != null) return;
    unknown++;
    _next();
  }

  void _next() {
    if (i + 1 >= queue.length) {
      _save();
      setState(() => done = true);
      return;
    }
    setState(() {
      i++;
      _ask();
    });
  }

  void _save() {
    if (saved) return;
    saved = true;
    widget.p.markKnown(known);
  }

  void _quit() {
    _save();
    Navigator.pop(context);
  }

  @override
  Widget build(BuildContext context) => PopScope(
    canPop: false,
    onPopInvokedWithResult: (did, _) {
      if (!did) _quit();
    },
    child: Scaffold(
      body: SafeArea(child: done ? _result() : _question()),
    ),
  );

  Widget _question() {
    final w = cur;
    final wrong = picked != null && opts[picked!].k != w.k;
    return Column(
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(8, 8, 16, 0),
          child: Row(
            children: [
              IconButton(
                tooltip: l('Beenden', 'Выйти', 'Quit'),
                onPressed: _quit,
                icon: const Icon(Icons.close, color: L.muted),
              ),
              Expanded(
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(99),
                  child: LinearProgressIndicator(value: i / queue.length, minHeight: 6, backgroundColor: L.line, color: L.das),
                ),
              ),
              const SizedBox(width: 10),
              Text('${i + 1}/${queue.length}', style: L.b(14, L.muted)),
            ],
          ),
        ),
        Expanded(
          child: ListView(
            padding: const EdgeInsets.fromLTRB(20, 14, 20, 24),
            children: [
              Text(l('Kenne ich schon · Test', 'Уже знаю · проверка', 'I know this · check').toUpperCase(), style: L.h(14, L.muted).copyWith(letterSpacing: 1.6)),
              const SizedBox(height: 18),
              Ask(w.r, l('das deutsche Wort wählen', 'выберите немецкое слово', 'pick the German word')),
              for (var j = 0; j < opts.length; j++)
                OptionTile(
                  label: say(opts[j]),
                  num: j + 1,
                  state: picked == null
                      ? OptState.idle
                      : opts[j].k == w.k
                      ? OptState.good
                      : picked == j
                      ? OptState.bad
                      : OptState.dim,
                  onTap: picked == null ? () => _pick(j) : null,
                ),
              const SizedBox(height: 10),
              if (wrong)
                GlowButton(l('Weiter', 'Дальше', 'Next'), color: L.die, size: 16, onTap: _next)
              else
                GhostButton(l('Weiß ich nicht', 'Не знаю', "I don't know"), color: L.muted, onTap: picked == null ? _skip : null),
            ],
          ),
        ),
      ],
    );
  }

  Widget _result() {
    final total = known.length + unknown;
    return ListView(
      padding: const EdgeInsets.fromLTRB(20, 40, 20, 24),
      children: [
        Text(l('Ergebnis', 'Результат', 'Result'), style: L.h(30)),
        const SizedBox(height: 14),
        if (total == 0)
          Text(l('In diesem Kapitel gibt es keine neuen Wörter.', 'В этой главе нет новых слов.', 'There are no new words in this chapter.'), style: L.t(15, c: L.muted))
        else ...[
          Row(
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              CountUp(known.length, style: L.h(54, L.das)),
              Padding(
                padding: const EdgeInsets.only(bottom: 10, left: 6),
                child: Text('/ $total', style: L.h(22, L.muted)),
              ),
            ],
          ),
          const SizedBox(height: 8),
          Text(
            l(
              '${known.length} Wörter kennst du schon: sie gelten als „sicher“ und kommen in drei Wochen zur Wiederholung.',
              'Слов, которые вы уже знаете: ${known.length}. Они отмечены как «закреплено» и придут на повторение через 3 недели.',
              'You already know ${known.length} words: they count as "solid" and come back for review in three weeks.',
            ),
            style: L.t(15),
          ),
          if (unknown > 0) ...[
            const SizedBox(height: 8),
            Text(
              l(
                '$unknown Wörter bleiben neu – die lernst du mit „Wörter lernen“.',
                'Остальные ($unknown) остались новыми — их вы учите кнопкой «Учить слова».',
                '$unknown words stay new – learn them with "Learn words".',
              ),
              style: L.t(15, c: L.ink2),
            ),
          ],
        ],
        const SizedBox(height: 24),
        GlowButton(l('Fertig', 'Готово', 'Done'), onTap: () => Navigator.pop(context)),
      ],
    );
  }
}
