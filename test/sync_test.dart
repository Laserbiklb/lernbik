import 'dart:convert';

import 'package:fake_cloud_firestore/fake_cloud_firestore.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lernbik/learn/merge.dart';
import 'package:lernbik/learn/progress.dart';
import 'package:shared_preferences/shared_preferences.dart';

// The whole way: phone ↔ cloud with a fake database (transactions and the live listener).
const key = 'abcdefghijklmnop';

Future<void> settle([int ms = 50]) => Future<void>.delayed(Duration(milliseconds: ms));

Future<Map<String, dynamic>> readCloud(FakeFirebaseFirestore db) async {
  final d = (await db.collection('wk').doc(key).get()).data()!;
  return jsonDecode(d['json'] as String) as Map<String, dynamic>;
}

/// What the admin script does: read, change a word with a newer time, write in one transaction.
Future<void> adminSet(FakeFirebaseFirestore db, String word, int b) async {
  final ref = db.collection('wk').doc(key);
  await db.runTransaction((tx) async {
    final d = (await tx.get(ref)).data()!;
    final o = normalizeProgress(jsonDecode(d['json'] as String) as Map<String, dynamic>);
    final t = [DateTime.now().millisecondsSinceEpoch, (o['ts'] as int) + 1].reduce((x, y) => x > y ? x : y);
    (o['prog'] as Map)[word] = {'b': b, 'due': t + 1000, 't': t};
    o['ts'] = t;
    tx.set(ref, {'v': 2, 'm': syncFormat, 'ts': t, 'json': jsonEncode(o)});
  });
}

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  late FakeFirebaseFirestore db;

  setUp(() {
    db = FakeFirebaseFirestore();
    Progress.db = () => db;
  });

  test('an old copy on the phone and in the cloud: both join, the cloud gets the new format', () async {
    final old = {'v': 2, 'ts': 100, 'xp': 50, 'prog': {'der Tisch': {'b': 2, 'due': 1}}};
    SharedPreferences.setMockInitialValues({'learn:$key': jsonEncode({...old, 'ts': 90, 'prog': {'die Lampe': {'b': 1, 'due': 1}}, 'xp': 40})});
    await db.collection('wk').doc(key).set({'v': 2, 'ts': 100, 'json': jsonEncode(old)});
    final p = Progress();
    await p.attach(key, 'me', null);
    await settle();
    expect(p.prog.keys, containsAll(['der Tisch', 'die Lampe']));
    expect(p.xp, 50);
    final c = await readCloud(db);
    expect(c['m'], syncFormat);
    expect((c['prog'] as Map).keys, containsAll(['der Tisch', 'die Lampe']));
    p.detach();
  });

  test('the incident: an admin fix reaches an open phone and survives its next save', () async {
    SharedPreferences.setMockInitialValues({});
    final p = Progress();
    await db.collection('wk').doc(key).set({'v': 2, 'm': 3, 'ts': 10, 'json': jsonEncode({'v': 2, 'm': 3, 'rv': 3, 'ts': 10, 'prog': {'x': {'b': 2, 'due': 1, 't': 10}}})});
    await p.attach(key, 'me', null);
    await settle();
    expect(p.prog['x']!.b, 2);
    await adminSet(db, 'x', 5);
    await settle();
    expect(p.prog['x']!.b, 5, reason: 'the live listener brings the fix');
    p.voice = !p.voice;
    p.save();
    await p.syncNow();
    expect(((await readCloud(db))['prog'] as Map)['x']['b'], 5);
    p.detach();
  });

  test('a phone that missed the fix (no listener) still keeps it when it syncs', () async {
    SharedPreferences.setMockInitialValues({});
    final p = Progress();
    await db.collection('wk').doc(key).set({'v': 2, 'm': 3, 'ts': 10, 'json': jsonEncode({'v': 2, 'm': 3, 'rv': 3, 'ts': 10, 'prog': {'x': {'b': 2, 'due': 1, 't': 10}}})});
    await p.attach(key, 'me', null);
    await settle();
    p.pauseListening();
    await adminSet(db, 'x', 5);
    await settle();
    expect(p.prog['x']!.b, 2, reason: 'the phone did not hear about it');
    p.toggleFav('y');
    await p.syncNow();
    final c = await readCloud(db);
    expect((c['prog'] as Map)['x']['b'], 5);
    expect(c['fav'], ['y']);
    expect(p.prog['x']!.b, 5);
    p.detach();
  });

  test('two devices learning on the same day: XP adds up', () async {
    SharedPreferences.setMockInitialValues({});
    final a = Progress(), b = Progress();
    await a.attach(key, 'me', null);
    a.dev = 'phone';
    a.addXp(10);
    await a.syncNow();
    a.detach();
    SharedPreferences.setMockInitialValues({});
    await b.attach(key, 'me', null);
    b.dev = 'web';
    await settle();
    b.addXp(7);
    await b.syncNow();
    expect(b.xp, 17);
    expect((await readCloud(db))['xp'], 17);
    b.detach();
  });

  test('an empty new device never wipes the cloud', () async {
    await db.collection('wk').doc(key).set({'v': 2, 'm': 3, 'ts': 10, 'json': jsonEncode({'v': 2, 'm': 3, 'rv': 3, 'ts': 10, 'xp0': 300, 'prog': {'x': {'b': 4, 'due': 1, 't': 10}}})});
    SharedPreferences.setMockInitialValues({});
    final p = Progress();
    await p.attach(key, 'me', null);
    await settle();
    expect(p.xp, 300);
    expect(p.prog['x']!.b, 4);
    final c = normalizeProgress(await readCloud(db));
    expect(c['xp'], 300);
    expect((c['prog'] as Map)['x']['b'], 4);
    p.detach();
  });
}
