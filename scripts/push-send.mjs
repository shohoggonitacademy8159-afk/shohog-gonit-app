// অ্যাপ বন্ধ থাকলেও নোটিফিকেশন: নতুন নোটিশ/লাইভ ক্লাস → শিক্ষার্থী, পেমেন্ট/রিপোর্ট/যাচাই → অ্যাডমিন, অনুমোদন → যার পেমেন্ট
// GitHub Actions কয়েক মিনিট পরপর চালায় (push.yml)। চাবি: Secret FIREBASE_SA (service account JSON)। লগে নাম/টোকেন লেখা হয় না (রিপো public)
import crypto from 'node:crypto';
const raw = process.env.FIREBASE_SA || ''; if (!raw.trim()) { console.log('FIREBASE_SA নেই — কিছু পাঠানো হয়নি'); process.exit(0); }
let SA; try { SA = JSON.parse(raw); } catch { console.error('FIREBASE_SA ঠিক JSON নয়'); process.exit(1); }
const DAY = 864e5, NOW = Date.now(), SINCE = new Date(NOW - 2 * DAY).toISOString();
const bn = n => String(n).replace(/\d/g, d => '০১২৩৪৫৬৭৮৯'[d]), cut = (s, n) => String(s || '').replace(/\s+/g, ' ').trim().slice(0, n);
const b64 = o => Buffer.from(typeof o === 'string' ? o : JSON.stringify(o)).toString('base64url');
async function login() {
  const t = Math.floor(NOW / 1000), head = b64({ alg: 'RS256', typ: 'JWT' }) + '.' + b64({ iss: SA.client_email, aud: 'https://oauth2.googleapis.com/token', iat: t, exp: t + 3000, scope: 'https://www.googleapis.com/auth/datastore https://www.googleapis.com/auth/firebase.messaging' });
  const r = await fetch('https://oauth2.googleapis.com/token', { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: head + '.' + crypto.sign('RSA-SHA256', Buffer.from(head), SA.private_key).toString('base64url') }) });
  if (!r.ok) throw new Error('login ' + r.status); return (await r.json()).access_token; }
const TOK = await login(), H = { authorization: 'Bearer ' + TOK, 'content-type': 'application/json' }, FS = `https://firestore.googleapis.com/v1/projects/${SA.project_id}/databases/(default)/documents`;
const val = v => 'stringValue' in v ? v.stringValue : 'integerValue' in v ? +v.integerValue : 'doubleValue' in v ? v.doubleValue : 'booleanValue' in v ? v.booleanValue : null;
async function q(col, field, op, value) {
  const r = await fetch(FS + ':runQuery', { method: 'POST', headers: H, body: JSON.stringify({ structuredQuery: { from: [{ collectionId: col }], where: { fieldFilter: { field: { fieldPath: field }, op, value: { stringValue: value } } }, limit: 200 } }) });
  if (!r.ok) throw new Error(`query ${col} ${r.status}`);
  return (await r.json()).filter(x => x.document).map(x => Object.assign({ id: x.document.name.split('/').pop() }, Object.fromEntries(Object.entries(x.document.fields || {}).map(([k, v]) => [k, val(v)])))); }
