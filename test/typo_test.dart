import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/learn/typo.dart';

void main() {
  bool no(String _) => false;
  test('typos', () {
    const kh = [('das', 'Krankenhaus')];
    expect(typoAt('das Krankenhuas', kh, no), 12); // swapped
    expect(typoAt('das Krankenhus', kh, no), isNotNull); // missing
    expect(typoAt('das Krankenhauss', kh, no), isNotNull); // extra
    expect(typoAt('das Krankenhaos', kh, no), 13); // wrong letter
    expect(typoAt('das Krankenhaus', kh, no), isNull); // right
    expect(typoAt('der Krankenhaus', kh, no), isNull); // wrong article is a mistake
    expect(typoAt('Krankenhuas', kh, no), isNull); // missing article is a mistake
    expect(typoAt('das Krankenhsua', kh, no), isNull); // two slips
    expect(typoAt('den', [('', 'dem')], no), isNull); // short words: a mistake
    expect(typoAt('ihn', [('', 'ihm')], no), isNull);
    expect(typoAt('die Kuchen', [('die', 'Küchen')], (f) => f == 'kuchen'), isNull); // another word
    expect(typoAt('die Kuechen', [('die', 'Küchen')], no), isNull); // ae spelling is right
    expect(typoAt('die Strase', [('die', 'Straße')], no), isNotNull);
    expect(typoAt('einkaufn', [('', 'einkaufen')], no), isNotNull);
    expect(typoAt('  das  Krankenhuas ', kh, no), isNotNull);
  });
  test('capital letters', () {
    expect(caseSlip('der bahnhof', [('der', 'Bahnhof')]), 'der Bahnhof');
    expect(caseSlip('der Bahnhof', [('der', 'Bahnhof')]), isNull);
    expect(caseSlip('Gehen', [('', 'gehen')]), 'gehen');
    expect(caseSlip('der Banhof', [('der', 'Bahnhof')]), isNull);
  });
}
