import '../i18n.dart';
import 'data.dart';

/// Memory aids shown after an answer: why a noun has its article, and what a long word is made of.

String _bare(Word w) => w.d.split('/').first.trim();
bool _oneWord(String d) => !d.contains(' ') && !d.contains('…');

// ---------------------------------------------------------------- article by ending

// Endings that fix the article. (ending, article, always?)
const _endings = [
  ('ung', 'die', true),
  ('heit', 'die', true),
  ('keit', 'die', true),
  ('schaft', 'die', true),
  ('ion', 'die', true),
  ('tät', 'die', true),
  ('ik', 'die', false),
  ('chen', 'das', true),
  ('lein', 'das', true),
  ('ment', 'das', false),
  ('nis', 'das', false),
  ('ling', 'der', true),
  ('ismus', 'der', true),
  ('ist', 'der', true),
  ('or', 'der', false),
];
const _timeWords = {
  'montag', 'dienstag', 'mittwoch', 'donnerstag', 'freitag', 'samstag', 'sonntag', 'sonnabend', //
  'januar', 'februar', 'märz', 'april', 'mai', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'dezember',
  'frühling', 'sommer', 'herbst', 'winter', 'morgen', 'vormittag', 'mittag', 'nachmittag', 'abend',
};

/// Why this noun has its article, when a simple rule says so; else null.
String? articleHint(Word w, String lang) {
  final a = w.a, d = _bare(w);
  if (!const ['der', 'die', 'das'].contains(a) || !_oneWord(d)) return null;
  final lo = d.toLowerCase();
  String l(String de, String ru, String en) => l3(lang, de, ru, en);
  for (final (end, art, always) in _endings) {
    if (art == a && lo.endsWith(end) && lo.length > end.length + 1) {
      return always
          ? l('Wörter auf -$end sind immer „$a“.', 'Слова на -$end — всегда $a.', 'Words ending in -$end are always "$a".')
          : l('Wörter auf -$end sind meistens „$a“.', 'Слова на -$end — обычно $a.', 'Words ending in -$end are usually "$a".');
    }
  }
  final ix = _Index.of();
  if (a == 'die' && lo.endsWith('in') && ix.nouns[lo.substring(0, lo.length - 2)]?.a == 'der') {
    return l('Frauen auf -in sind immer „die“.', 'Женщины на -in — всегда die.', 'Women ending in -in are always "die".');
  }
  if (a == 'das' && lo.endsWith('um') && !lo.endsWith('aum') && lo.length > 4) {
    return l('Wörter auf -um sind meistens „das“.', 'Слова на -um — обычно das.', 'Words ending in -um are usually "das".');
  }
  if (a == 'der' && _timeWords.contains(lo)) {
    return l('Tage, Tageszeiten, Monate und Jahreszeiten sind „der“.', 'Дни, время суток, месяцы и времена года — der.', 'Days, times of day, months and seasons are "der".');
  }
  if (a == 'das' && ix.verbs.containsKey(lo)) {
    return l('Ein Verb als Nomen ist immer „das“.', 'Глагол как существительное — всегда das.', 'A verb used as a noun is always "das".');
  }
  final ps = _split(w);
  if (ps != null && ps.last.a == a) {
    final t = _bare(ps.last);
    return l('Artikel wie beim letzten Wort: $a $t.', 'Артикль как у последнего слова: $a $t.', 'The article of the last word: $a $t.');
  }
  if (a == 'die' && lo.endsWith('e') && lo.length > 3) {
    return l('Wörter auf -e sind meistens „die“.', 'Слова на -e — чаще всего die.', 'Words ending in -e are mostly "die".');
  }
  return null;
}

// ---------------------------------------------------------------- parts of a long word

const _prefixes = {
  'ab', 'an', 'auf', 'aus', 'ein', 'mit', 'nach', 'vor', 'zu', 'zurück', 'weg', 'fern', 'her', 'hin', 'los', 'um', 'teil', 'statt', //
  'fest', 'vorbei', 'weiter', 'zusammen', 'wieder', 'kennen', 'spazieren',
};
const _links = ['', 's', 'n', 'en', 'es', 'e', 'er'];

