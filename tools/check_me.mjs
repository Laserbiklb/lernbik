// One-time, read-only: shows the level of chapter A1 · 1 words for the account "Laserbik". Counts only.
import { initializeApp, cert } from 'firebase-admin/app';
import { getFirestore } from 'firebase-admin/firestore';
import { readFileSync } from 'node:fs';
initializeApp({ credential: cert(JSON.parse(process.env.FIREBASE_SA)) });
const db = getFirestore();
const words = JSON.parse(readFileSync(new URL('../assets/learn/words.json', import.meta.url)));
const users = await db.collection('users').get();
for (const u of users.docs.filter((u) => String(u.data().nick ?? '').toLowerCase().includes('laser'))) {
  const w = (await db.collection('wk').doc(u.id).get()).data();
  if (!w?.json) { console.log('account without progress'); continue; }
  const o = JSON.parse(w.json);
  const hist = {};
  for (const x of words) {
    if (x[3] !== 'A1 · 1') continue;
    const k = (x[0] ? x[0] + ' ' : '') + x[1];
    const b = o.prog?.[k]?.b ?? -1;
    hist[b] = (hist[b] ?? 0) + 1;
  }
  console.log(`last sync ${new Date(w.ts).toISOString()}, json ts ${o.ts ? new Date(o.ts).toISOString() : '-'}, A1·1 levels`, JSON.stringify(hist));
}
