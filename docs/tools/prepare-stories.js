/* Writes the ready-made animated stories of Semora (English and spoken Tamil) for every topic, with the Gemini key in docs/local-key.json.
   Run it in the browser console of the local site. Finished topics are skipped, so it can be run again. window.ST.go([keys]) runs some topics. */
(async () => {
  const kf = await (await fetch('/local-key.json')).json(), KEY = kf.k, B = 'https://generativelanguage.googleapis.com/v1beta/models/';
  const db = await new Promise((ok, no) => { const r = indexedDB.open('semora-lessons', 1); r.onupgradeneeded = () => r.result.createObjectStore('l'); r.onsuccess = () => ok(r.result); r.onerror = no; });
  const keep = () => new Promise(ok => { const x = db.transaction('l', 'readwrite'); x.objectStore('l').put(G.st, 'st'); x.oncomplete = x.onerror = ok; });
  const kept = () => new Promise(ok => { const r = db.transaction('l').objectStore('l').get('st'); r.onsuccess = () => ok(r.result || {}); r.onerror = () => ok({}); });
  const G = window.ST = {st: await kept(), errs: {}, log: [], calls: 0, fixes: 0, state: 'idle', todo: 0, keep};
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const W = ['gemini-3-flash-preview', 'gemini-3.5-flash-lite', 'gemini-3.1-flash-lite'].map(n => ({n, next: 0, dead: false}));
  async function call(prompt, pool, temp) {
    for (let k = 0; k < 16; k++) {
      const live = pool.filter(m => !m.dead); if (!live.length) throw new Error('daily limit');
      const m = live.slice().sort((a, b) => a.next - b.next)[0], now = Date.now(), at = Math.max(now, m.next); m.next = at + (m.n.includes('lite') ? 4300 : 7000); await wait(at - now); G.calls++;
      const c = new AbortController(), t = setTimeout(() => c.abort(), 80000);
      try {
        const r = await fetch(B + m.n + ':generateContent', {method: 'POST', signal: c.signal, headers: {'Content-Type': 'application/json', 'x-goog-api-key': KEY}, body: JSON.stringify({contents: [{role: 'user', parts: [{text: prompt}]}], generationConfig: {responseMimeType: 'application/json', temperature: temp, maxOutputTokens: 9000}})});
        const j = await r.json();
        if (r.ok) { const s = j.candidates[0].content.parts.filter(p => !p.thought).map(p => p.text || '').join(''); const o = JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); o._m = m.n; return o; }
        const msg = (j.error && j.error.message) || ''; G.log.push(m.n + ' ' + r.status + ' ' + msg.slice(0, 60)); if (G.log.length > 40) G.log.shift();
        if (r.status === 429) { if (/per ?day|PerDay/i.test(JSON.stringify(j))) m.dead = true; else m.next = Date.now() + 1000 * Math.min(65, +((/retry in ([\d.]+)/i.exec(msg) || [])[1] || 30) + 1); } else m.next = Date.now() + 20000;
      } catch (e) { G.log.push(m.n + ' ' + String(e).slice(0, 60)); m.next = Date.now() + 3000; } finally { clearTimeout(t); }
    }
    throw new Error('gave up');
  }
  const KINDS = `KINDS OF MOVING PICTURES ("k"). Use only these. Every icon is ONE emoji. On-screen words are English and very short.
{"k":"story","place":"🖥️","name":"Ticket website","item":"🎫","state":"Too slow...","ok":false}  three students send items to one place; ok false = it gets stuck, true = it runs smoothly
{"k":"word","title":"Network congestion","icon":"🚦","points":[["📥","Too many packets arrive"],["⏳","Queues fill, delay grows"]]}  the big word and 2 or 3 points
{"k":"queue","name":"Router queue","item":"📦","size":8,"states":[[3,"Normal",0],[6,"Filling up",0],[8,"Full: new packet dropped",1]]}  a line of boxes that fills; each state is [how many, note, 1 if an item is thrown away]
{"k":"talk","a":["💻","Client"],"b":["🖥️","Server"],"msgs":[[">","SYN"],["<","SYN + ACK"],[">","ACK"]]}  messages between two sides, 2 to 6
{"k":"flow","nodes":[["📦","Packet arrives"],["🔍","Check header"],["🚪","Send out"]],"item":"📦","loop":false}  something moves through 3 to 5 stages
{"k":"lanes","top":["🚑","Priority lane: video call"],"bottom":["🚗","Normal lane: email"]}  a fast lane beside a slow lane
{"k":"bars","axis":"window size in each round","v":[["1",1],["2",2],["3",4],["4",8]],"mark":[3,"loss: cut in half"]}  3 to 9 bars [label, number]; mark = [index of one bar, note] or null
{"k":"cards","title":"Four things we measure","c":[["📶","Bandwidth","data per second"],["⏱️","Delay","time to arrive"]]}  2 to 4 cards
{"k":"vs","lt":"Good","l":["Smooth calls"],"rt":"Limits","r":["No extra bandwidth"]}  two lists, 2 or 3 lines each
{"k":"stack","title":"Layers","l":[["Application","apps talk here"],["Transport","end to end"]]}  3 to 7 layers, top first
{"k":"tree","rows":[["50"],["30","70"],["20","40","","80"]],"path":["50","30","40"],"note":"40 is smaller than 50, so go left"}  a binary tree by levels, "" where there is no child (level n has exactly 2^n entries, at most 4 levels); path = nodes that light up in order
{"k":"cells","a":["5","2","9","1"],"steps":[[[0,1],"Compare 5 and 2"],[[0],"5 moves right"]],"end":["1","2","5","9"]}  an array of 3 to 8 cells; each step lights some positions (starting at 0) and shows a note; end = the array at the end, or null
{"k":"graph","n":["A","B","C","D"],"e":[["A","B","4"],["B","D","1"]],"path":[["A","B"],["B","D"]],"arrows":true,"note":"Shortest path costs 5"}  3 to 7 nodes with short names; path = edges that light up in order
{"k":"table","head":["","J1","J2"],"rows":[["W1","9","2"],["W2","6","4"]],"hi":[[0,2],[1,1]],"note":"Total cost 8"}  at most 5 columns and 5 rows; hi = [row, column] cells that light up in order
{"k":"formula","f":"avg = (1 - w)·avg + w·q","parts":[["w","weight of the new value"],["q","queue length now"]]}  a formula and 2 to 4 parts
{"k":"last","l":[["🚦","Congestion is the traffic jam"],["🚑","QoS is the ambulance lane"]]}  2 or 3 lines to remember`;
  const TA = `"ta" is SPOKEN Tamil, the way a much-loved engineering teacher in Tamil Nadu talks in class.
- Everyday classroom Tamil: "வச்சுக்கோங்க", "என்ன ஆகும்னா", "அதனால தான்", "ஆயிடும்", "பண்றோம்". Never literary Tamil, never "மற்றும்", "உள்ளது", "செய்யப்படுகிறது".
- English words ALWAYS in English letters: packet, queue, delay, server, ticket. Never "பாக்கெட்", "சர்வர்". Endings after a hyphen: "queue-ல", "packet-ஐ".
- Not a translation of "en". Say the same idea in your own Tamil way, for the same picture.`;
  const PROMPT = L => `You write short animated stories, like a lively one-minute vertical video, that teach one M.E. Computer Science student in India. A cheerful young tutor speaks while a moving picture shows exactly what is being said.

HOW A STORY GOES (7 or 8 scenes)
1. "story": a small everyday scene from life in India that has the SAME problem as the topic (Tatkal tickets, hostel mess, bus stand, tea shop, exam hall, courier office, cricket ground). It must truly fit the topic. End by linking it to the topic.
2. "word": the term, with its meaning in one very simple sentence, full form of any abbreviation.
3 to 6. HOW IT WORKS, one idea in each scene, with the kind of picture that shows it best. Show the movement or the change: a queue filling, a tree being searched, messages going back and forth, a table cell chosen. At least one scene must use a small worked example with real values. If the notes have an example, use its values and its result.
7. "vs" or "cards": what the student must write in the exam.
8. "last": one line that ties the everyday story to the topic, easy to remember.
Use at least 5 different kinds. Do not use "cards" more than twice.

HOW IT SOUNDS
- "en": 1 to 3 very short sentences, 12 to 32 words in all. Simple spoken Indian English. Like talking to a friend. Say WHY, not only what.
- ${TA}
- Never read symbols aloud. Never say "in this scene", "as you can see", "the notes".
- "cap": the caption under the picture, English, 3 to 8 words.
FACTS
- Facts, numbers and results must agree with the NOTES. Never invent a number for a technical fact. A tiny example of your own is fine only if it is certainly correct.

${KINDS}

Subject: ${L.subject}
${L.where}
Topic: ${L.title}
NOTES:
${L.text.slice(0, 9000)}

Reply with one JSON object: {"s":[{"cap":"...","en":"...","ta":"...","k":"...", and the fields of that kind}]}`;
  const CHECK = (L, s) => `You are a strict university examiner. Below are NOTES on "${L.title}" and a short animated story made from them. The picture data is drawn exactly as written.
Check every scene: Is the statement technically right and in agreement with the NOTES? Is the picture data right (tree order, array positions and end result, path edges exist and the cost adds up, table numbers and marked cells, bar values, message order)? Does the picture match what is said? Does the everyday comparison truly fit? Is the Tamil natural spoken Tamil, with English words in English letters?
Reply with one JSON object. If all is right: {"ok":true}. Otherwise {"ok":false,"fix":[{"i":index of the scene starting at 0,"why":"short reason","scene":{the full corrected scene with all fields}}]}. Correct only real mistakes.

${KINDS}

NOTES:
${L.text.slice(0, 9000)}

STORY:
${JSON.stringify({s})}`;
  const str = (x, n) => typeof x === 'string' ? x.replace(/\s*[\u2014\u2013]\s*/g, ' - ').replace(/\*\*/g, '').replace(/\s+/g, ' ').trim().slice(0, n) : typeof x === 'number' ? String(x) : '';
  const seg = typeof Intl.Segmenter === 'function' ? new Intl.Segmenter() : null;
  const ico = x => { x = str(x, 16); const a = seg ? [...seg.segment(x)].map(z => z.segment) : [...x]; const e = a.find(z => /\p{Extended_Pictographic}|\p{Regional_Indicator}|[0-9]\uFE0F/u.test(z)); return e || '🔹'; };
  const arr = (x, a, b, w) => { if (!Array.isArray(x) || x.length < a || x.length > b) throw new Error(w + ' needs ' + a + ' to ' + b + ' items'); return x; };
  const pair = (p, n) => { arr(p, 2, 2, 'pair'); return [ico(p[0]), str(p[1], n)]; };
  const SH = {
    story: s => ({place: ico(s.place), name: str(s.name, 26), item: ico(s.item), state: str(s.state, 26), ok: !!s.ok}),
    word: s => ({title: str(s.title, 44), icon: ico(s.icon), points: arr(s.points, 1, 3, 'points').map(p => pair(p, 44))}),
    queue: s => { const size = Math.min(10, Math.max(3, +s.size || 8)); return {name: str(s.name, 28), item: ico(s.item), size, states: arr(s.states, 2, 4, 'states').map(x => [Math.min(size, Math.max(0, +x[0] || 0)), str(x[1], 40), x[2] ? 1 : 0])}; },
    talk: s => ({a: pair(s.a, 18), b: pair(s.b, 18), msgs: arr(s.msgs, 2, 6, 'msgs').map(m => { if (!/^[<>]$/.test(m[0])) throw new Error('msg direction'); return [m[0], str(m[1], 30)]; })}),
    flow: s => ({nodes: arr(s.nodes, 3, 5, 'nodes').map(p => pair(p, 30)), item: ico(s.item), loop: !!s.loop}),
    lanes: s => ({top: pair(s.top, 40), bottom: pair(s.bottom, 40)}),
    bars: s => ({axis: str(s.axis, 44), v: arr(s.v, 3, 9, 'bars').map(x => { const n = +x[1]; if (!isFinite(n) || n < 0) throw new Error('bar value'); return [str(x[0], 10), n]; }), mark: Array.isArray(s.mark) && +s.mark[0] >= 0 && +s.mark[0] < s.v.length ? [+s.mark[0], str(s.mark[1], 36)] : null}),
    cards: s => ({title: str(s.title, 40), c: arr(s.c, 2, 4, 'cards').map(x => [ico(x[0]), str(x[1], 26), str(x[2], 40)])}),
    vs: s => ({lt: str(s.lt, 18), l: arr(s.l, 1, 4, 'left').map(x => str(x, 46)), rt: str(s.rt, 18), r: arr(s.r, 1, 4, 'right').map(x => str(x, 46))}),
    stack: s => ({title: str(s.title, 36), l: arr(s.l, 3, 7, 'layers').map(x => [str(x[0], 26), str(x[1], 40)])}),
    tree: s => { const rows = arr(s.rows, 2, 4, 'rows').map((r, i) => { arr(r, 2 ** i, 2 ** i, 'tree level ' + i); return r.map(x => str(x, 8)); }); const all = rows.flat().filter(Boolean); rows.forEach((r, i) => r.forEach((x, j) => { if (i && x && !rows[i - 1][j >> 1]) throw new Error('tree node ' + x + ' has no parent'); })); const path = (s.path || []).map(x => str(x, 8)); if (path.some(x => !all.includes(x))) throw new Error('tree path not in the tree'); return {rows, path, note: str(s.note, 60)}; },
    cells: s => { const a = arr(s.a, 3, 8, 'cells').map(x => str(x, 6)); return {a, steps: arr(s.steps, 1, 5, 'steps').map(x => { const h = [].concat(x[0]).map(Number); if (h.some(i => !(i >= 0 && i < a.length))) throw new Error('cell position'); return [h, str(x[1], 46)]; }), end: Array.isArray(s.end) && s.end.length >= 1 && s.end.length <= 8 ? s.end.map(x => str(x, 6)) : null}; },
    graph: s => { const n = arr(s.n, 3, 7, 'graph nodes').map(x => str(x, 8)); const e = arr(s.e, 2, 14, 'edges').map(x => { if (!n.includes(str(x[0], 8)) || !n.includes(str(x[1], 8))) throw new Error('edge to unknown node'); return [str(x[0], 8), str(x[1], 8), str(x[2], 6)]; }); const path = (s.path || []).map(p => { const a = str(p[0], 8), b = str(p[1], 8); if (!e.some(x => (x[0] === a && x[1] === b) || (x[0] === b && x[1] === a))) throw new Error('path edge ' + a + b + ' does not exist'); return [a, b]; }); return {n, e, path, arrows: !!s.arrows, note: str(s.note, 50)}; },
    table: s => { const head = arr(s.head, 2, 6, 'head').map(x => str(x, 14)); const rows = arr(s.rows, 1, 6, 'rows').map(r => { arr(r, head.length, head.length, 'row'); return r.map(x => str(x, 16)); }); return {head, rows, hi: (s.hi || []).map(h => { if (!(rows[+h[0]] && rows[+h[0]][+h[1]] !== undefined)) throw new Error('marked cell'); return [+h[0], +h[1]]; }), note: str(s.note, 56)}; },
    formula: s => ({f: str(s.f, 90), parts: arr(s.parts, 1, 4, 'parts').map(x => [str(x[0], 18), str(x[1], 44)])}),
    last: s => ({l: arr(s.l, 1, 3, 'last').map(p => pair(p, 56))})
  };
  const TAMIL = /[\u0B80-\u0BFF]/;
  function shape(o, one) {
    if (!SH[o.k]) throw new Error('unknown kind ' + o.k);
    const en = str(o.en, 400), ta = str(o.ta, 700), cap = str(o.cap, 70);
    if (en.split(' ').length < 6 || en.split(' ').length > 48) throw new Error('"en" must have 12 to 32 words: ' + o.k);
    if (!TAMIL.test(ta) || ta.split(' ').length < 5) throw new Error('"ta" missing: ' + o.k);
    if (/[\u0B80-\u0BFF][a-zA-Z]/.test(ta)) throw new Error('Tamil and English joined without a space: ' + o.k);
    if (/பாக்கெட்|சர்வர்|நெட்வொர்க்|டிலே|கம்ப்யூட்டர்|மெசேஜ்|டேட்டா|புரோகிராம்|சிஸ்டம்|மற்றும்|செய்யப்படு/.test(ta)) throw new Error('English words must be in English letters, and no literary Tamil: ' + o.k);
    if (!cap) throw new Error('cap missing');
    return Object.assign({k: o.k, cap, en, ta}, SH[o.k](o));
  }
  function check(o) { const s = arr(o.s, 6, 9, 'scenes').map(x => shape(x)); if (s[0].k !== 'story') throw new Error('scene 1 must be "story"'); if (s[s.length - 1].k !== 'last') throw new Error('the last scene must be "last"'); if (new Set(s.map(x => x.k)).size < 5) throw new Error('use at least 5 different kinds'); return s; }
  async function one(k) {
    const [sid, u, i] = k.split(':'), L = window.semoraTopic(sid, +u, +i); let s = null, extra = '', m = '';
    for (let t = 0; t < 4 && !s; t++) { const o = await call(PROMPT(L) + extra, W, .7); try { s = check(o); m = o._m; } catch (e) { extra = '\n\nYour last reply was refused: ' + e.message + '. Write the whole story again and correct this.'; G.log.push(k + ' ' + e.message.slice(0, 70)); } }
    if (!s) throw new Error('no valid story');
    let n = 0; try { const pool = W.filter(x => x.n !== m && x.n.includes('lite')), c = await call(CHECK(L, s), pool.length ? pool : W, .1); if (c && c.ok === false && Array.isArray(c.fix)) c.fix.forEach(f => { try { const z = shape(f.scene); if (s[f.i] && (f.i > 0 || z.k === 'story') && (f.i < s.length - 1 || z.k === 'last')) { s[f.i] = z; n++; G.log.push(k + ' #' + f.i + ' fixed: ' + str(f.why, 80)); } } catch (e) {} }); } catch (e) { G.log.push(k + ' unchecked'); }
    G.fixes += n; G.st[k] = {s, m, n}; await keep();
  }
  G.keys = []; for (const sid of ['cnm', 'dsa', 'iot', 'pca', 'oose', 'or', 'adslab', 'nplab']) for (let u = 0; u < 5; u++) for (let i = 0; i < 14; i++) { let L = null; try { L = window.semoraTopic(sid, u, i); } catch (e) {} if (L) G.keys.push(sid + ':' + u + ':' + i); }
  G.one = one; G.go = async (list, par) => { const q = (list || G.keys).filter(k => !G.st[k]); G.todo = q.length; G.state = 'running'; await Promise.all(Array.from({length: par || 4}, async () => { while (q.length && G.state === 'running') { const k = q.shift(); try { await one(k); delete G.errs[k]; } catch (e) { G.errs[k] = String(e.message || e).slice(0, 80); if (/daily/.test(G.errs[k])) { G.state = 'limit'; } } G.todo = q.length; } })); if (G.state === 'running') G.state = 'done'; };
})();
