/* Writes the quick-revision lines of Semora (key points, two or three spoken sentences in English and Tamil, one question) for every topic,
   with the Gemini key in docs/local-key.json. Run it in the browser console of the local site. Finished topics are skipped, so it can be run again.
   window.RG.go() starts it; RG.r holds the result. */
(async () => {
  const KEY = (await (await fetch('/local-key.json')).json()).k, B = 'https://generativelanguage.googleapis.com/v1beta/models/';
  const db = await new Promise((ok, no) => { const r = indexedDB.open('semora-lessons', 1); r.onupgradeneeded = () => r.result.createObjectStore('l'); r.onsuccess = () => ok(r.result); r.onerror = no; });
  const keep = () => new Promise(ok => { const x = db.transaction('l', 'readwrite'); x.objectStore('l').put(G.r, 'rev'); x.oncomplete = x.onerror = ok; });
  const kept = () => new Promise(ok => { const r = db.transaction('l').objectStore('l').get('rev'); r.onsuccess = () => ok(r.result || {}); r.onerror = () => ok({}); });
  const G = window.RG = {r: await kept(), errs: [], log: [], bad: {}, calls: 0, left: 0, state: 'idle', keep};
  const wait = ms => new Promise(r => setTimeout(r, ms)), clean = t => String(t || '').replace(/\s*[\u2014\u2013]\s*/g, ' - ').replace(/\*\*|`/g, '').replace(/\s+/g, ' ').trim();
  const M = ['gemma-4-26b-a4b-it', 'gemma-4-31b-it', 'gemini-3.8-flash', 'gemini-3.7-flash', 'gemini-3.6-flash', 'gemini-3.5-flash', 'gemini-3-flash-preview', 'gemini-3.5-flash-lite'].map(n => ({n, next: 0, dead: false, ok: 0, no: 0, busy: 0})), GAP = 4300; G.M = M;
  async function call(prompt) {
    for (let k = 0; k < 16; k++) {
      const live = M.filter(m => !m.dead); if (!live.length) throw new Error('daily limit');
      const m = live.sort((a, b) => a.busy - b.busy || a.next - b.next)[0], now = Date.now(), at = Math.max(now, m.next); m.next = at + GAP; await wait(at - now); G.calls++; m.busy++;
      const c = new AbortController(), t = setTimeout(() => c.abort(), 150000);
      try {
        const r = await fetch(B + m.n + ':generateContent', {method: 'POST', signal: c.signal, headers: {'Content-Type': 'application/json', 'x-goog-api-key': KEY}, body: JSON.stringify({contents: [{role: 'user', parts: [{text: prompt}]}], generationConfig: Object.assign({temperature: .5, maxOutputTokens: 16000}, /^gemma/.test(m.n) ? {} : {responseMimeType: 'application/json'})})});
        const j = await r.json(); if (r.ok) { const s = j.candidates[0].content.parts.filter(p => !p.thought).map(p => p.text || '').join(''); const o = JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1).replace(/,\s*([}\]])/g, '$1')); m.ok++; return o; } m.no++;
        const msg = (j.error && j.error.message) || ''; G.log.push(m.n + ' ' + r.status + ' ' + msg.slice(0, 80)); if (G.log.length > 20) G.log.shift();
        if (r.status === 404 || r.status === 400) m.dead = true; else if (r.status === 429) { if (/per ?day|PerDay/i.test(JSON.stringify(j))) m.dead = true; else m.next = Date.now() + 1000 * Math.min(65, +((/retry in ([\d.]+)/i.exec(msg) || [])[1] || 30) + 1); } else m.next = Date.now() + 20000;
      } catch (e) { G.log.push(m.n + ' ' + String(e).slice(0, 60)); m.next = Date.now() + 3000; } finally { clearTimeout(t); m.busy--; }
    }
    throw new Error('gave up');
  }
  const TL = [['நெட்வொர்க்', 'network'], ['பாக்கெட்', 'packet'], ['டைம்', 'time'], ['டிலே', 'delay'], ['ஃபார்முலா', 'formula'], ['பார்முலா', 'formula'], ['சர்வர்', 'server'], ['சிஸ்டம்', 'system'], ['பெர்ஃபார்மன்ஸ்', 'performance'], ['பெர்பார்மன்ஸ்', 'performance'], ['ரிசல்ட்', 'result'], ['புரோகிராம்', 'program'], ['ப்ரோக்ராம்', 'program'], ['மெத்தட்', 'method'], ['சொல்யூஷன்', 'solution'], ['டேட்டா', 'data'], ['லோட்', 'load'], ['கம்பைலர்', 'compiler'], ['வேல்யூ', 'value'], ['எக்ஸாம்', 'exam'], ['யூஸ்', 'use'], ['லூப்', 'loop'], ['பஃபர்', 'buffer'], ['ஆப்டிமல்', 'optimal'], ['கம்ப்யூட்டர்', 'computer'], ['மெமரி', 'memory'], ['ஸ்விட்ச்', 'switch'], ['அல்காரிதம்', 'algorithm'], ['ரேஷியோ', 'ratio'], ['கனெக்ஷன்', 'connection'], ['மெசேஜ்', 'message'], ['சிக்னல்', 'signal'], ['சென்சார்', 'sensor'], ['டிவைஸ்', 'device'], ['சாஃப்ட்வேர்', 'software'], ['ஹார்ட்வேர்', 'hardware'], ['ஹார்டுவேர்', 'hardware'], ['ஆப்ஜெக்ட்', 'object'], ['கிளாஸ்', 'class'], ['நோட்', 'node'], ['புராசஸ்', 'process'], ['ப்ராசஸ்', 'process'], ['ப்ராஜெக்ட்', 'project'], ['புராஜெக்ட்', 'project'], ['யூசர்', 'user'], ['கஸ்டமர்', 'customer'], ['மெஷின்', 'machine'], ['மஷின்', 'machine'], ['மெசின்', 'machine'], ['டைரக்ட்', 'direct'], ['லேயர்', 'layer'], ['லிங்க்', 'link'], ['ஸ்பீடு', 'speed'], ['கண்ட்ரோல்', 'control'], ['ஸ்டெப்', 'step'], ['சைஸ்', 'size'], ['டயக்ராம்', 'diagram'], ['பாயிண்ட்', 'point'], ['ஆன்சர்', 'answer'], ['ஈக்குவல்ஸ்', 'equals'], ['டிவைடெட்', 'divided'], ['ஆஃப்', 'of'], ['இன்டு', 'into'], ['பெஞ்ச்மார்க்', 'benchmark'], ['டெஸ்ட்', 'test'], ['ஆவரேஜ்', 'average'], ['கரெக்ட்', 'correct'], ['எம்பெடட்', 'embedded'], ['கம்ப்ரஷன்', 'compression'], ['நெகட்டிவ்', 'negative'], ['பாசிட்டிவ்', 'positive'], ['பெஸ்ட்', 'best'], ['சுவிட்ச்', 'switch'], ['கெப்பாசிட்டி', 'capacity'], ['மேனேஜ்', 'manage'], ['என்ட்ரன்ஸ்', 'entrance'], ['மார்க் ப', 'mark ப'], ['பிட்', 'bit'], ['கியூ', 'queue'], ['ஃபுல்', 'full'], ['புல்லா', 'full-ஆ'], ['சேவ்', 'save'], ['செட்', 'set'], ['ஸ்டார்ட்', 'start'], ['பினிஷ்', 'finish'], ['ஃபாஸ்ட்', 'fast'], ['ரேட்', 'rate'], ['லிமிட்', 'limit'], ['ஹெட்டர்', 'header'], ['ரிசோர்ஸ்', 'resource'], ['அட்ரஸ்', 'address'], ['ப்ராப்ளம்', 'problem'], ['ப்ரோட்டோகால்', 'protocol'], ['புரோட்டோகால்', 'protocol'], ['ஃப்ரேம்', 'frame'], ['ட்ராஃபிக்', 'traffic'], ['டிராஃபிக்', 'traffic'], ['டிராபிக்', 'traffic'], ['கான்செப்ட்', 'concept'], ['சர்வீஸ்', 'service'], ['செகண்ட்', 'second'], ['சப்ஜெக்ட்', 'subject'], ['கண்டிஷன்', 'condition'], ['ஃபங்ஷன்', 'function'], ['பங்க்ஷன்', 'function'], ['ஃபைல்', 'file'], ['சாப்ட்வேர்', 'software'], ['இன்டர்நெட்', 'internet'], ['ரௌட்டர்', 'router'], ['ரவுட்டர்', 'router'], ['ஆப்பரேஷன்', 'operation'], ['ஆபரேஷன்', 'operation'], ['ஸ்டோர்', 'store'], ['ஸ்டாக்', 'stack'], ['ஹீப்', 'heap'], ['ட்ரீ', 'tree'], ['கிராஃப்', 'graph'], ['ஆக்டிவிட்டி', 'activity'], ['டிசைன்', 'design'], ['மாடல்', 'model'], ['பேட்டர்ன்', 'pattern'], ['ரிக்வெஸ்ட்', 'request'], ['ரெஸ்பான்ஸ்', 'response']];
  const slips = s => TL.reduce((n, [a]) => n + s.split(a).length - 1, 0), VW = {'ை': 'ஐ', 'ா': 'ஆ', 'ி': 'இ', 'ீ': 'ஈ', 'ு': 'உ', 'ூ': 'ஊ', 'ெ': 'எ', 'ே': 'ஏ', 'ொ': 'ஒ', 'ோ': 'ஓ', 'ௌ': 'ஔ'};
  /* "பாக்கெட்டை" -> "packet-ஐ", "சர்வருக்கு" -> "server-க்கு", "பாக்கெட்ஸ்" -> "packets" */
  const mend = s => { const NB = '(?<![\\u0B80-\\u0BFF])', R = (x, f) => new RegExp(NB + x, 'g' + (f || '')); for (const [a, b] of TL) { const st = a.replace(/்$/, ''); if (!s.includes(st)) continue; const c = st.slice(-1);
    if (a !== st) s = s.replace(R(a + 'ஸ்'), b + 's').replace(R(a + c + '([ைாிீுூெேொோௌ])'), (_, x) => b + '-' + VW[x]).replace(R(st + 'ுக்கு'), b + '-க்கு').replace(R(st + '([ைாிீுூெேொோௌ])'), (_, x) => b + '-' + VW[x]);
    s = s.replace(R(a + '(?=[\\u0B80-\\u0BFF])'), b + '-').replace(R(a), b); }
    return s.replace(/--+/g, '-').replace(/([A-Za-z])-ஸ்/g, '$1s').replace(/([A-Za-z])-டை(?=[\s.,])/g, '$1-ஐ'); };

  const SC = `Two rules of writing, both strict. 1. Tamil words only in Tamil script. Wrong: "Aana router-la varum packets ellam". 2. English words, technical or not, only in English letters. Wrong: "ஷார்டஸ்ட் ரூட் அப்ளிகேஷன்", "லிஸ்ட் ஷெட்யூலிங்", "கமிட் ஸ்டேட்". Right: "Shortest route ஒரு நல்ல application", "list scheduling", "commit state". A Tamil ending is joined with a hyphen: "router-ல", "packet-ஐ", "sender-க்கு".`;
  const P = (S, T, e) => `You prepare the quick-revision cards of Semora, a much-loved engineering college teacher in Tamil Nadu. An M.E. CSE student hears them the night before the exam, one card per topic.
Subject: ${S}
For EVERY topic below make one card from its NOTES. Facts, numbers and formulas must match the notes exactly: copy them, never recompute, never add technical facts that are not there. Choose what an examiner wants to see: the definition, the main idea or steps, the key difference or result.
Fields of a card:
"id": copied from the topic
"p": 3 or 4 key points for the screen, in English, each 4 to 11 words, each a complete useful fact and not just a heading. Example: "Bucket leaks at a fixed rate, bursts wait in the queue"
"f": the one most important formula or line, copied exactly from the notes with its symbols, at most 60 characters, or "" when there is none
"en": what Semora says: 2 or 3 short sentences, 35 to 60 words, simple spoken Indian English. It must recall the idea, not list headings. Give the full form the first time an abbreviation comes.
"ta": what Semora says in SPOKEN Tamil, 2 or 3 sentences, 25 to 45 words. Everyday classroom Tamil (பேச்சுத் தமிழ்): "பண்றோம்", "ஆயிடும்", "அதனால தான்", "இருக்கு". Never literary Tamil, never "மற்றும்", "ஆகும்", "உள்ளது", "செய்யப்படுகிறது". English words, technical or not, stay in ENGLISH LETTERS: "network-ல packet loss ஆச்சுன்னா". It is not a translation of "en": tell it your own way. ${SC}
"q": one short question an examiner could ask on this topic, at most 16 words
"a": its answer in one sentence, at most 28 words, from the notes
"qt": the same question in spoken Tamil, Tamil words in Tamil script, English terms in English letters
"at": the same answer in spoken Tamil, Tamil words in Tamil script, English terms in English letters
"en", "ta", "q", "a", "qt" and "at" are read aloud by a voice: no symbols such as = ^ * / < >, no brackets, no markdown, no lists, no greeting, never "the notes" or "this topic", never a long dash. Say a formula in words or leave it to "f".
Reply with one JSON object: {"cards":[...]} with exactly ${T.length} cards in the same order.${e ? '\nYour last reply was not usable: ' + e + '. Correct exactly that.' : ''}

${T.map(t => `### id: ${t.k}\nTOPIC: ${t.L.title} (${t.L.where})\nNOTES:\n${t.L.text.slice(0, 3600)}`).join('\n\n')}`;
  /* English words that were written in Tamil letters: these letter groups do not come in Tamil words */
  const TR = /ஃ|ஷ|ஸ்[கடதபமரவல]|க்ஸ|ட்ஸ|ப்[ரல]|க்[ரல]|ட்ர|பிள[ாே]|பிளா|மென்ட்|[ங்ட்]கிங்|டிங்|லிங்|ஜெ|ஜே|ஜ்|ன்ட்|ர்ட்|ல்ட்|ஸ்ஸ்|[டட்]டேட்|லேட்|ரேட்|ரூட்|லிஸ்|சைட்|மிட்|டேட்டா|டைம்|டைன|பேஸ்|ஆப்|காஸ்ட்|ல்ஸ்|ர்ஸ்|ன்ஸ்|ஒர்க்|வொர்க்/g, tr = t => (t.match(TR) || []).length;
  G.tr = c => tr(c.ta) + tr(c.qt) + tr(c.at);
  const hy = t => t.replace(/([A-Za-z0-9)]) (ல|ஐ|க்கு|ஓட|ஆ|உம்|ன்னு|ஆல|னு|லயும்|லேயே|ஆன)(?=[\s.,?!]|$)/g, '$1-$2').replace(/([A-Za-z0-9]) [அவ](?=[\s.,?!]|$)/g, '$1-ஐ');
  const ta = t => (t.match(/[\u0B80-\u0BFF]/g) || []).length / Math.max(1, t.length), wc = t => t ? t.split(/\s+/).length : 0;
  function check(c, last, noTa) {
    if (!c || !Array.isArray(c.p)) return 'shape'; for (const f of ['en', 'ta', 'q', 'a', 'qt', 'at', 'f']) c[f] = clean(c[f]); c.p = c.p.map(clean).filter(Boolean).slice(0, 4);
    for (const f of ['ta', 'qt', 'at']) c[f] = hy(clean(mend(c[f]))).replace(/ மற்றும் /g, ' and ').replace(/([A-Za-z])-(la|le)(?![A-Za-z])/g, '$1-ல').replace(/([A-Za-z])-(ah|a|ai)(?![A-Za-z])/g, '$1-ஐ').replace(/([A-Za-z])-k?ku(?![A-Za-z])/g, '$1-க்கு').replace(/([A-Za-z])-oda(?![A-Za-z])/g, '$1-ஓட').replace(/([A-Za-z])-um(?![A-Za-z])/g, '$1-உம்').replace(/([A-Za-z])-n?nu(?![A-Za-z])/g, '$1-ன்னு').replace(/use-full/g, 'useful').replace(/வேஸ்ட்/g, 'waste').replace(/செலக்ட்/g, 'select').replace(/மெயினான/g, 'main-ஆன');
    if (c.p.length < 3 || c.p.some(x => x.length > 100 || wc(x) < 3)) return 'p must be 3 or 4 points of 4 to 11 words'; if (c.f.length > 90) c.f = '';
    if (wc(c.en) < 22 || wc(c.en) > 78) return 'en must be 35 to 60 words'; if (!noTa && (wc(c.ta) < 14 || wc(c.ta) > 62)) return 'ta must be 25 to 45 words';
    if (ta(c.ta) < .24 || ta(c.qt) < .12 || (ta(c.at) < .15 && wc(c.at) > 5)) G.rejn = (G.rejn || 0) + 1;
    if (!noTa && (ta(c.ta) < .24 || ta(c.qt) < .12 || (ta(c.at) < .15 && wc(c.at) > 5))) return 'ta, qt and at: write every Tamil word in Tamil script (தமிழ் எழுத்து), not in English letters'; if (wc(c.a) > 40 || wc(c.q) > 24 || wc(c.a) < 3) return 'a is too long or empty';
    const all = [c.en, c.ta, c.q, c.a, c.qt, c.at].join(' '); if (/[=^*<>|{}\[\]\u2264\u2265\u2211\u221a]/.test(all) && !last) return 'symbols inside spoken text';
    if (/the notes|this topic|hello|வணக்கம்/i.test(all)) return 'never say the notes, this topic or a greeting'; if (!last && (c.ta.match(/மற்றும்|உள்ளது|படுகிறது|செய்கிறது|ஆகும்/g) || []).length) return 'ta is literary, use spoken Tamil'; if (G.tr(c) > (last ? 3 : 1)) return 'English words are written in Tamil letters: write them in English letters'; return '';
  }
  G.go = async (only, size) => {
    const D = JSON.parse(document.getElementById('data').textContent), jobs = [];
    D.sems.flatMap(s => s.subjects).forEach(s => s.units.forEach((u, ui) => { let T = u.names.map((_, ti) => s.sid + ':' + ui + ':' + ti).filter(k => (!only || only.includes(k)) && !G.r[k]); for (let i = 0; i < T.length; i += size || 4) jobs.push([s, T.slice(i, i + (size || 4))]); }));
    G.left = jobs.reduce((a, j) => a + j[1].length, 0); G.state = 'running'; let i = 0, n = 0;
    const worker = async () => { while (i < jobs.length && G.state === 'running') { const [s, ks] = jobs[i++]; let T = ks.map(k => ({k, L: semoraTopic(...k.split(':'))})).filter(t => t.L), e = '';
      try { for (let a = 0; a < 5 && T.length; a++) { const j = await call(P(s.name, T, e)), C = j.cards || []; e = ''; T = T.filter(t => { let c = C.find(x => x && String(x.id).trim() === t.k), w = c ? check(c, a > 2) : 'missing card'; if (c && w && a >= (G.quick ? 1 : 3) && /Tamil|^ta /.test(w)) { const z = Object.assign({}, c, {ta: '', qt: '', at: ''}); if (!check(z, true, true)) { c = z; w = ''; G.noTa = (G.noTa || 0) + 1; } } if (w) { e = 'card ' + t.k + ': ' + w; G.bad[w] = (G.bad[w] || 0) + 1; return true; } delete c.id; G.r[t.k] = c; G.left--; return false; }); await keep(); }
        if (T.length) G.errs.push(...T.map(t => t.k + ' ' + e)); } catch (x) { G.errs.push(ks[0] + ' ' + x.message); if (x.message === 'daily limit') G.state = 'daily limit'; } } };
    await Promise.all([1, 2, 3, 4, 5, 6, 7].map(worker)); await keep(); if (G.state === 'running') G.state = 'finished';
  };
  /* write the Tamil again for cards whose Tamil has English words in Tamil letters */
  const F = (T, e) => `You are Semora, a much-loved engineering college teacher in Tamil Nadu, and you talk to one M.E. CSE student in SPOKEN Tamil.
For every card below write three things in spoken Tamil:
"ta": 2 or 3 sentences, 25 to 45 words, with the same facts as "en" but in your own classroom way: "பண்றோம்", "ஆயிடும்", "அதனால தான்", "இருக்கு". Never literary Tamil, never "மற்றும்", "ஆகும்", "உள்ளது", "செய்யப்படுகிறது".
"qt": the question "q" in spoken Tamil
"at": the answer "a" in spoken Tamil, one sentence
${SC}
They are read aloud: no symbols such as = ^ * / < >, no brackets, no markdown, no greeting. Say a formula in words.
Reply with one JSON object: {"cards":[{"id":"","ta":"","qt":"","at":""}]} with exactly ${T.length} cards in the same order.${e ? '\nYour last reply was not usable: ' + e + '. Correct exactly that.' : ''}

${T.map(k => JSON.stringify({id: k, en: G.r[k].en, q: G.r[k].q, a: G.r[k].a})).join('\n')}`;
  G.fix = async size => {
    const all = Object.keys(G.r).filter(k => check(JSON.parse(JSON.stringify(G.r[k])), false)), jobs = []; for (let i = 0; i < all.length; i += size || 6) jobs.push(all.slice(i, i + (size || 6)));
    G.fl = all.length; G.fs = 'running'; let i = 0;
    const worker = async () => { while (i < jobs.length && G.fs === 'running') { let T = jobs[i++], e = '';
      try { for (let a = 0; a < 5 && T.length; a++) { const j = await call(F(T, e)), C = j.cards || []; e = ''; T = T.filter(k => { const c = C.find(x => x && String(x.id).trim() === k), z = c && Object.assign({}, G.r[k], {ta: c.ta, qt: c.qt, at: c.at}), w = z ? check(z, a > 2) : 'missing card'; if (w) { e = 'card ' + k + ': ' + w; G.bad[w] = (G.bad[w] || 0) + 1; return true; } G.r[k] = z; G.fl--; return false; }); await keep(); }
        if (T.length) G.errs.push(...T.map(k => k + ' fix ' + e)); } catch (x) { G.errs.push('fix ' + x.message); if (x.message === 'daily limit') G.fs = 'daily limit'; } } };
    await Promise.all([1, 2, 3, 4].map(worker)); await keep(); if (G.fs === 'running') G.fs = 'finished';
  };
})();
