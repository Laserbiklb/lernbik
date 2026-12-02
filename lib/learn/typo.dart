/// Typing help: tells a slip of the finger from a real mistake.

/// Lower-cased, umlauts spelled out (ä → ae, ß → ss), spaces collapsed. [at] maps every folded
/// character back to its position in [s].
(String, List<int>) foldMap(String s) {
  const rep = {'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss'};
  final out = StringBuffer();
  final at = <int>[];
  var space = true; // swallow leading spaces
  for (var i = 0; i < s.length; i++) {
    final c = s[i].toLowerCase();
    if (c.trim().isEmpty) {
      if (!space) {
        out.write(' ');
        at.add(i);
      }
      space = true;
      continue;
    }
    space = false;
    for (final ch in (rep[c] ?? c).split('')) {
      out.write(ch);
      at.add(i);
    }
  }
  var f = out.toString();
  if (f.endsWith(' ')) {
    f = f.substring(0, f.length - 1);
    at.removeLast();
  }
  return (f, at);
}

/// Position in [a] of a one-letter slip against [b] (one letter wrong, missing or extra, or two
/// neighbours swapped); null when the strings are equal or differ more.
int? slipAt(String a, String b) {
  if (a == b || (a.length - b.length).abs() > 1) return null;
  var i = 0;
  while (i < a.length && i < b.length && a[i] == b[i]) {
    i++;
  }
  final ra = a.substring(i), rb = b.substring(i);
  if (a.length == b.length) {
    if (ra.substring(1) == rb.substring(1)) return i; // one wrong letter
    if (ra.length >= 2 && ra[0] == rb[1] && ra[1] == rb[0] && ra.substring(2) == rb.substring(2)) return i; // swapped
    return null;
  }
  if (a.length > b.length) return ra.substring(1) == rb ? i : null; // one extra letter
  return ra == rb.substring(1) ? (i < a.length ? i : a.length - 1) : null; // one letter missing
}

/// A typo in what was [typed] for one of the [targets] (article, word): the article is right and
/// the word (five letters or more) has a one-letter slip. Returns the position of the slip in
/// [typed], or null. [isWord] tells whether a folded text is another word of the dictionary — then
/// it is a mix-up, not a typo.
int? typoAt(String typed, Iterable<(String, String)> targets, bool Function(String folded) isWord) {
  final (ft, at) = foldMap(typed);
  for (final (a, d) in targets) {
    final fa = a.isEmpty ? '' : '${foldMap(a).$1} ';
    final fd = foldMap(d).$1;
    if (fd.replaceAll(RegExp(r'[^a-z]'), '').length < 5) continue;
    if (!ft.startsWith(fa)) continue;
    final rest = ft.substring(fa.length);
    final i = slipAt(rest, fd);
    if (i == null || isWord(rest)) continue;
    if (at.isEmpty) return 0;
    return at[(fa.length + i).clamp(0, at.length - 1)];
  }
  return null;
}

/// The right spelling when [typed] differs from a target only in capital letters, else null.
String? caseSlip(String typed, Iterable<(String, String)> targets) {
  final t = typed.trim().replaceAll(RegExp(r'\s+'), ' ');
  String? hit;
  for (final (a, d) in targets) {
    for (final full in {d, if (a.isNotEmpty) '$a $d'}) {
      if (full == t) return null;
      if (full.toLowerCase() == t.toLowerCase()) hit ??= full;
    }
  }
  return hit;
}
