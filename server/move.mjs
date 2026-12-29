// Copies everything of Semora from Turso to MongoDB. The newer entry wins and recordings that are there already
// are skipped, so it can be run again at any time. Turso is only read.
import { run } from './api/db.js';
const wait = t => new Promise(r => setTimeout(r, t));

export async function move(M, given) {
  const token = String(given || process.env.TURSO_TOKEN || '').trim(), url = process.env.TURSO_URL || 'https://masters-meiyaz.aws-ap-south-1.turso.io';
  Object.assign(M, { running: true, done: {}, left: 0, mb: null, errors: [], check: null, error: null });
  const T = async (sql, args) => {
    const r = await fetch(url + '/v2/pipeline', { method: 'POST', headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' }, body: JSON.stringify({ requests: [{ type: 'execute', stmt: { sql, args: (args || []).map(v => ({ type: 'text', value: String(v) })) } }, { type: 'close' }] }) });
    if (!r.ok) throw Object.assign(new Error(r.status === 401 || r.status === 403 ? 'Turso refused TURSO_TOKEN. Create a new token for the database "masters".' : 'Turso answered ' + r.status), { stop: r.status < 500 });
    const j = await r.json(), x = j.results[0]; if (x.type === 'error') throw Object.assign(new Error(x.error.message), { stop: true });
    return x.response.result.rows.map(q => q.map(c => c.type === 'null' ? null : c.value));
  };
  const again = async f => { for (let i = 0; ; i++) { try { return await f(); } catch (e) { if (i > 4 || e.stop || e.status === 400) throw e; await wait(1500 * (i + 1)); } } };
  const table = async (name, cols) => {
    let rows; try { rows = await again(() => T(`SELECT ${cols} FROM ${name}`)); } catch (e) { if (/no such table/i.test(e.message)) { M.done[name] = 0; return; } throw e; }
    for (let i = 0; i < rows.length; i += 100) await again(() => run(rows.slice(i, i + 100).map(r => [`INSERT INTO ${name} (${cols}) `, r.map(v => v === null ? '' : v)])));
    M.done[name] = rows.length;
  };
  try {
    if (!token) throw new Error('There is no Turso token. Paste it on the page /copy.');
    await table('ticks', 'key, done, ts'); await table('settings', 'key, value, ts');
    await table('events', 'id,title,type,date,time,notes,source,deleted,ts'); await table('circulars', 'id,title,read_on,dates_added,summary,read_by,file,text,deleted,ts');
    await table('activity', 'day, device, ticks, ts'); await table('devices', 'id, agent, screen, first_seen, last_seen'); await table('progress', 'id, data, updated_at');
    const les = await again(() => T('SELECT lang, part, ver FROM lessons'));
    for (const [l, p, v] of les) { const d = await again(() => T('SELECT data FROM lessons WHERE lang = ? AND CAST(part AS INTEGER) = CAST(? AS INTEGER)', [l, p])); await again(() => run([['INSERT INTO lessons (lang, part, ver, data) ', [l, p, v, d[0][0]]]])); }
    M.done.lessons = les.length;
    const have = new Set((await again(() => run([['SELECT id FROM voice']])))[0].rows.map(r => r[0]));
    const rec = await again(() => T("SELECT id, length(data) FROM voice WHERE m='4p' ORDER BY id")), ids = rec.filter(r => !have.has(r[0]));
    M.mb = Math.round(rec.reduce((z, r) => z + +r[1], 0) * .75 / 1e5) / 10;
    M.done.recordings = have.size; M.left = ids.length;
    const packs = []; let c = [], z = 0;
    for (const [id, n] of ids) { if (c.length && (z + +n > 2500000 || c.length >= 80)) { packs.push(c); c = []; z = 0; } c.push(id); z += +n; } if (c.length) packs.push(c);
    const one = async () => { while (packs.length) { const p = packs.shift(); try {
      const r = await again(() => T('SELECT id, data, m FROM voice WHERE id IN (' + p.map(() => '?').join() + ')', p));
      await again(() => run(r.map(x => ['INSERT OR REPLACE INTO voice (id, data, m) ', x]))); M.done.recordings += r.length; M.left -= r.length;
    } catch (e) { M.errors.push(String(e.message || e)); } } };
    await Promise.all([one(), one(), one()]);
    M.check = { turso: +(await T("SELECT count(*) FROM voice WHERE m='4p'"))[0][0], mongodb: (await run([['SELECT id FROM voice WHERE m=?', ['4p']]]))[0].rows.length };
  } catch (e) { M.error = String(e.message || e).replace(/\/\/[^@/]*@/, '//***@'); }
  M.running = false; return M;
}