class _Index {
  final nouns = <String, Word>{}; // lower-cased single nouns
  final verbs = <String, Word>{}; // infinitives
  final stems = <String, Word>{}; // verb stems: "schreib" → schreiben
  final others = <String, Word>{}; // adjectives and the rest
  static _Index? _i;
  static int _n = -1;
  static _Index of() {
    final ws = LearnData.i.words;
    if (_i != null && _n == ws.length) return _i!;
    final ix = _Index();
    for (final w in ws) {
      final d = _bare(w);
      if (!_oneWord(d) || d.length < 3) continue;
      final lo = d.toLowerCase();
      if (w.a.isNotEmpty) {
        ix.nouns.putIfAbsent(lo, () => w);
      } else if (d == lo && lo.length > 4 && (lo.endsWith('en') || lo.endsWith('ern') || lo.endsWith('eln'))) {
        ix.verbs.putIfAbsent(lo, () => w);
        ix.stems.putIfAbsent(lo.substring(0, lo.length - (lo.endsWith('en') ? 2 : 1)), () => w);
      } else if (d == lo && lo.length >= 4 && !const {'rechts', 'links', 'nach', 'oben', 'unten'}.contains(lo)) {
        ix.others.putIfAbsent(lo, () => w);
      }
    }
    _n = ws.length;
    return _i = ix;
  }

  /// The word a first part comes from: a noun (with a linking letter), a verb stem or an adjective.
  Word? head(String p) {
    for (final lk in _links) {
      if (lk.isNotEmpty && !p.endsWith(lk)) continue;
      final b = p.substring(0, p.length - lk.length);
      if (b.length >= 3 && nouns.containsKey(b)) return nouns[b];
    }
    if (others.containsKey(p)) return others[p];
    // krank-en-haus: an adjective with a linking ending.
    for (final lk in const ['en', 'e', 'er', 'es']) {
      if (p.endsWith(lk) && others.containsKey(p.substring(0, p.length - lk.length))) return others[p.substring(0, p.length - lk.length)];
    }
    if (stems.containsKey(p)) return stems[p];
    if (p.endsWith('e') && stems.containsKey(p.substring(0, p.length - 1))) return stems[p.substring(0, p.length - 1)];
    return null;
  }
}

final _splitCache = <String, List<Word>?>{};

/// The dictionary words a compound is made of ("Krankenhaus" → krank, Haus), or null. For a verb
/// with a separable prefix the first entry is a bare prefix (a Word without translation).
List<Word>? _split(Word w) {
  final d = _bare(w);
  if (!_oneWord(d) || d.length < 6) return null;
  return _splitCache.putIfAbsent(w.k, () {
    final ix = _Index.of();
    final lo = d.toLowerCase();
    if (w.a.isEmpty) {
      // einkaufen = ein + kaufen
      for (final p in _prefixes) {
        final v = lo.startsWith(p) ? ix.verbs[lo.substring(p.length)] : null;
        if (v != null) return [Word('', p, '', ''), v];
      }
      return null;
    }
    if (_timeWords.contains(lo)) return null;
    for (var i = 3; i <= lo.length - 3; i++) {
      final tail = ix.nouns[lo.substring(i)];
      // The last part gives the article; a different one means a chance likeness.
      if (tail == null || tail.a != w.a) continue;
      final h = ix.head(lo.substring(0, i));
      if (h != null && h.k != w.k) return [h, tail];
    }
    return null;
  });
}

/// "krank (больной) + Haus (дом)" for a compound, else null.
String? partsOf(Word w) {
  final ps = _split(w);
  if (ps == null) return null;
  String one(Word p) {
    final d = _bare(p);
    if (p.c.isEmpty && p.ru.isEmpty) return '$d-';
    return p.hasTr ? '$d (${p.r.split(',').first.trim()})' : d;
  }

  return '${_bare(w)} = ${ps.map(one).join(' + ')}';
}
