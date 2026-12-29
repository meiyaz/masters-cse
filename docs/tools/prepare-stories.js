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
  /* the first whole object of a reply; some models write more text after it, or a comma too many */
  const first = t => { const go = x => { try { return JSON.parse(x); } catch (e) { const m = /after JSON at position (\d+)/.exec(e.message); if (m) return JSON.parse(x.slice(0, +m[1])); throw e; } }; try { return go(t); } catch (e) { return go(t.replace(/,\s*([}\]])/g, '$1')); } };
  async function call(prompt, pool, temp) {
    for (let k = 0; k < 16; k++) {
      const live = pool.filter(m => !m.dead); if (!live.length) throw new Error('daily limit');
      const m = live.slice().sort((a, b) => a.next - b.next)[0], now = Date.now(), at = Math.max(now, m.next); m.next = at + (m.n.includes('lite') ? 4300 : 7000); await wait(at - now); G.calls++;
      const c = new AbortController(), t = setTimeout(() => c.abort(), 80000);
      try {
        const r = await fetch(B + m.n + ':generateContent', {method: 'POST', signal: c.signal, headers: {'Content-Type': 'application/json', 'x-goog-api-key': KEY}, body: JSON.stringify({contents: [{role: 'user', parts: [{text: prompt}]}], generationConfig: {responseMimeType: 'application/json', temperature: temp, maxOutputTokens: 9000}})});
        const j = await r.json();
        if (r.ok) { const s = j.candidates[0].content.parts.filter(p => !p.thought).map(p => p.text || '').join(''); const o = first(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); o._m = m.n; return o; }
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
- No pet names such as தம்பி, கண்ணா, செல்லம். No literary endings such as "ஆகும்", "உள்ளது", "செய்யப்படுகிறது".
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
PICTURES MUST BE TRUE
- "bars" only for real numbers from the notes or a small correct example, never invented heights. "queue" only for something that really fills up or waits in a line. "cells" only for an array, a row of data or an expression. For a list of types or steps use "cards", "flow" or "table".
- "talk": the two sides must really send these messages, in this order and direction.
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
  const cut = (t, n) => { if (t.length <= n) return t; const c = t.slice(0, n + 1), i = c.lastIndexOf(' '); return (i > n * .5 ? c.slice(0, i) : t.slice(0, n)).replace(/[\s,;:&+-]+(and|or|of|the|to|a|in|for|with|without)?$/i, '').trim(); };
  const str = (x, n) => typeof x === 'string' ? cut(x.replace(/\s*[\u2014\u2013]\s*/g, ' - ').replace(/\*\*/g, '').replace(/\s+/g, ' ').trim(), n) : typeof x === 'number' ? String(x) : '';
  const seg = typeof Intl.Segmenter === 'function' ? new Intl.Segmenter() : null;
  const ico = x => { x = str(x, 16); const a = seg ? [...seg.segment(x)].map(z => z.segment) : [...x]; const e = a.find(z => /\p{Extended_Pictographic}|\p{Regional_Indicator}|[0-9]\uFE0F/u.test(z)); return e || '🔹'; };
  const arr = (x, a, b, w) => { if (!Array.isArray(x) || x.length < a || x.length > b) throw new Error(w + ' needs ' + a + ' to ' + b + ' items'); return x; };
  const pair = (p, n) => { arr(p, 2, 4, 'pair'); return [ico(p[0]), str(p[1], n)]; };
  const SH = {
    story: s => ({place: ico(s.place), name: str(s.name, 26), item: ico(s.item), state: str(s.state, 26), ok: !!s.ok}),
    word: s => ({title: str(s.title, 44), icon: ico(s.icon), points: arr(s.points, 1, 3, 'points').map(p => pair(p, 44))}),
    queue: s => { const size = Math.min(10, Math.max(3, +s.size || 8)); return {name: str(s.name, 28), item: ico(s.item), size, states: arr(s.states, 2, 4, 'states').map(x => [Math.min(size, Math.max(0, +x[0] || 0)), str(x[1], 40), x[2] ? 1 : 0])}; },
    talk: s => ({a: pair(s.a, 18), b: pair(s.b, 18), msgs: arr(s.msgs, 2, 6, 'msgs').map(m => { if (!/^[<>]$/.test(m[0])) throw new Error('msg direction'); return [m[0], str(m[1], 30)]; })}),
    flow: s => ({nodes: arr(s.nodes, 3, 5, 'nodes').map(p => pair(p, 30)), item: ico(s.item), loop: !!s.loop}),
    lanes: s => ({top: pair(s.top, 40), bottom: pair(s.bottom, 40)}),
    bars: s => ({axis: str(s.axis, 44), v: arr(s.v, 2, 9, 'bars').map(x => { const n = +x[1]; if (!isFinite(n) || n < 0) throw new Error('bar value'); return [str(x[0], 10), n]; }), mark: Array.isArray(s.mark) && +s.mark[0] >= 0 && +s.mark[0] < s.v.length ? [+s.mark[0], str(s.mark[1], 36)] : null}),
    cards: s => ({title: str(s.title, 40), c: arr(s.c, 2, 4, 'cards').map(x => [ico(x[0]), str(x[1], 26), str(x[2], 40)])}),
    vs: s => ({lt: str(s.lt, 18), l: arr(s.l, 1, 4, 'left').map(x => str(x, 46)), rt: str(s.rt, 18), r: arr(s.r, 1, 4, 'right').map(x => str(x, 46))}),
    stack: s => ({title: str(s.title, 36), l: arr(s.l, 3, 7, 'layers').map(x => [str(x[0], 26), str(x[1], 40)])}),
    tree: s => { const rows = arr(s.rows, 2, 4, 'rows').map((r, i) => { arr(r, 2 ** i, 2 ** i, 'tree level ' + i); return r.map(x => str(x, 8)); }); const all = rows.flat().filter(Boolean); rows.forEach((r, i) => r.forEach((x, j) => { if (i && x && !rows[i - 1][j >> 1]) throw new Error('tree node ' + x + ' has no parent'); })); const path = (s.path || []).map(x => str(x, 8)); if (path.some(x => !all.includes(x))) throw new Error('tree path not in the tree'); return {rows, path, note: str(s.note, 60)}; },
    cells: s => { const a = arr(s.a, 2, 8, 'cells').map(x => str(x, 11)); return {a, steps: arr(s.steps, 1, 5, 'steps').map(x => { const h = [].concat(x[0]).map(Number); if (h.some(i => !(i >= 0 && i < a.length))) throw new Error('cell position'); return [h, str(x[1], 46)]; }), end: Array.isArray(s.end) && s.end.length >= 1 && s.end.length <= 8 ? s.end.map(x => str(x, 11)) : null}; },
    graph: s => { const n = arr(s.n, 3, 7, 'graph nodes').map(x => str(x, 8)); const e = arr(s.e, 2, 14, 'edges').map(x => { if (!n.includes(str(x[0], 8)) || !n.includes(str(x[1], 8))) throw new Error('edge to unknown node'); return [str(x[0], 8), str(x[1], 8), str(x[2], 10)]; }); const path = (s.path || []).map(p => { const a = str(p[0], 8), b = str(p[1], 8); if (!e.some(x => (x[0] === a && x[1] === b) || (x[0] === b && x[1] === a))) throw new Error('path edge ' + a + b + ' does not exist'); return [a, b]; }); return {n, e, path, arrows: !!s.arrows, note: str(s.note, 50)}; },
    table: s => { const all = [].concat(s.head, ...(Array.isArray(s.rows) ? s.rows : [])).map(String), long = all.find(x => x.length > 18); if (long) throw new Error('table: "' + long.slice(0, 40) + '" is too long, at most 14 characters in a cell'); const head = arr(s.head, 2, 6, 'head').map(x => str(x, 18)); const rows = arr(s.rows, 1, 6, 'rows').map(r => { arr(r, head.length, head.length, 'row'); return r.map(x => str(x, 18)); }); return {head, rows, hi: (s.hi || []).map(h => { if (!(rows[+h[0]] && rows[+h[0]][+h[1]] !== undefined)) throw new Error('marked cell'); return [+h[0], +h[1]]; }), note: str(s.note, 56)}; },
    formula: s => ({f: str(s.f, 90), parts: arr(s.parts, 1, 4, 'parts').map(x => [str(x[0], 18), str(x[1], 44)])}),
    last: s => ({l: arr(s.l, 1, 3, 'last').map(p => pair(p, 56))})
  };
  const TL = [['நெட்வொர்க்', 'network'], ['பாக்கெட்', 'packet'], ['டைம்', 'time'], ['டிலே', 'delay'], ['ஃபார்முலா', 'formula'], ['பார்முலா', 'formula'], ['சர்வர்', 'server'], ['சிஸ்டம்', 'system'], ['பெர்ஃபார்மன்ஸ்', 'performance'], ['பெர்பார்மன்ஸ்', 'performance'], ['ரிசல்ட்', 'result'], ['புரோகிராம்', 'program'], ['ப்ரோக்ராம்', 'program'], ['மெத்தட்', 'method'], ['சொல்யூஷன்', 'solution'], ['டேட்டா', 'data'], ['லோட்', 'load'], ['கம்பைலர்', 'compiler'], ['வேல்யூ', 'value'], ['எக்ஸாம்', 'exam'], ['யூஸ்', 'use'], ['லூப்', 'loop'], ['பஃபர்', 'buffer'], ['ஆப்டிமல்', 'optimal'], ['கம்ப்யூட்டர்', 'computer'], ['மெமரி', 'memory'], ['ஸ்விட்ச்', 'switch'], ['அல்காரிதம்', 'algorithm'], ['ரேஷியோ', 'ratio'], ['கனெக்ஷன்', 'connection'], ['மெசேஜ்', 'message'], ['சிக்னல்', 'signal'], ['சென்சார்', 'sensor'], ['டிவைஸ்', 'device'], ['சாஃப்ட்வேர்', 'software'], ['ஹார்ட்வேர்', 'hardware'], ['ஹார்டுவேர்', 'hardware'], ['ஆப்ஜெக்ட்', 'object'], ['கிளாஸ்', 'class'], ['நோட்', 'node'], ['புராசஸ்', 'process'], ['ப்ராசஸ்', 'process'], ['ப்ராஜெக்ட்', 'project'], ['புராஜெக்ட்', 'project'], ['யூசர்', 'user'], ['கஸ்டமர்', 'customer'], ['மெஷின்', 'machine'], ['மஷின்', 'machine'], ['மெசின்', 'machine'], ['டைரக்ட்', 'direct'], ['லேயர்', 'layer'], ['லிங்க்', 'link'], ['ஸ்பீடு', 'speed'], ['கண்ட்ரோல்', 'control'], ['ஸ்டெப்', 'step'], ['சைஸ்', 'size'], ['டயக்ராம்', 'diagram'], ['பாயிண்ட்', 'point'], ['ஆன்சர்', 'answer'], ['ஈக்குவல்ஸ்', 'equals'], ['டிவைடெட்', 'divided'], ['ஆஃப்', 'of'], ['இன்டு', 'into'], ['பெஞ்ச்மார்க்', 'benchmark'], ['டெஸ்ட்', 'test'], ['ஆவரேஜ்', 'average'], ['கரெக்ட்', 'correct'], ['எம்பெடட்', 'embedded'], ['கம்ப்ரஷன்', 'compression'], ['நெகட்டிவ்', 'negative'], ['பாசிட்டிவ்', 'positive'], ['பெஸ்ட்', 'best'], ['சுவிட்ச்', 'switch'], ['கெப்பாசிட்டி', 'capacity'], ['மேனேஜ்', 'manage'], ['என்ட்ரன்ஸ்', 'entrance'], ['மார்க் ப', 'mark ப'], ['பிட்', 'bit'], ['கியூ', 'queue'], ['ஃபுல்', 'full'], ['புல்லா', 'full-ஆ'], ['சேவ்', 'save'], ['செட்', 'set'], ['ஸ்டார்ட்', 'start'], ['பினிஷ்', 'finish'], ['ஃபாஸ்ட்', 'fast'], ['ரேட்', 'rate'], ['லிமிட்', 'limit'], ['ஹெட்டர்', 'header'], ['ரிசோர்ஸ்', 'resource'], ['அட்ரஸ்', 'address'], ['ப்ராப்ளம்', 'problem'], ['ப்ரோட்டோகால்', 'protocol'], ['புரோட்டோகால்', 'protocol'], ['ஃப்ரேம்', 'frame'], ['ட்ராஃபிக்', 'traffic'], ['டிராஃபிக்', 'traffic'], ['டிராபிக்', 'traffic'], ['கான்செப்ட்', 'concept'], ['சர்வீஸ்', 'service'], ['செகண்ட்', 'second'], ['சப்ஜெக்ட்', 'subject'], ['கண்டிஷன்', 'condition'], ['ஃபங்ஷன்', 'function'], ['பங்க்ஷன்', 'function'], ['ஃபைல்', 'file'], ['சாப்ட்வேர்', 'software'], ['இன்டர்நெட்', 'internet'], ['ரௌட்டர்', 'router'], ['ரவுட்டர்', 'router'], ['ஆப்பரேஷன்', 'operation'], ['ஆபரேஷன்', 'operation'], ['ஸ்டோர்', 'store'], ['ஸ்டாக்', 'stack'], ['ஹீப்', 'heap'], ['ட்ரீ', 'tree'], ['கிராஃப்', 'graph'], ['ஆக்டிவிட்டி', 'activity'], ['டிசைன்', 'design'], ['மாடல்', 'model'], ['பேட்டர்ன்', 'pattern'], ['ரிக்வெஸ்ட்', 'request'], ['ரெஸ்பான்ஸ்', 'response']];
  const slips = s => TL.reduce((n, [a]) => n + s.split(a).length - 1, 0), VW = {'ை': 'ஐ', 'ா': 'ஆ', 'ி': 'இ', 'ீ': 'ஈ', 'ு': 'உ', 'ூ': 'ஊ', 'ெ': 'எ', 'ே': 'ஏ', 'ொ': 'ஒ', 'ோ': 'ஓ', 'ௌ': 'ஔ'};
  /* "பாக்கெட்டை" -> "packet-ஐ", "சர்வருக்கு" -> "server-க்கு", "பாக்கெட்ஸ்" -> "packets" */
  const mend = s => { const NB = '(?<![\\u0B80-\\u0BFF])', R = (x, f) => new RegExp(NB + x, 'g' + (f || '')); for (const [a, b] of TL) { const st = a.replace(/்$/, ''); if (!s.includes(st)) continue; const c = st.slice(-1);
    if (a !== st) s = s.replace(R(a + 'ஸ்'), b + 's').replace(R(a + c + '([ைாிீுூெேொோௌ])'), (_, x) => b + '-' + VW[x]).replace(R(st + 'ுக்கு'), b + '-க்கு').replace(R(st + '([ைாிீுூெேொோௌ])'), (_, x) => b + '-' + VW[x]);
    s = s.replace(R(a + '(?=[\\u0B80-\\u0BFF])'), b + '-').replace(R(a), b); }
    return s.replace(/--+/g, '-').replace(/([A-Za-z])-ஸ்/g, '$1s').replace(/([A-Za-z])-டை(?=[\s.,])/g, '$1-ஐ'); };

  const TR = /ஃ|ஷ|ஸ்[கடதபமரவல]|க்ஸ|ட்ஸ|ப்[ரல]|க்[ரல]|ட்ர|பிள[ாே]|பிளா|மென்ட்|[ங்ட்]கிங்|டிங்|லிங்|ஜெ|ஜே|ஜ்|ன்ட்|ர்ட்|ல்ட்|ஸ்ஸ்|[டட்]டேட்|லேட்|ரேட்|ரூட்|லிஸ்|சைட்|மிட்|டேட்டா|டைம்|டைன|பேஸ்|ஆப்|காஸ்ட்|ல்ஸ்|ர்ஸ்|ன்ஸ்|ஒர்க்|வொர்க்/g, LEG = /(கஷ்ட|விஷய|வருஷ|சந்தோஷ|நிமிஷ|விசேஷ|ஜெயி|ஜாஸ்தி|புஷ்ப|ராஜ|பூஜை|மேஜை|பஸ்)[\u0B80-\u0BFF]*/g, tr = t => (t.replace(LEG, '').match(TR) || []).length;
  const hy = t => t.replace(/([A-Za-z0-9)]) (ல|ஐ|க்கு|ஓட|ஆ|உம்|ன்னு|ஆல|னு|லயும்|லேயே|ஆன)(?=[\s.,?!]|$)/g, '$1-$2').replace(/([A-Za-z0-9]) [அவ](?=[\s.,?!]|$)/g, '$1-ஐ');
  const TW = {"ஃபாலோ": "follow", "அட்வான்ஸ்டு": "advanced", "அண்ட்": "and", "அப்டேட்": "update", "ஆட்டோமேட்டிக்கா": "automatic-ஆ", "ஆபரேட்டிங்": "operating", "எடிட்": "edit", "கிரியேட்": "create", "கிளீன்": "clean", "கோல்": "goal", "சக்சஸ்": "success", "சான்ஸ்": "chance", "சால்வ்": "solve", "சிம்பிளா": "simple-ஆ", "செக்": "check", "செக்யூர்": "secure", "சேஃபா": "safe-ஆ", "சேஞ்ச்": "change", "டாக்": "talk", "ட்ரை": "try", "பிரவுசர்": "browser", "பிராக்டீஸ்": "practice", "பேப்பர்": "paper", "பேஸ்": "base", "மார்க்": "mark", "மிஸ்": "miss", "மூவ்": "move", "மெயின்": "main", "மெயினான": "main-ஆன", "மொபைல்": "mobile", "யூனிட்": "unit", "ரிசோர்சஸ்": "resources", "ரியல்": "real", "ரீச்": "reach", "ரூல்ஸ்": "rules", "ரூல்": "rule", "ரெக்கார்ட்": "record", "லிஸ்ட்": "list", "லேட்டா": "late-ஆ", "லேட்": "late", "லேப்டாப்": "laptop", "வர்க்": "work", "ஒர்க்": "work", "வொர்க்": "work", "வெப்": "web", "வெயிட்": "wait", "ஆர்டர்": "order", "நம்பர்": "number", "ஷேர்": "share", "ஸ்டேட்": "state", "ஸ்பெஷல்": "special", "ஹெல்ப்": "help", "ஹேண்டில்": "handle", "ஸ்லைடு": "slide", "போன்": "phone", "டிக்கெட்": "ticket", "பஸ்": "bus", "ஹாஸ்டல்": "hostel", "கிளாஸ்": "class", "ஷாப்": "shop", "டோக்கன்": "token", "லாக்": "lock", "கீ": "key", "ஃபைல்": "file", "பைல்": "file", "ஆன்சர்": "answer", "ஸ்டூடண்ட்": "student", "ஸ்டூடண்ட்ஸ்": "students"};
  /* more word pairs and repairs, collected while reading the finished stories (kept in this browser) */
  const XT = await new Promise(ok => { const r = db.transaction('l').objectStore('l').get('tw'); r.onsuccess = () => ok(r.result || {}); r.onerror = () => ok({}); }); Object.assign(TW, XT.map || {});
  const RX = (XT.rx || []).map(([a, b]) => [new RegExp(a, 'g'), b]);
  const tam = t => { for (const a in TW) t = t.replace(new RegExp('(?<![\\u0B80-\\u0BFF])' + a + '(?![\\u0B80-\\u0BFF])', 'g'), TW[a]); t = hy(mend(t)).replace(/ மற்றும் /g, ', ').replace(/([A-Za-z0-9])(?=(?:னு|ன்னு|ன்னா|னா|ங்கிற|ங்கற|ங்கிறது|ங்கறது|ல|ஐ|ஓட|உம்|க்கு|ஆ)(?![\u0B80-\u0BFF]))/g, '$1-').replace(/([A-Za-z])-அ(?=[\s,.])/g, '$1-ஐ').replace(/,? ?(தம்பி|கண்ணா|செல்லங்களா|செல்லம்|தங்கம்|மக்களே|மாணவர்களே)(?=[,.!?])/g, '').replace(/^(தம்பி|கண்ணா|செல்லம்|தங்கம்|மக்களே|மாணவர்களே),? /, '').replace(/  +/g, ' '); for (const [a, b] of RX) t = t.replace(a, b); return t; };
  const TAMIL = /[\u0B80-\u0BFF]/;
  /* what is wrong with the spoken lines of a scene; '' when they are fine */
  function say(x) {
    const we = x.en.split(' ').length, wt = x.ta.split(' ').length, b = x.en + ' ' + x.ta;
    if (we < 6 || we > 48) return '"en" must have 12 to 32 words';
    if (!TAMIL.test(x.ta) || wt < 5) return '"ta" is missing';
    if (wt > 48) return '"ta" is too long, at most 32 words';
    if ((x.ta.match(/[\u0B80-\u0BFF]/g) || []).length < x.ta.length * .25) return '"ta" must be Tamil in Tamil letters, only the English words in English letters';
    if (/[\u0B80-\u0BFF][a-zA-Z]/.test(x.ta)) return 'a space is missing between a Tamil and an English word';
    if (tr(x.ta) > 0) return 'English words are written in Tamil letters: ' + (x.ta.match(/[\u0B80-\u0BFF]+/g) || []).filter(w => tr(w)).slice(0, 6).join(', ') + '. Write them in English letters';
    if (/மற்றும்|செய்யப்படு|செய்கிறது|உள்ளது|என்றால்/.test(x.ta)) return 'no literary Tamil, only spoken Tamil';
    if (/[\u0600-\u06FF\u0900-\u0B7F\u0C00-\u0DFF\u4E00-\u9FFF]/.test(b)) return 'a letter of another language';
    if (TAMIL.test(x.en + x.cap)) return '"en" must be English';
    if (/[=^*<>|{}\[\]+\u2192\u2264\u2265]/.test(b)) return 'symbols are read aloud: say them in words, for example "plus", "is equal to", "greater than"';
    return '';
  }
  function shape(o) {
    if (!SH[o.k]) throw new Error('unknown kind ' + o.k);
    const en = str(o.en, 400), ta = tam(str(o.ta, 700)), cap = str(o.cap, 70);
    if (!cap) throw new Error('cap missing');
    return Object.assign({k: o.k, cap, en, ta}, SH[o.k](o));
  }
  const LINES = (L, s, bad) => `You are Semora, a cheerful young engineering college teacher in Tamil Nadu. You speak while a small animated picture is shown. Topic: ${L.title}. Write the spoken lines of these scenes again and correct what is wrong. Keep the same facts.
- "en": 1 to 3 very short sentences, 12 to 32 words in all, simple spoken Indian English.
- ${TA}
- Right: "Router-ல packets அதிகமா வந்தா queue நிறைஞ்சிடும், அதனால சில packets drop ஆயிடும்." Wrong: "ரூட்டர்ல பாக்கெட்ஸ் அதிகமா வந்தா க்யூ நிறைஞ்சிடும்".
- They are read aloud: no symbols such as = + * < >, no brackets. Say them in words.
Reply with one JSON object: {"l":[{"i":0,"en":"...","ta":"..."}]} with exactly these scenes: ${bad.map(b => b[0]).join(', ')}.

${bad.map(([i, w]) => JSON.stringify({i, caption: s[i].cap, en: s[i].en, ta: s[i].ta, wrong: w})).join('\n')}`;
  function check(o) { const s = arr(o.s, 6, 9, 'scenes').map(x => shape(x)); if (s[0].k !== 'story') throw new Error('scene 1 must be "story"'); if (s[s.length - 1].k !== 'last') throw new Error('the last scene must be "last"'); if (new Set(s.map(x => x.k)).size < 5) throw new Error('use at least 5 different kinds'); return s; }
  async function one(k) {
    const [sid, u, i] = k.split(':'), L = window.semoraTopic(sid, +u, +i); let s = null, extra = '', m = '';
    for (let t = 0; t < 4 && !s; t++) { const o = await call(PROMPT(L) + extra, W, .7); try { s = check(o); m = o._m; } catch (e) { extra = '\n\nYour last reply was refused: ' + e.message + '. Write the whole story again and correct this.'; G.log.push(k + ' ' + e.message.slice(0, 70)); } }
    if (!s) throw new Error('no valid story');
    const bads = () => s.map((x, i) => [i, say(x)]).filter(x => x[1]);
    for (let t = 0, b; (b = bads()).length; t++) { if (t > 4) throw new Error('spoken lines: ' + b[0][1].slice(0, 60)); const o = await call(LINES(L, s, b), W, .5); G.lines = (G.lines || 0) + 1; for (const x of Array.isArray(o.l) ? o.l : []) { const z = s[x.i]; if (!z || !b.some(y => y[0] === +x.i)) continue; const n = Object.assign({}, z, {en: str(x.en, 400) || z.en, ta: tam(str(x.ta, 700)) || z.ta}); if (!say(n) || t < 2) { z.en = n.en; z.ta = n.ta; } } }
    let n = 0; try { const pool = W.filter(x => x.n !== m && x.n.includes('lite')), c = await call(CHECK(L, s), pool.length ? pool : W, .1); if (c && c.ok === false && Array.isArray(c.fix)) c.fix.forEach(f => { try { const z = shape(f.scene); if (say(z)) return; if (s[f.i] && (f.i > 0 || z.k === 'story') && (f.i < s.length - 1 || z.k === 'last')) { s[f.i] = z; n++; G.log.push(k + ' #' + f.i + ' fixed: ' + str(f.why, 80)); } } catch (e) {} }); } catch (e) { G.log.push(k + ' unchecked'); }
    G.fixes += n; G.st[k] = {s, m, n}; await keep();
  }
  const HAVE = new Set(window.semoraSto.keys);
  G.keys = []; for (const sid of ['cnm', 'dsa', 'iot', 'pca', 'oose', 'or', 'adslab', 'nplab', 'dbt', 'aos', 'wpd', 'mbd', 'cot', 'rmi', 'aoslab', 'wplab', 'erw', 'pdl', 'rps']) for (let u = 0; u < 5; u++) for (let i = 0; i < 14; i++) { let L = null; try { L = window.semoraTopic(sid, u, i); } catch (e) {} if (L && !HAVE.has(sid + ':' + u + ':' + i)) G.keys.push(sid + ':' + u + ':' + i); }
  G.one = one; G.go = async (list, par) => { const q = (list || G.keys).filter(k => !G.st[k]); G.todo = q.length; G.state = 'running'; await Promise.all(Array.from({length: par || 4}, async () => { while (q.length && G.state === 'running') { const k = q.shift(); try { await one(k); delete G.errs[k]; } catch (e) { G.errs[k] = String(e.message || e).slice(0, 80); if (/daily/.test(G.errs[k])) { G.state = 'limit'; } } G.todo = q.length; } })); if (G.state === 'running') G.state = 'done'; };
})();
