// Runs Semora on this computer only, with MongoDB behind it. The secrets come from server/.env, which Git ignores.
import http from 'node:http';
import { readFile, writeFile, stat } from 'node:fs/promises';
import { readFileSync } from 'node:fs';
import { join, normalize, extname, sep, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { exec } from 'node:child_process';

const here = dirname(fileURLToPath(import.meta.url)), root = join(here, '..', 'docs');
for (const line of readFileSync(join(here, '.env'), 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/)) {
  const m = /^\s*([A-Z_]+)\s*=\s*(.*?)\s*$/.exec(line);
  if (m && process.env[m[1]] === undefined) process.env[m[1]] = m[2].replace(/^(["'])(.*)\1$/, '$2');
}
const { default: api } = await import('./api/db.js'), { move } = await import('./move.mjs');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.pdf': 'application/pdf', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.ico': 'image/x-icon', '.woff2': 'font/woff2', '.wasm': 'application/wasm' };
const M = { running: false };
let port = 0;

async function serve(req, res) {
  const end = (s, b, t) => { res.statusCode = s; if (t) res.setHeader('Content-Type', t); res.end(req.method === 'HEAD' ? undefined : b); };
  // only pages opened as localhost on this computer
  if (!['localhost:' + port, '127.0.0.1:' + port].includes(req.headers.host)) return end(403);
  const path = decodeURIComponent(new URL(req.url, 'http://localhost').pathname), own = req.headers.origin === 'http://localhost:' + port;
  if (path === '/api/db') return api(req, res);
  if (path === '/api/move') { if (req.method === 'POST') { if (!own) return end(403); if (!M.running) move(M); } return end(200, JSON.stringify(M), 'application/json'); }
  if (req.method === 'POST') { // the prepared Semora lessons, and only from this site's own page
    const m = /^\/save\/(lessons-(?:en|ta)\.json)$/.exec(path); if (!m || !own) return end(403);
    const c = []; let n = 0; for await (const x of req) { n += x.length; if (n > 20e6) return end(413); c.push(x); }
    if (n > 2) await writeFile(join(root, m[1]), Buffer.concat(c)); return end(200);
  }
  if (req.method !== 'GET' && req.method !== 'HEAD') return end(405);
  let file = normalize(join(root, path)); if (file !== root && !file.startsWith(root + sep)) return end(404);
  try { if ((await stat(file)).isDirectory()) file = join(file, 'index.html'); let b = await readFile(file);
    if (file === join(root, 'index.html') && process.env.MONGODB_URI) b = Buffer.from(b.toString('utf8').replace("const API_URL='',", "const API_URL='/api/db',"));
    res.setHeader('Cache-Control', 'no-cache'); end(200, b, TYPES[extname(file).toLowerCase()] || 'application/octet-stream');
  } catch (e) { end(404); }
}
const handler = (q, s) => serve(q, s).catch(() => { try { s.statusCode = 500; s.end(); } catch (e) { /* gone */ } });
const listen = (p, h) => new Promise((ok, no) => { const s = http.createServer(handler); s.once('error', no); s.listen(p, h, () => ok(s)); });
for (let p = 8766; p <= 8776 && !port; p++) { try { await listen(p, '127.0.0.1'); port = p; await listen(p, '::1').catch(() => {}); } catch (e) { if (e.code !== 'EADDRINUSE' && e.code !== 'EACCES') throw e; } }
if (!port) { console.log('Could not start. Ports 8766 to 8776 are all in use.'); process.exit(1); }
const url = `http://localhost:${port}/`;
console.log(`Semora is running at ${url}`);
const out = { s: 200, setHeader() {}, set statusCode(v) { this.s = v; }, end(b) { const j = JSON.parse(b); console.log(j.ok ? 'MongoDB: connected' : 'MongoDB: ' + j.error); } };
api({ method: 'GET', headers: {} }, out);
console.log('Keep this window open. Close it to stop.');
if (!process.env.SEMORA_NO_OPEN) exec(process.platform === 'win32' ? `start "" "${url}"` : 'true');
