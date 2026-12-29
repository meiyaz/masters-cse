// Semora's data service: the only place that knows the MongoDB password.
// Settings: on this PC in server/.env (Git ignores it), on Vercel under Settings > Environment Variables:
//   MONGODB_URI   mongodb+srv://semora:<password>@<cluster>/   a user that can only read and write the database "semora"
//   SEMORA_PIN    at least 6 characters, asked once on each device
// Notes, stories and recordings can be read by anyone who has the app. Ticks, dates, circulars,
// the profile and every change need a device that has signed in with the PIN.
import { MongoClient, Binary } from 'mongodb';
import { createHash, randomBytes, timingSafeEqual } from 'node:crypto';

const ORIGINS = [/^https:\/\/meiyaz\.github\.io$/, /^http:\/\/localhost(:\d+)?$/, /^http:\/\/127\.0\.0\.1(:\d+)?$/];
const env = k => (process.env[k] || '').trim();
const sha = s => createHash('sha256').update(String(s)).digest('hex');
const fail = (status, message, code) => Object.assign(new Error(message), { status, code });

let link = null, linkUri = '';
async function database() {
  const uri = env('MONGODB_URI');
  if (!uri) throw fail(503, 'MONGODB_URI is not set on the server.');
  if (!link || linkUri !== uri) {
    linkUri = uri;
    link = new MongoClient(uri, { maxPoolSize: 5, serverSelectionTimeoutMS: 8000, appName: 'semora' }).connect();
    link.catch(() => { link = null; });
  }
  return (await link).db(env('MONGODB_DB') || 'semora');
}

/* ---- what the app may ask: a fixed list, nothing else is ever run ----
   Each entry: the request, whether it needs a signed-in device, and what it does here.
   Reads give rows. Writes give a change, and the changes of one call are sent together. */
const n = v => Number(v) || 0;
// the newer one wins: an older entry is replaced, a missing one is added, a newer one stays as it is
const newer = (coll, id, doc) => ({ coll, op: [{ updateOne: { filter: { _id: id, ts: { $lt: doc.ts } }, update: { $set: doc } } }, { updateOne: { filter: { _id: id }, update: { $setOnInsert: doc }, upsert: true } }] });
const put = (coll, id, doc, first) => ({ coll, op: { updateOne: { filter: { _id: id }, update: first ? { $set: doc, $setOnInsert: first } : { $set: doc }, upsert: true } } });
const all = async (db, coll, map, filter = {}) => (await db.collection(coll).find(filter).toArray()).map(map);
const voice = async (db, filter) => all(db, 'voice', d => [d._id, Buffer.from(d.data.value()).toString('base64'), d.m || null], filter);
const parts = async (db, lang) => (await db.collection('lessons').find({ lang }).toArray()).sort((a, b) => a.part - b.part);
const E9 = ['title', 'type', 'date', 'time', 'notes', 'source'], C8 = ['title', 'read_on', 'dates_added', 'summary', 'read_by', 'file', 'text'];

