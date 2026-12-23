// One-time: marks all words of chapter A1 · 1 as fully learned (top level) for one account, the
// merge-safe way: in a transaction, with a change time newer than everything in the copy, so every
// device keeps it. Prints names and counts only.
import { initializeApp, cert } from 'firebase-admin/app';
import { getFirestore } from 'firebase-admin/firestore';
import { readFileSync } from 'node:fs';

initializeApp({ credential: cert(JSON.parse(process.env.FIREBASE_SA)) });
const db = getFirestore();
const users = await db.collection('users').get();
const hits = users.docs.filter((u) => String(u.data().nick ?? '').toLowerCase().includes('laser'));
if (!hits.length) { console.log('no user'); process.exit(1); }
// Two accounts with this name: take the one learnt on most recently.
let best = null;
for (const u of hits) {
  const w = await db.collection('wk').doc(u.id).get();
  const t = w.data()?.ts ?? 0;
  console.log(`account: group ${u.data().gid ? 'yes' : 'no'}, last sync ${t ? new Date(t).toISOString() : '-'}`);
  if (!best || t > best.t) best = { u, t };
}
const ref = db.collection('wk').doc(best.u.id);
const words = JSON.parse(readFileSync(new URL('../assets/learn/words.json', import.meta.url)));
const res = await db.runTransaction(async (tx) => {
  const d = (await tx.get(ref)).data() ?? {};
  const o = d.json ? JSON.parse(d.json) : {};
  o.prog ??= {};
  const t = Math.max(Date.now(), (o.ts ?? 0) + 1, (d.ts ?? 0) + 1);
  const due = t + 21 * 24 * 3600 * 1000;
  let n = 0, all = 0;
  for (const w of words) {
    if (w[3] !== 'A1 · 1') continue;
    all++;
    const k = (w[0] ? w[0] + ' ' : '') + w[1];
    const cur = o.prog[k];
    o.prog[k] = { b: 5, due, ...(cur?.e && cur.e !== 100 ? { e: cur.e } : {}), t };
    if (!cur || cur.b < 5) n++;
  }
  o.ts = t;
  // The copy keeps its format: an old one is turned into the new one by the app's next sync.
  tx.set(ref, { v: 2, ...(o.m === 3 ? { m: 3 } : {}), ts: t, json: JSON.stringify(o) });
  return { n, all, m: o.m === 3 };
});
console.log(`${best.u.data().nick}: ${res.n} of ${res.all} words of A1 · 1 raised to the top level (all ${res.all} stamped, new format: ${res.m})`);
