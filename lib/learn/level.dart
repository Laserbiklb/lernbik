import 'dart:math';

import 'data.dart';
import 'progress.dart';

// ---------- hero level (from XP) ----------

/// XP from level [n] to n + 1: the first levels come after a round or two, each next one costs a bit more.
int levelCost(int n) => 20 + 15 * (n - 1);

/// (level, XP into it, XP the level needs).
(int, int, int) heroLevel(int xp) {
  var n = 1, rest = max(0, xp);
  while (rest >= levelCost(n)) {
    rest -= levelCost(n);
    n++;
  }
  return (n, rest, levelCost(n));
}

// ---------- language estimate (from what is known) ----------

/// Points of a word / rule by its level: "know" 0.5 … "solid" 1. Levels 0–1 are short-term memory.
double knowPoints(int box) => switch (box) {
  >= 5 => 1,
  4 => .85,
  3 => .7,
  2 => .5,
  _ => 0,
};

/// One stage of the scale.
class LangStage {
  final String cefr; // A0, A1, A2
  final int step; // 0 A0, 1 beginning, 2 plain, 3 solid
  const LangStage(this.cefr, this.step);

  /// [to]: the Russian form after "до" (genitive): "до начального A1".
  String name(String lang, {bool to = false}) {
    if (cefr == 'A0') return 'A0';
    return switch (step) {
      1 => switch (lang) { 'de' => '$cefr (Anfang)', 'en' => 'beginning $cefr', _ => to ? 'начального $cefr' : 'начальный $cefr' },
      3 => switch (lang) { 'de' => '$cefr (sicher)', 'en' => 'solid $cefr', _ => to ? 'уверенного $cefr' : 'уверенный $cefr' },
      _ => cefr,
    };
  }
}

/// The estimate: where the learner is, how far into it, and the counts behind it.
class LangEstimate {
  final LangStage stage;
  final LangStage? next;

  /// Share (0 … 1) of the current scale (A1 or A2) and how much is still missing to [next].
  final double share, missing;
  final int words, wordsGoal, rules, rulesGoal;
  const LangEstimate(this.stage, this.next, this.share, this.missing, this.words, this.wordsGoal, this.rules, this.rulesGoal);
}

const _cuts = [.1, .4, .8]; // beginning, plain, solid

/// Words and rules count wherever they come from (chapter, level): what matters is how much is
/// known and how well. A1 is measured against the A1 material, A2 against A1 + A2 together.
LangEstimate langEstimate(Progress p) {
  final d = p.data;
  final a1w = d.words.where((w) => w.level == 'A1').length;
  final allW = d.words.length;
  final a1r = (d.book['A1'] ?? const <Chapter>[]).fold<int>(0, (s, c) => s + c.rules.length);
  final allR = d.book.values.fold<int>(0, (s, cs) => s + cs.fold<int>(0, (t, c) => t + c.rules.length));

  var wp = 0.0, rp = 0.0, wn = 0, rn = 0;
  for (final w in d.words) {
    final b = p.box(w);
    wp += knowPoints(b);
    if (b >= 2) wn++;
  }
  for (final cs in d.book.values) {
    for (final c in cs) {
      for (final r in c.rules) {
        final b = p.ruleBox(r.id);
        rp += knowPoints(b);
        if (b >= ruleLearnedBox) rn++;
      }
    }
  }

  double part(double got, int from, int to) => to <= from ? 1 : ((got - from) / (to - from));
  double scale(int w0, int w1, int r0, int r1) => (part(wp, w0, w1).clamp(-1.0, 1.0) + part(rp, r0, r1).clamp(-1.0, 1.0)) / 2;
  final s1 = scale(0, a1w, 0, a1r).clamp(0.0, 1.0);
  final s2 = scale(a1w, allW, a1r, allR);

  LangStage at(String cefr, double s) {
    var step = 0;
    for (var i = 0; i < _cuts.length; i++) {
      if (s >= _cuts[i]) step = i + 1;
    }
    return LangStage(cefr, step);
  }

  if (s1 < _cuts.last || s2 < _cuts.first) {
    // Still on the A1 scale (solid A1 waits there until A2 begins).
    final st = s1 < _cuts.first ? const LangStage('A0', 0) : at('A1', s1);
    final next = st.step < 3 ? LangStage('A1', st.step + 1) : const LangStage('A2', 1);
    final miss = st.step < 3 ? _cuts[st.step] - s1 : _cuts.first - s2;
    return LangEstimate(st, next, s1, max(0, miss), wn, a1w, rn, a1r);
  }
  final st = at('A2', s2);
  final next = st.step < 3 ? LangStage('A2', st.step + 1) : null;
  return LangEstimate(st, next, s2.clamp(0.0, 1.0), next == null ? 0 : max(0, _cuts[st.step] - s2), wn, allW, rn, allR);
}