const LIST = [
  [/^SELECT 1$/, 1, async () => [[1]]],
  [/^CREATE TABLE IF NOT EXISTS /, 0, async () => []],
  // lessons and recordings
  [/^SELECT min\(ver\) FROM lessons WHERE lang = \?$/, 0, async (db, [l]) => { const p = await db.collection('lessons').find({ lang: l }, { projection: { ver: 1 } }).toArray(); return [[p.map(x => x.ver).sort()[0] || null]]; }],
  [/^SELECT count\(\*\), min\(ver\), max\(ver\) FROM lessons WHERE lang = \?$/, 0, async (db, [l]) => { const p = (await db.collection('lessons').find({ lang: l }, { projection: { ver: 1 } }).toArray()).map(x => x.ver).sort(); return [[p.length, p[0] || null, p[p.length - 1] || null]]; }],
  [/^SELECT part, ver, data FROM lessons WHERE lang = \? ORDER BY /, 0, async (db, [l]) => (await parts(db, l)).map(d => [d.part, d.ver, d.data])],
  [/^SELECT id, data, m FROM voice WHERE id ?= ?\?$/, 0, (db, [a]) => voice(db, { _id: a })],
  [/^SELECT id, data, m FROM voice WHERE id ?>= ?\? AND id ?< ?\?$/, 0, (db, [a, b]) => { if (a.length < 6) throw fail(400, 'Too much at once.'); return voice(db, { _id: { $gte: a, $lt: b } }); }],
  [/^SELECT id, data, m FROM voice WHERE id IN \([?, ]+\)$/, 0, (db, a) => voice(db, { _id: { $in: a.slice(0, 80) } })],
  [/^SELECT id FROM voice WHERE m ?= ?\?$/, 0, async (db, [m]) => (await db.collection('voice').find({ m }, { projection: { _id: 1 } }).toArray()).map(d => [d._id])],
  [/^SELECT id FROM voice$/, 1, async db => (await db.collection('voice').find({}, { projection: { _id: 1 } }).toArray()).map(d => [d._id])],
  [/^INSERT INTO lessons \(lang, part, ver, data\) /, 1, (db, [lang, part, ver, data]) => put('lessons', lang + ':' + n(part), { lang, part: n(part), ver, data })],
  [/^DELETE FROM lessons WHERE lang = \? AND part >= /, 1, (db, [lang, part]) => ({ coll: 'lessons', op: { deleteMany: { filter: { lang, part: { $gte: n(part) } } } } })],
  [/^INSERT OR REPLACE INTO voice \(id, data, m\) /, 1, (db, [id, data, m]) => put('voice', id, { data: new Binary(Buffer.from(data, 'base64')), m: m && m !== 'null' ? m : null })],
  // the student's own data
  [/^SELECT key, done, ts FROM ticks$/, 1, db => all(db, 'ticks', d => [d._id, d.done, d.ts])],
  [/^SELECT key, value, ts FROM settings$/, 1, db => all(db, 'settings', d => [d._id, d.value, d.ts])],
  [/^SELECT id,title,type,date,time,notes,source,deleted,ts FROM events$/, 1, db => all(db, 'events', d => [d._id, ...E9.map(k => d[k]), d.deleted, d.ts])],
  [/^SELECT id,title,read_on,dates_added,summary,read_by,file,text,deleted,ts FROM circulars$/, 1, db => all(db, 'circulars', d => [d._id, ...C8.map(k => d[k]), d.deleted, d.ts])],
  [/^SELECT data FROM progress WHERE id = \?$/, 1, (db, [id]) => all(db, 'progress', d => [d.data], { _id: id })],
  [/^INSERT INTO ticks \(key, done, ts\) /, 1, (db, [k, done, ts]) => newer('ticks', k, { done: n(done), ts: n(ts) })],
  [/^INSERT INTO settings \(key, value, ts\) /, 1, (db, [k, value, ts]) => newer('settings', k, { value, ts: n(ts) })],
  [/^INSERT INTO events \(id,title,type,date,time,notes,source,deleted,ts\) /, 1, (db, a) => newer('events', a[0], { ...Object.fromEntries(E9.map((k, i) => [k, a[i + 1]])), deleted: n(a[7]), ts: n(a[8]) })],
  [/^INSERT INTO circulars \(id,title,read_on,dates_added,summary,read_by,file,text,deleted,ts\) /, 1, (db, a) => newer('circulars', a[0], { ...Object.fromEntries(C8.map((k, i) => [k, a[i + 1]])), dates_added: n(a[3]), deleted: n(a[8]), ts: n(a[9]) })],
  [/^INSERT INTO activity \(day, device, ticks, ts\) /, 1, (db, [day, device, ticks, ts]) => put('activity', day + ' ' + device, { day, device, ticks: n(ticks), ts: n(ts) })],
  [/^INSERT INTO devices \(id, agent, screen, first_seen, last_seen\) /, 1, (db, [id, agent, screen, first, last]) => put('devices', id, { agent, screen, last_seen: last }, { first_seen: first })],
  [/^INSERT INTO progress \(id, data, updated_at\) /, 1, (db, [id, data, at]) => put('progress', id, { data, updated_at: at })],
];

async function write(db, changes) {
  const by = {};
  for (const c of changes) (by[c.coll] = by[c.coll] || []).push(...[].concat(c.op));
  for (const coll in by) await db.collection(coll).bulkWrite(by[coll], { ordered: true });
}

function planOf(ops) {
  return ops.map(([q, a]) => { const h = LIST.find(x => x[0].test(String(q))); if (!h) throw fail(400, 'Unknown request.'); return [h, (a || []).map(v => v === null || v === undefined ? null : String(v))]; });
}
async function runPlan(db, plan) {
  const results = [], changes = [];
  for (const [h, a] of plan) { const r = await h[2](db, a); if (r && r.coll) { changes.push(r); results.push({ rows: [] }); } else results.push({ rows: r }); }
  if (changes.length) await write(db, changes);
  return results;
}
// for the local tools (move.mjs): the same fixed list, without the PIN
export const run = async ops => runPlan(await database(), planOf(ops));