const st = await fetch(FS + '/admin/push', { headers: H }); if (!st.ok && st.status !== 404) throw new Error('state ' + st.status);
const S0 = st.ok ? (await st.json()).fields : null, sent = S0 ? (S0.sent.arrayValue.values || []).map(v => v.stringValue) : [], known = new Set(sent), first = !S0;
const [notes, cls, pend, dec, rep, tv, adm] = await Promise.all([q('syllabus', 'at', 'GREATER_THAN', SINCE), q('syllabus', 'createdAt', 'GREATER_THAN', SINCE), q('payments', 'status', 'EQUAL', 'pending'), q('payments', 'decidedAt', 'GREATER_THAN', SINCE), q('reports', 'status', 'EQUAL', 'new'), q('tverify', 'status', 'EQUAL', 'pending'), q('syllabus', 'type', 'EQUAL', 'pushadm')]);
const top = c => !c || c === 'all' ? 'all' : 'c_' + c, topicOk = t => /^[\w-]{1,200}$/.test(t), J = [];
const when = s => bn(new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Dhaka', day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false }).format(new Date(s)));
for (const n of notes) if (n.type === 'notice' && !(Date.parse(n.at) > NOW + 6e4)) J.push({ k: 'n#' + n.id, topic: top(n.course), title: '📢 ' + cut(n.title, 100), body: cut(n.body, 240), data: { go: 'notice' } });
for (const c of cls) if (c.type === 'cls' && c.kind === 'live' && Date.parse(c.at) > NOW) J.push({ k: 'l#' + c.id, topic: top(c.course), title: '🎥 নতুন লাইভ ক্লাস: ' + cut(c.title, 90), body: 'শুরু ' + when(c.at), data: { go: 'lclass', course: String(c.course || '') } });
const A = (k, title, body, data) => J.push({ k, admin: true, title, body, data });
for (const p of pend) A('p#' + p.id, '💳 নতুন পেমেন্ট', `${cut(p.name, 40) || 'শিক্ষার্থী'} · ${bn(p.amount || 0)} টাকা · ${cut(p.method, 10)}`, { go: 'admin', tab: 'pay' });
for (const r of rep) A('r#' + r.id, '🚩 নতুন রিপোর্ট', `${cut(r.name, 40) || 'শিক্ষার্থী'}: ${cut(r.text, 100)}`, { go: 'admin', tab: 'reports' });
for (const t of tv) A('t#' + t.id + '#' + t.at, '🏫 শিক্ষক যাচাইয়ের নতুন আবেদন', `${cut(t.name, 40)} · ${cut(t.school, 60)}`, { go: 'tvadm' });
for (const p of dec) if (p.uid && (p.status === 'approved' || p.status === 'rejected')) J.push({ k: 'd#' + p.id + '#' + p.status, topic: 'u_' + p.uid, title: p.status === 'approved' ? '✅ পেমেন্ট অনুমোদিত হয়েছে' : '❌ পেমেন্ট মেলেনি', body: p.status === 'approved' ? 'অ্যাপ খুলে ব্যবহার শুরু করুন।' : 'অ্যাপে গিয়ে TrxID ঠিক করে আবার জমা দিন।', data: {} });
const send = async (to, j) => { const r = await fetch(`https://fcm.googleapis.com/v1/projects/${SA.project_id}/messages:send`, { method: 'POST', headers: H, body: JSON.stringify({ message: { ...to, notification: { title: j.title, body: j.body }, data: j.data, android: { priority: 'HIGH', ttl: '86400s', notification: { channel_id: j.admin ? 'admin' : 'exam' } } } }) }); return r.status; };
if (process.env.PUSH_TEST) { const r = await Promise.all(adm.map(a => send({ token: a.tok }, { admin: true, title: '🔔 পরীক্ষামূলক নোটিফিকেশন', body: 'অ্যাপ বন্ধ থাকলেও খবর আসছে।', data: {} }))); console.log('পরীক্ষা: অ্যাডমিন ফোন', adm.length, 'ফল', r.join(',')); process.exit(0); }
const fresh = J.filter(j => !known.has(j.k)), done = []; let ok = 0, bad = 0;
for (const j of fresh) {
  if (first) { done.push(j.k); continue; }   // প্রথমবার: পুরোনো খবর পাঠানো হয় না
  if (j.admin) { if (!adm.length) continue; const rs = await Promise.all(adm.map(a => send({ token: a.tok }, j))); if (rs.some(x => x === 200)) { ok++; done.push(j.k); } else { bad++; if (rs.every(x => x === 404 || x === 400)) done.push(j.k); } continue; }
  if (!topicOk(j.topic)) { done.push(j.k); continue; }
  const s = await send({ topic: j.topic }, j); if (s === 200) { ok++; done.push(j.k); } else { bad++; if (s === 400) done.push(j.k); } }
// এখনও তালিকায় আছে এমন চাবি কখনো ফেলা হয় না, নইলে পুরোনো বাকি পেমেন্ট/রিপোর্ট আবার পাঠানো হতো
if (first || done.length) { const live = new Set(J.map(j => j.k)), all = [...sent, ...done], keep = [...new Set([...all.filter(k => live.has(k)), ...all.slice(-300)])];
  const r = await fetch(FS + '/admin/push', { method: 'PATCH', headers: H, body: JSON.stringify({ fields: { sent: { arrayValue: { values: keep.map(k => ({ stringValue: k })) } }, at: { stringValue: new Date().toISOString() } } }) }); if (!r.ok) throw new Error('save ' + r.status); }
console.log(`${first ? 'প্রথমবার: শুধু চিহ্ন রাখা হলো' : 'পাঠানো'} ${ok}, ব্যর্থ ${bad}, নতুন ${fresh.length}, অ্যাডমিন ফোন ${adm.length}`);
if (bad && !ok) process.exitCode = 1;
