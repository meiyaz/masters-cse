/* Prepares the offline Semora lessons (English and Tamil) for every topic with the Gemini key in docs/local-key.json.
   Run it in the browser console of the local site (start-local.cmd). It skips finished topics, so it can be run again.
   It saves docs/lessons-en.json and docs/lessons-ta.json; run make_index25.py afterwards. */
(async () => {
  const KEY = (await (await fetch('local-key.json')).json()).k, B = 'https://generativelanguage.googleapis.com/v1beta/models/';
  /* progress is kept in the browser too, so a closed window loses nothing */
  const db = await new Promise((ok, no) => { const r = indexedDB.open('semora-lessons', 1); r.onupgradeneeded = () => r.result.createObjectStore('l'); r.onsuccess = () => ok(r.result); r.onerror = no; });
  const keep = l => new Promise(ok => { const x = db.transaction('l', 'readwrite'); x.objectStore('l').put(G[l], l); x.oncomplete = x.onerror = ok; });
  const kept = l => new Promise(ok => { const r = db.transaction('l').objectStore('l').get(l); r.onsuccess = () => ok(r.result || {}); r.onerror = () => ok({}); });
  const load = async l => { try { return await (await fetch('lessons-' + l + '.json?t=' + Date.now(), {cache: 'reload'})).json(); } catch (e) { return {}; } };
  const G = window.GEN = {en: Object.assign(await load('en'), await kept('en')), ta: Object.assign(await load('ta'), await kept('ta')), done: 0, total: 0, calls: 0, errs: [], state: 'running', log: [], only: window.GEN_ONLY || null}; if (window.GEN_FRESH) { G.en = {}; G.ta = {}; }
  for (const k in G.ta) if (/[\u0B80-\u0BFF][a-zA-Z]/.test(JSON.stringify(G.ta[k].s.map(x => x.t + x.m + x.e)))) delete G.ta[k];
  const wait = ms => new Promise(r => setTimeout(r, ms)), clean = t => String(t || '').replace(/\s*[\u2014\u2013]\s*/g, ' - ').replace(/\*\*/g, '').replace(/\s+/g, ' ').trim();
  const M = [{n: 'gemini-3.5-flash-lite', next: 0, dead: false}, {n: 'gemini-3.1-flash-lite', next: 0, dead: false}], GAP = 4300;
  async function call(prompt) {
    for (let k = 0; k < 14; k++) {
      const live = M.filter(m => !m.dead); if (!live.length) throw new Error('daily limit');
      const m = live.sort((a, b) => a.next - b.next)[0], now = Date.now(), at = Math.max(now, m.next); m.next = at + GAP; await wait(at - now); G.calls++;
      const c = new AbortController(), t = setTimeout(() => c.abort(), 45000);
      try {
        const r = await fetch(B + m.n + ':generateContent', {method: 'POST', signal: c.signal, headers: {'Content-Type': 'application/json', 'x-goog-api-key': KEY}, body: JSON.stringify({contents: [{role: 'user', parts: [{text: prompt}]}], generationConfig: {responseMimeType: 'application/json', temperature: .6, maxOutputTokens: 8192}})});
        const j = await r.json(); if (r.ok) { const s = j.candidates[0].content.parts.filter(p => !p.thought).map(p => p.text || '').join(''); return JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); }
        const msg = (j.error && j.error.message) || ''; G.log.push(m.n + ' ' + r.status + ' ' + msg.slice(0, 90)); if (G.log.length > 30) G.log.shift();
        if (r.status === 429) { if (/per ?day|PerDay/i.test(JSON.stringify(j))) m.dead = true; else m.next = Date.now() + 1000 * Math.min(65, +((/retry in ([\d.]+)/i.exec(msg) || [])[1] || 30) + 1); } else m.next = Date.now() + 30000;
      } catch (e) { G.log.push(m.n + ' ' + String(e).slice(0, 60)); m.next = Date.now() + 3000; } finally { clearTimeout(t); }
    }
    throw new Error('gave up');
  }
  const head = L => `Subject: ${L.subject}\n${L.where}\nTopic: ${L.title}\n`;
  const facts = `- Facts, numbers, formulas and worked results must match the NOTES exactly. Copy them, never recompute, never add technical facts that are not in the notes.
- EXPLAIN, do not recite. In every step make the student understand WHY it is needed, HOW it works and WHAT happens if a value goes up or down. Do not just list the lines of the notes one after another.
- It is read aloud by a voice. So never read a formula symbol by symbol and never say "subscript", "figure 0", "the notes", "as shown". Put the formula or key line in "f" (shown on screen, written normally with symbols, copied exactly from the notes) and in "t" say in plain words what that formula tells us.
- No greetings, no lists, no markdown, no brackets in "t", "m" and "e".
- Together the steps (with their "f" lines) must cover every important point a student needs to write a full exam answer on this topic.`;
  const EN = L => `You are Semora, a friendly tutor explaining to one M.E. Computer Science student in India, in simple spoken Indian English.
${facts}
- Very simple words, short sentences. Give the full form the first time you use an abbreviation.
Example of the style (from another topic, do not copy it): "Imagine a bucket with a small hole at the bottom. You may pour water fast or slow, but it always drips out at the same speed. The leaky bucket does the same with packets. The host may send a sudden burst, but the bucket holds the packets in a queue and lets them out at one steady rate. If the bucket is full, new packets spill over, which means they are dropped. So the network never sees a sudden flood."
${head(L)}FIGURES in the notes: ${L.figs.length ? L.figs.map((f, i) => `[${i}] ${f.cap || 'diagram'} | labels: ${f.labels.join(' ; ')}`).join('\n') : 'none'}
NOTES:
${L.text}
Reply with one JSON object:
{"p":[4 to 6 step titles, each under 6 words, in teaching order],
"s":[for each step {"t":"the explanation, 4 to 7 sentences","f":"formula or key line shown on screen, or empty","m":"the same idea more simply with an everyday comparison that truly fits, 2 to 3 sentences","e":"one small concrete example with real values, from the notes if they have one, 2 to 3 sentences","k":"main point under 14 words","v":null or {"type":"figure","fig":number,"highlight":["label copied exactly"]} when a figure fits this step, else {"type":"flow","title":"","nodes":[{"id":"a","label":"short"}],"edges":[["a","b",""]],"highlight":["a"]} with 2 to 6 nodes, or {"type":"table","head":["",""],"rows":[["",""]]} with at most 3 columns and 5 rows}],
"q":[4 of {"q":"short question on this topic","a":"answer in one or two sentences"}],
"x":"how to write this in the exam for marks: what to define, which diagram to draw, which points must appear, 3 sentences"}`;
  const TA = (L, p) => `You are Semora, a much-loved engineering college teacher in Tamil Nadu, explaining to one M.E. CSE student in class, in SPOKEN Tamil.
How you talk:
- Everyday classroom Tamil (பேச்சுத் தமிழ்), the way people really speak: "வச்சுக்கோங்க", "என்ன ஆகும்னா", "அதனால தான்", "ஆயிடும்", "பண்றோம்". Never literary or news-reader Tamil. Never "மற்றும்", "ஆகும்", "உள்ளது", "செய்யப்படுகிறது".
- English words are ALWAYS written in English letters, technical or not: network, packet, time, delay, formula, server, performance, result, program, load, average. Writing English words in Tamil letters is WRONG. Wrong: "நெட்வொர்க்ல பாக்கெட் டிலே", "ஈக்குவல்ஸ்", "டிவைடெட் பை". Right: "network-ல packet delay".
- But the sentence itself must be Tamil. Do not string English phrases together with a Tamil verb at the end.
- This is NOT a translation. Do not follow the sentences of the notes. Understand the idea, close the notes, then tell it in your own way, often starting from something the student knows here: bus stand, tea shop, railway reservation counter, courier office, hostel mess, exam hall. Use a comparison only when it truly fits. Vary how steps begin.
Example of the style (from another topic, do not copy it): "ஒரு bucket அடியில சின்ன ஓட்டை இருக்குன்னு வச்சுக்கோங்க. மேல இருந்து தண்ணிய வேகமா ஊத்தினாலும் மெதுவா ஊத்தினாலும், கீழ ஒரே அளவுல தான் சொட்டும். Leaky bucket-உம் packets-க்கு இதே வேலைய தான் பண்ணுது. Host திடீர்னு நிறைய packets அனுப்பினாலும், அத ஒரு queue-ல பிடிச்சு வச்சு, ஒரே rate-ல வெளிய விடும். Bucket நிறைஞ்சுட்டா? வழியற தண்ணி மாதிரி புதுசா வர்ற packet drop ஆயிடும். அதனால தான் network-க்கு திடீர்னு load ஏறாது."
${facts}
${head(L)}STEPS to teach, in this order (${p.length} steps): ${p.map((x, i) => (i + 1) + '. ' + x).join('  ')}
NOTES:
${L.text}
Reply with one JSON object, everything except "f" in spoken Tamil as above:
{"s":[exactly ${p.length} items, one per step: {"t":"the explanation, 4 to 7 sentences","f":"formula or key line shown on screen, or empty","m":"the same idea even more simply with a different everyday comparison, 2 to 3 sentences","e":"one small concrete example with real values, from the notes if they have one, 2 to 3 sentences"}],
"q":[4 of {"q":"short question on this topic, in spoken Tamil","a":"answer in one or two sentences, in spoken Tamil"}],
"x":"how to write this in the exam for marks: what to define, which diagram to draw, which points must appear, 3 sentences, in spoken Tamil"}`;
  /* English words that slipped into Tamil letters: send it back, and mend the odd one that is left */
  const TL = [['நெட்வொர்க்', 'network'], ['பாக்கெட்', 'packet'], ['டைம்', 'time'], ['டிலே', 'delay'], ['ஃபார்முலா', 'formula'], ['பார்முலா', 'formula'], ['சர்வர்', 'server'], ['சிஸ்டம்', 'system'], ['பெர்ஃபார்மன்ஸ்', 'performance'], ['பெர்பார்மன்ஸ்', 'performance'], ['ரிசல்ட்', 'result'], ['புரோகிராம்', 'program'], ['ப்ரோக்ராம்', 'program'], ['மெத்தட்', 'method'], ['சொல்யூஷன்', 'solution'], ['டேட்டா', 'data'], ['லோட்', 'load'], ['கம்பைலர்', 'compiler'], ['வேல்யூ', 'value'], ['எக்ஸாம்', 'exam'], ['யூஸ்', 'use'], ['லூப்', 'loop'], ['பஃபர்', 'buffer'], ['ஆப்டிமல்', 'optimal'], ['கம்ப்யூட்டர்', 'computer'], ['மெமரி', 'memory'], ['ஸ்விட்ச்', 'switch'], ['அல்காரிதம்', 'algorithm'], ['ரேஷியோ', 'ratio'], ['கனெக்ஷன்', 'connection'], ['மெசேஜ்', 'message'], ['சிக்னல்', 'signal'], ['சென்சார்', 'sensor'], ['டிவைஸ்', 'device'], ['சாஃப்ட்வேர்', 'software'], ['ஹார்ட்வேர்', 'hardware'], ['ஹார்டுவேர்', 'hardware'], ['ஆப்ஜெக்ட்', 'object'], ['கிளாஸ்', 'class'], ['நோட்', 'node'], ['புராசஸ்', 'process'], ['ப்ராசஸ்', 'process'], ['ப்ராஜெக்ட்', 'project'], ['புராஜெக்ட்', 'project'], ['யூசர்', 'user'], ['கஸ்டமர்', 'customer'], ['மெஷின்', 'machine'], ['மஷின்', 'machine'], ['மெசின்', 'machine'], ['டைரக்ட்', 'direct'], ['லேயர்', 'layer'], ['லிங்க்', 'link'], ['ஸ்பீடு', 'speed'], ['கண்ட்ரோல்', 'control'], ['ஸ்டெப்', 'step'], ['சைஸ்', 'size'], ['டயக்ராம்', 'diagram'], ['பாயிண்ட்', 'point'], ['ஆன்சர்', 'answer'], ['ஈக்குவல்ஸ்', 'equals'], ['டிவைடெட்', 'divided'], ['ஆஃப்', 'of'], ['இன்டு', 'into'], ['பெஞ்ச்மார்க்', 'benchmark'], ['டெஸ்ட்', 'test'], ['ஆவரேஜ்', 'average'], ['கரெக்ட்', 'correct'], ['எம்பெடட்', 'embedded'], ['கம்ப்ரஷன்', 'compression'], ['நெகட்டிவ்', 'negative'], ['பாசிட்டிவ்', 'positive'], ['பெஸ்ட்', 'best'], ['சுவிட்ச்', 'switch'], ['கெப்பாசிட்டி', 'capacity'], ['மேனேஜ்', 'manage'], ['என்ட்ரன்ஸ்', 'entrance'], ['மார்க் ப', 'mark ப'], ['பிட்', 'bit'], ['கியூ', 'queue'], ['ஃபுல்', 'full'], ['புல்லா', 'full-ஆ'], ['சேவ்', 'save'], ['செட்', 'set'], ['ஸ்டார்ட்', 'start'], ['பினிஷ்', 'finish'], ['ஃபாஸ்ட்', 'fast'], ['ரேட்', 'rate'], ['லிமிட்', 'limit'], ['ஹெட்டர்', 'header'], ['ரிசோர்ஸ்', 'resource'], ['அட்ரஸ்', 'address'], ['ப்ராப்ளம்', 'problem'], ['ப்ரோட்டோகால்', 'protocol'], ['புரோட்டோகால்', 'protocol'], ['ஃப்ரேம்', 'frame'], ['ட்ராஃபிக்', 'traffic'], ['டிராஃபிக்', 'traffic'], ['டிராபிக்', 'traffic'], ['கான்செப்ட்', 'concept'], ['சர்வீஸ்', 'service'], ['செகண்ட்', 'second'], ['சப்ஜெக்ட்', 'subject'], ['கண்டிஷன்', 'condition'], ['ஃபங்ஷன்', 'function'], ['பங்க்ஷன்', 'function'], ['ஃபைல்', 'file'], ['சாப்ட்வேர்', 'software'], ['இன்டர்நெட்', 'internet'], ['ரௌட்டர்', 'router'], ['ரவுட்டர்', 'router'], ['ஆப்பரேஷன்', 'operation'], ['ஆபரேஷன்', 'operation'], ['ஸ்டோர்', 'store'], ['ஸ்டாக்', 'stack'], ['ஹீப்', 'heap'], ['ட்ரீ', 'tree'], ['கிராஃப்', 'graph'], ['ஆக்டிவிட்டி', 'activity'], ['டிசைன்', 'design'], ['மாடல்', 'model'], ['பேட்டர்ன்', 'pattern'], ['ரிக்வெஸ்ட்', 'request'], ['ரெஸ்பான்ஸ்', 'response']];
  const slips = s => TL.reduce((n, [a]) => n + s.split(a).length - 1, 0), VW = {'ை': 'ஐ', 'ா': 'ஆ', 'ி': 'இ', 'ீ': 'ஈ', 'ு': 'உ', 'ூ': 'ஊ', 'ெ': 'எ', 'ே': 'ஏ', 'ொ': 'ஒ', 'ோ': 'ஓ', 'ௌ': 'ஔ'};
  /* "பாக்கெட்டை" -> "packet-ஐ", "சர்வருக்கு" -> "server-க்கு", "பாக்கெட்ஸ்" -> "packets" */
  const mend = s => { const NB = '(?<![\\u0B80-\\u0BFF])', R = (x, f) => new RegExp(NB + x, 'g' + (f || '')); for (const [a, b] of TL) { const st = a.replace(/்$/, ''); if (!s.includes(st)) continue; const c = st.slice(-1);
    if (a !== st) s = s.replace(R(a + 'ஸ்'), b + 's').replace(R(a + c + '([ைாிீுூெேொோௌ])'), (_, x) => b + '-' + VW[x]).replace(R(st + 'ுக்கு'), b + '-க்கு').replace(R(st + '([ைாிீுூெேொோௌ])'), (_, x) => b + '-' + VW[x]);
    s = s.replace(R(a + '(?=[\\u0B80-\\u0BFF])'), b + '-').replace(R(a), b); }
    return s.replace(/--+/g, '-').replace(/([A-Za-z])-ஸ்/g, '$1s').replace(/([A-Za-z])-டை(?=[\s.,])/g, '$1-ஐ'); };
  const TAM = /[\u0B80-\u0BFF]/g;
  function check(j, n, ta, last) {
    if (!j || !Array.isArray(j.s) || (n && j.s.length !== n) || j.s.length < 3) return 'steps';
    for (const x of j.s) { for (const f of ['t', 'm', 'e']) { x[f] = clean(x[f]); if (x[f].length < (f === 't' ? 90 : 25)) return 'short ' + f; if (ta && (x[f].match(TAM) || []).length < x[f].length * .2) return 'not in Tamil'; if (/subscript|figure (\d|zero|one)|the notes|hello|வணக்கம்/i.test(x[f])) return 'do not say subscript, figure numbers, the notes or a greeting'; if (f === 't' && !last && (x.t.match(/[=^√Σ∑∏]/g) || []).length > 2) return 'a formula is inside "t". Move it to "f" and say in plain words what it means'; } x.f = String(x.f || '').replace(/\s*\u2014\s*/g, ' - ').trim().slice(0, 220); }
    if (!Array.isArray(j.q) || j.q.length < 2) return 'quiz'; j.q = j.q.slice(0, 4).map(q => ({q: clean(q.q), a: clean(q.a)})).filter(q => q.q && q.a); j.x = clean(j.x); if (j.x.length < 40) return 'exam';
    if (ta && /[\u0B80-\u0BFF][a-zA-Z]/.test(j.s.map(x => x.t + x.m + x.e).join(' ')) && !last) G.log.push('joined words');
    if (ta) { if (j.q.some(q => !/[\u0B80-\u0BFF]/.test(q.q)) || !/[\u0B80-\u0BFF]/.test(j.x)) return 'quiz and exam tip must be in spoken Tamil'; const all = j.s.map(x => x.t + x.m + x.e).join(' ') + j.x + j.q.map(q => q.q + q.a).join(' '), k = slips(all); G.slip = (G.slip || 0) + 1; if (!last && k > 22) return 'English words written in Tamil letters ' + k + ' times. Write every English word in English letters'; if (!last && (all.match(/மற்றும்|உள்ளது|படுகிறது|செய்கிறது|வேண்டும்/g) || []).length > 7) return 'too literary, use spoken Tamil'; j.s.forEach(x => ['t', 'm', 'e'].forEach(f => { x[f] = mend(x[f]); })); j.q.forEach(q => { q.q = mend(q.q); q.a = mend(q.a); }); j.x = mend(j.x); }
    return '';
  }
  async function make(f, n, ta) { let e = ''; for (let i = 0; i < 4; i++) { const j = await call(f() + (e ? '\nYour last reply was not usable (' + e + '). Follow the JSON shape exactly.' : '')); e = check(j, n, ta, i > 1); if (e) G.log.push('redo: ' + e.slice(0, 80)); if (!e && !ta && (!Array.isArray(j.p) || j.p.length !== j.s.length)) e = 'titles and steps must be the same count'; if (!e) return j; } throw new Error('bad reply: ' + e); }
  const save = async () => { for (const l of ['en', 'ta']) { await keep(l); try { const r = await fetch('save/lessons-' + l + '.json', {method: 'POST', body: JSON.stringify(G[l])}); G.saved = r.ok; } catch (e) { G.saved = false; } } }; G.save = save;
  const jobs = G.only || [...document.querySelectorAll('.tsub .trow')].map(b => b.dataset.k); G.total = jobs.length; let i = 0, n = 0;
  async function worker() {
    while (i < jobs.length && G.state === 'running') {
      const k = jobs[i++], [sid, u, t] = k.split(':'), L = semoraTopic(sid, u, t); if (!L) { G.errs.push(k + ' no notes'); G.done++; continue; }
      try {
        let e = G.en[L.key]; if (!e) { const j = await make(() => EN(L), 0, false); e = G.en[L.key] = {p: j.p.map(x => clean(x).replace(/^\d+[.)]\s*/, '').slice(0, 60)), s: j.s.map(x => ({t: x.t, f: x.f, m: x.m, e: x.e, k: clean(x.k), v: x.v || null})), q: j.q, x: j.x}; }
        if (!G.ta[L.key]) { const j = await make(() => TA(L, e.p), e.p.length, true); G.ta[L.key] = {p: e.p, s: j.s.map((x, a) => ({t: x.t, f: x.f || e.s[a].f, m: x.m, e: x.e, k: e.s[a].k, v: e.s[a].v})), q: j.q, x: j.x}; }
        await keep('en'); await keep('ta'); if (++n % 12 === 0) await save();
      } catch (x) { G.errs.push(k + ' ' + x.message); if (x.message === 'daily limit') G.state = 'daily limit'; }
      G.done++;
    }
  }
  await Promise.all([1, 2, 3, 4, 5, 6].map(worker)); await save(); if (G.state === 'running') G.state = 'finished';
})();