/* ---- signing in ---- */
const known = new Map();
async function signedIn(db, req) {
  const t = /^Bearer ([\w-]{40,})$/.exec(req.headers.authorization || '');
  if (!t) return false;
  const h = sha(t[1]);
  if (known.get(h) > Date.now()) return true;
  const ok = !!(await db.collection('sessions').findOne({ _id: h }));
  if (ok) known.set(h, Date.now() + 300000);
  return ok;
}
async function signIn(db, req, body) {
  const pin = env('SEMORA_PIN');
  if (pin.length < 6) throw fail(503, 'SEMORA_PIN is not set on the server, or is shorter than 6 characters.');
  const who = 'pin:' + sha(req.headers['x-real-ip'] || String(req.headers['x-forwarded-for'] || '').split(',')[0]).slice(0, 24), G = db.collection('guard'), now = Date.now();
  // five wrong tries from one place, or forty from everywhere, and the door stays shut for 15 minutes
  for (const [id, max] of [[who, 5], ['pin:all', 40]]) { const g = await G.findOne({ _id: id }); if (g && g.until > now && g.n >= max) throw fail(429, 'Too many wrong tries. Wait 15 minutes.'); }
  if (!timingSafeEqual(Buffer.from(sha(body.pin)), Buffer.from(sha(pin)))) {
    for (const id of [who, 'pin:all']) { const g = await G.findOne({ _id: id }); await G.updateOne({ _id: id }, { $set: { n: g && g.until > now ? g.n + 1 : 1, until: g && g.until > now ? g.until : now + 900000 } }, { upsert: true }); }
    throw fail(401, 'Wrong PIN.');
  }
  await G.deleteOne({ _id: who });
  const token = randomBytes(32).toString('base64url');
  await db.collection('sessions').insertOne({ _id: sha(token), device: String(body.device || '').slice(0, 60), at: new Date() });
  return { token };
}

async function readBody(req) {
  if (req.body !== undefined) return typeof req.body === 'string' ? JSON.parse(req.body || '{}') : req.body || {};
  const c = []; for await (const x of req) c.push(x); return JSON.parse(Buffer.concat(c).toString('utf8') || '{}');
}
const plain = e => {
  const m = String(e && e.message || e);
  if (e && e.status) return [e.status, m];
  if (/bad auth|authentication failed/i.test(m) || e.code === 8000 || e.code === 18) return [503, 'MongoDB refused the login. Check the user and password in MONGODB_URI.'];
  if (/not authorized|not allowed to do action/i.test(m)) return [503, 'The MongoDB user may not use this database. Give it readWrite on "semora".'];
  if (/ServerSelection|ENOTFOUND|ECONN|tls|ssl|timed out/i.test((e && e.name || '') + m)) return [503, 'The server cannot reach MongoDB. In Atlas > Network Access allow 0.0.0.0/0.'];
  if (/connection string|scheme|URI/i.test(m)) return [503, 'MONGODB_URI is not a valid connection string.'];
  return [500, 'Something went wrong on the server.'];
};

export default async function handler(req, res) {
  const o = req.headers.origin;
  if (o && ORIGINS.some(r => r.test(o))) { res.setHeader('Access-Control-Allow-Origin', o); res.setHeader('Vary', 'Origin'); }
  res.setHeader('Access-Control-Allow-Headers', 'authorization, content-type');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Max-Age', '86400');
  res.setHeader('Cache-Control', 'no-store');
  const send = (s, j) => { res.statusCode = s; res.setHeader('Content-Type', 'application/json; charset=utf-8'); res.end(JSON.stringify(j)); };
  if (req.method === 'OPTIONS') { res.statusCode = 204; return res.end(); }
  try {
    if (req.method === 'GET') {
      const db = await database(); await db.collection('sessions').findOne({ _id: '-' });
      if (env('SEMORA_PIN').length < 6) throw fail(503, 'MongoDB is connected. SEMORA_PIN is not set, or is shorter than 6 characters.');
      return send(200, { ok: true });
    }
    if (req.method !== 'POST') throw fail(405, 'Use POST.');
    let body; try { body = await readBody(req); } catch (e) { throw fail(400, 'Bad request.'); }
    const db = await database();
    if (body.pin !== undefined) return send(200, await signIn(db, req, body));
    const ops = Array.isArray(body.ops) ? body.ops : [];
    if (!ops.length || ops.length > 400) throw fail(400, 'Bad request.');
    const plan = planOf(ops);
    if (plan.some(([h]) => h[1]) && !(await signedIn(db, req))) throw fail(401, 'Sign in with your PIN.');
    send(200, { results: await runPlan(db, plan) });
  } catch (e) { const [s, m] = plain(e); if (s >= 500) console.error(String(e && e.message || e).replace(/\/\/[^@/]*@/, '//***@')); send(s, { error: m }); }
}
