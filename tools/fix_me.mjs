// One-time: marks all words of chapter A1 · 1 as fully learned (top level) for one account.
// Prints names and counts only.
import { initializeApp, cert } from 'firebase-admin/app';
import { getFirestore } from 'firebase-admin/firestore';
import { readFileSync } from 'node:fs';

initializeApp({ credential: cert(JSON.parse(process.env.FIREBASE_SA)) });
const db = getFirestore();
const NICK = 'laserbik';
const users = await db.collection('users').get();
const hits = users.docs.filter((u) => String(u.data().nick ?? '').toLowerCase().includes('laser'));
if (!hits.length) { console.log('no user'); process.exit(1); }
// Two accounts with this name: take the one learnt on most recently.
let best = null;
for (const u of hits) {
  const w = await db.collection('wk').doc(u.id).get();
  const t = w.data()?.ts ?? 0;
  const pr = w.data()?.json ? Object.keys(JSON.parse(w.data().json).prog ?? {}).length : 0;
  console.log(`account: group ${u.data().gid ? 'yes' : 'no'}, last sync ${t ? new Date(t).toISOString() : '-'}, words ${pr}`);
  if (!best || t > best.t) best = { u, t };
}
const key = best.u.id;
const nk = { data: () => ({ nick: best.u.data().nick }) };
const ref = db.collection('wk').doc(key);
const snap = await ref.get();
const d = snap.data() ?? {};
const o = d.json ? JSON.parse(d.json) : {};
o.prog ??= {};
const words = JSON.parse(readFileSync(new URL('../assets/learn/words.json', import.meta.url)));
const due = Date.now() + 21 * 24 * 3600 * 1000;
let n = 0, all = 0;
for (const w of words) {
  if (w[3] !== 'A1 · 1') continue;
  all++;
  const k = (w[0] ? w[0] + ' ' : '') + w[1];
  const cur = o.prog[k];
  if (cur && cur.b >= 5) continue;
  o.prog[k] = { ...(cur ?? {}), b: 5, due };
  n++;
}
const ts = Date.now();
await ref.set({ v: 2, ts, json: JSON.stringify({ ...o, ts }) });
console.log(`${nk.data().nick}: ${n} of ${all} words of A1 · 1 set to the top level`);
