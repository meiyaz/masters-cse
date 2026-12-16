/* ---------- profile ---------- */
function profile(){setPg(null);setDl(null);crumb.textContent='Profile & settings';const pf=LS.get('profile',{})||{};const v=k=>esc(pf[k]||'');
  const th=document.documentElement.dataset.theme||'auto';const ai=aiCfg();
  view.innerHTML=`<article class="doc"><h2>Profile &amp; settings</h2>
  <h3 class="cat">About you</h3><p class="small">Saved with your progress${cloud.user?' and synced to your Turso database':' on this device (turn on sync to keep it across devices)'}.</p>
  <form id="pf" class="pform">
  <label>Full name<input name="name" value="${v('name')}" autocomplete="name"></label>
  <label>Register number<input name="reg" value="${v('reg')}"></label>
  <label>Programme stream<select name="stream">${['','Full time','Working professionals'].map(o=>`<option ${pf.stream===o?'selected':''} value="${o}">${o||'-'}</option>`).join('')}</select></label>
  <label>Batch (year of admission)<input name="batch" value="${v('batch')}" inputmode="numeric" placeholder="2026"></label>
  <label>Current semester<select name="semsel">${[['','Auto - work out from batch'],['1','Semester I'],['2','Semester II'],['3','Semester III'],['4','Semester IV']].map(([k,l])=>`<option value="${k}" ${(pf.semsel||'')===k?'selected':''}>${l}</option>`).join('')}</select><small class="small" style="font-weight:400">${semInfo().txt}</small></label>
  <label>Email<input name="email" type="email" value="${v('email')}" autocomplete="email"></label>
  <label>Faculty advisor<input name="advisor" value="${v('advisor')}"></label>
  <div class="frow"><button class="cont" type="submit">Save profile</button><span id="pfm" class="small"></span></div></form>
  <h3 class="cat">Appearance</h3><div class="seg" role="radiogroup" aria-label="Theme">${['auto','light','dark'].map(t=>`<button type="button" role="radio" aria-checked="${th===t}" data-th="${t}">${{auto:'Auto (follow device)',light:'Light',dark:'Dark'}[t]}</button>`).join('')}</div><p class="small">Theme is saved on this device.</p>
  <h3 class="cat">Alerts</h3>
  <div class="pform"><label>Remind me before a date<select id="alDays">${[[ '7,3,1,0','7, 3 and 1 day before, and on the day'],['3,1,0','3 and 1 day before, and on the day'],['1,0','1 day before, and on the day'],['0','On the day only']].map(([k,l])=>`<option value="${k}" ${alertCfg().days.join(',')===k?'selected':''}>${l}</option>`).join('')}</select></label>
  <label>Device notifications<button type="button" id="notif" class="ghostb">${notifState()}</button></label></div>
  <p class="small">Alerts show on the Home page and, if allowed, as notifications when you open the app. For reminders even when the app is closed, use <b>Add to calendar</b> on the Dates page - your phone's calendar then reminds you.</p>
  <h3 class="cat">AI helper for circulars (optional)</h3>
  <p class="small">Reading circulars works without AI: text is read on your device and dates are found by rules. For better results, add your own free API key. The key stays on this device only and is sent only to the provider you pick.</p>
  <div class="pform"><label>Provider<select id="aiP"><option value="">None - rules only</option><option value="gemini" ${ai.p==='gemini'?'selected':''}>Google Gemini (free tier)</option><option value="claude" ${ai.p==='claude'?'selected':''}>Anthropic Claude</option></select></label>
  <label>API key<input id="aiK" type="password" value="${esc(ai.k||'')}" autocomplete="off" spellcheck="false" placeholder="Paste key"></label>
  <label>Model<input id="aiM" value="${esc(ai.m||'')}" placeholder="${ai.p==='claude'?'claude-haiku-5-5':'gemini-2.5-flash'}"></label>
  <div class="frow"><button type="button" class="cont" id="aiS">Save AI settings</button><span id="aim" class="small"></span></div></div>
  <p class="small">Get a Gemini key free at aistudio.google.com → Get API key. Claude keys come from console.anthropic.com (paid).</p></article>`;
  $('pf').onsubmit=e=>{e.preventDefault();const f=new FormData(e.target);const o={};for(const [k,val] of f.entries())if(String(val).trim())o[k]=String(val).trim();for(const k of ['cat1','cat2','sem'])if(pf[k])o[k]=pf[k];LS.set('profile',o);drawNav();$('pfm').textContent='Saved.'};
  view.querySelectorAll('[data-th]').forEach(b=>b.onclick=()=>{setTheme(b.dataset.th);view.querySelectorAll('[data-th]').forEach(x=>x.setAttribute('aria-checked',x===b))});
  $('alDays').onchange=e=>{LS.set('alerts',Object.assign(alertCfg(),{days:e.target.value.split(',').map(Number)}))};
  $('notif').onclick=async()=>{if(!('Notification' in window))return;if(Notification.permission==='default')await Notification.requestPermission();$('notif').textContent=notifState();runAlerts(true)};
  $('aiP').onchange=e=>{$('aiM').placeholder=e.target.value==='claude'?'claude-haiku-5-5':'gemini-2.5-flash'};
  $('aiS').onclick=()=>{try{localStorage.setItem('mecse.ai',JSON.stringify({p:$('aiP').value,k:$('aiK').value.trim(),m:$('aiM').value.trim()}))}catch(e){}$('aim').textContent='Saved on this device.'}}
const aiCfg=()=>{try{return JSON.parse(localStorage.getItem('mecse.ai'))||{}}catch(e){return {}}};
function notifState(){if(!('Notification' in window))return 'Not supported on this browser';return {granted:'Allowed ✓',denied:'Blocked in browser settings',default:'Allow notifications'}[Notification.permission]}

/* ---------- current semester: from profile, or worked out from batch ---------- */
function semInfo(){const pf=LS.get('profile',{})||{};const R=['I','II','III','IV'];
  if(pf.semsel)return {n:+pf.semsel,auto:false,txt:'Set by you.'};
  const y=parseInt(pf.batch,10);if(!y)return {n:1,auto:true,txt:'Add your batch year to work this out (odd semesters start in July).'};
  const t=new Date();const m=(t.getFullYear()-y)*12+(t.getMonth()+1-7);const n=Math.min(4,Math.max(1,Math.floor(m/6)+1));
  return {n,auto:true,txt:`Worked out from batch ${y}: Semester ${R[n-1]} now (semesters run July–December and January–June).`}}
const semName=n=>'Semester '+['I','II','III','IV'][n-1];
/* ---------- events (dates) ---------- */
const ETYPES=['CAT-I','CAT-II','Model exam','Semester exam','Assignment','Lab / practical','Fee / registration','Holiday','Other'];
const todayISO=()=>{const d=new Date();return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const daysTo=iso=>{const t=new Date();t.setHours(0,0,0,0);return Math.round((new Date(iso+'T00:00:00')-t)/864e5)};
const fmtD=iso=>new Date(iso+'T00:00:00').toLocaleDateString('en-IN',{weekday:'short',day:'numeric',month:'short',year:'numeric'});
function getEvents(){let ev=LS.get('events',null);if(!ev){ev=[];const pf=LS.get('profile',{})||{};[['cat1','CAT-I'],['cat2','CAT-II'],['sem','Semester exam']].forEach(([k,l])=>{if(pf[k])ev.push({id:'m'+k,title:l,type:l,date:pf[k],src:'profile'})});LS.set('events',ev)}return ev}
const saveEvents=ev=>{ev.sort((a,b)=>a.date.localeCompare(b.date));LS.set('events',ev)};
const upcoming=()=>getEvents().filter(e=>daysTo(e.date)>=0);
const alertCfg=()=>Object.assign({days:[7,3,1,0]},LS.get('alerts',{})||{});
const soonEvents=()=>{const mx=Math.max(...alertCfg().days);return upcoming().filter(e=>daysTo(e.date)<=mx)};
const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,6);
function alertBanner(){const s=soonEvents();if(!s.length)return '';return `<div class="alerts">${s.map(e=>{const d=daysTo(e.date);return `<a href="#dates" class="al ${d<=1?'hot':''}"><b>${d===0?'Today':d===1?'Tomorrow':'In '+d+' days'}</b><span>${esc(e.title)}<small>${fmtD(e.date)}${e.time?' · '+esc(e.time):''}</small></span></a>`}).join('')}</div>`}
function runAlerts(force){if(!('Notification' in window)||Notification.permission!=='granted'||!cloud.ok())return;const days=alertCfg().days;let sent={};try{sent=JSON.parse(localStorage.getItem('mecse.alerted'))||{}}catch(e){}
  upcoming().forEach(e=>{const d=daysTo(e.date);if(!days.includes(d))return;const key=e.id+':'+d;if(sent[key]&&!force)return;sent[key]=1;const body=(d===0?'Today':d===1?'Tomorrow':'In '+d+' days')+' - '+fmtD(e.date)+(e.time?' '+e.time:'');
    const opt={body,icon:'icons/icon-192.png',badge:'icons/icon-192.png',tag:key};navigator.serviceWorker&&navigator.serviceWorker.ready?navigator.serviceWorker.ready.then(r=>r.showNotification(e.title,opt)).catch(()=>{try{new Notification(e.title,opt)}catch(x){}}):(()=>{try{new Notification(e.title,opt)}catch(x){}})()});
  try{localStorage.setItem('mecse.alerted',JSON.stringify(sent))}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(!document.hidden)runAlerts()});
function ics(list){const p=n=>String(n).padStart(2,'0');const st=new Date();const stamp=`${st.getUTCFullYear()}${p(st.getUTCMonth()+1)}${p(st.getUTCDate())}T${p(st.getUTCHours())}${p(st.getUTCMinutes())}00Z`;const esc2=t=>String(t||'').replace(/[\\,;]/g,m=>'\\'+m).replace(/\n/g,'\\n');
  const body=list.map(e=>{const d=e.date.replace(/-/g,'');let dt;if(e.time&&/^\d{1,2}:\d{2}/.test(e.time)){const [hh,mm]=e.time.split(':');dt=`DTSTART;TZID=Asia/Kolkata:${d}T${p(hh)}${p(mm.slice(0,2))}00`}else{const n=new Date(e.date+'T00:00:00');n.setDate(n.getDate()+1);dt=`DTSTART;VALUE=DATE:${d}\r\nDTEND;VALUE=DATE:${n.getFullYear()}${p(n.getMonth()+1)}${p(n.getDate())}`}
    return ['BEGIN:VEVENT',`UID:${e.id}@mecse-portal`,`DTSTAMP:${stamp}`,dt,`SUMMARY:${esc2(e.title)}`,`DESCRIPTION:${esc2((e.type||'')+(e.notes?' - '+e.notes:''))}`,'BEGIN:VALARM','ACTION:DISPLAY',`DESCRIPTION:${esc2(e.title)}`,'TRIGGER:-P1D','END:VALARM','BEGIN:VALARM','ACTION:DISPLAY',`DESCRIPTION:${esc2(e.title)}`,'TRIGGER:-P3D','END:VALARM','END:VEVENT'].join('\r\n')}).join('\r\n');
  return `BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//ME CSE portal//EN\r\nCALSCALE:GREGORIAN\r\n${body}\r\nEND:VCALENDAR\r\n`}
async function dlText(name,text,type){const blob=new Blob([text],{type});if(downloads){try{await downloads.save({filename:name,data:blob});msg.textContent='Saved '+name+'.';return}catch(e){}}const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000)}
function evRow(e){const d=daysTo(e.date);return `<div class="ev ${d<0?'past':''}"><div class="evd"><b>${new Date(e.date+'T00:00:00').getDate()}</b><small>${new Date(e.date+'T00:00:00').toLocaleDateString('en-IN',{month:'short',year:'2-digit'})}</small></div><div class="evb"><b>${esc(e.title)}</b><small>${esc(e.type||'Other')} · ${d<0?Math.abs(d)+' days ago':d===0?'today':d===1?'tomorrow':'in '+d+' days'}${e.time?' · '+esc(e.time):''}${e.src&&e.src!=='manual'&&e.src!=='profile'?' · from circular':''}</small>${e.notes?`<p class="small">${esc(e.notes)}</p>`:''}</div><div class="eva"><button class="ghostb" data-ics="${e.id}" title="Add to calendar">📅</button><button class="ghostb" data-del="${e.id}" title="Delete">✕</button></div></div>`}
function dates(){setPg(null);setDl(null);crumb.textContent='Dates & alerts';const ev=getEvents();const up=ev.filter(e=>daysTo(e.date)>=0),past=ev.filter(e=>daysTo(e.date)<0).reverse();
  view.innerHTML=`<article class="doc"><h2>Dates &amp; alerts</h2>${alertBanner()}
  <div class="bar2"><a class="cont" href="#circulars">📄 Add from a circular</a>${up.length?'<button class="ghostb" id="icsAll">📅 Add all to my calendar</button>':''}</div>
  <h3 class="cat">Coming up</h3>${up.length?up.map(evRow).join(''):'<p class="small">Nothing yet.</p>'}
  <h3 class="cat">Add a date</h3><form id="evf" class="pform"><label>Title<input name="title" required placeholder="e.g. CAT-I - CNM"></label><label>Type<select name="type">${ETYPES.map(t=>`<option>${t}</option>`).join('')}</select></label><label>Date<input name="date" type="date" required value="${todayISO()}"></label><label>Time (optional)<input name="time" type="time"></label><label style="grid-column:1/-1">Notes (optional)<input name="notes"></label><div class="frow"><button class="cont" type="submit">Add date</button></div></form>
  ${past.length?`<details><summary class="cat" style="cursor:pointer">Past (${past.length})</summary>${past.map(evRow).join('')}</details>`:''}
  <p class="small">Alerts: change when you are reminded in <a href="#profile">Profile &amp; settings</a>.</p></article>`;
  $('evf').onsubmit=e=>{e.preventDefault();const f=Object.fromEntries(new FormData(e.target));const ev2=getEvents();ev2.push({id:uid(),title:f.title.trim(),type:f.type,date:f.date,time:f.time||'',notes:(f.notes||'').trim(),src:'manual'});saveEvents(ev2);drawNav();dates()};
  view.querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{if(b.dataset.c){saveEvents(getEvents().filter(x=>x.id!==b.dataset.del));drawNav();dates()}else{b.dataset.c=1;b.textContent='Delete?';b.classList.add('warn')}});
  view.querySelectorAll('[data-ics]').forEach(b=>b.onclick=()=>{const e=getEvents().find(x=>x.id===b.dataset.ics);dlText(e.title.replace(/[^\w\- ]+/g,'').trim().replace(/\s+/g,'_')+'.ics',ics([e]),'text/calendar')});
  if($('icsAll'))$('icsAll').onclick=()=>dlText('ME_CSE_dates.ics',ics(up),'text/calendar')}

/* ---------- circulars: read (PDF text / OCR) + find dates (rules or AI) ---------- */
let CIRC={text:'',name:'',found:[]};
function circulars(){setPg(null);setDl(null);crumb.textContent='Circulars';const list=LS.get('circulars',[])||[];const ai=aiCfg();
  view.innerHTML=`<article class="doc"><h2>Read a circular</h2><p>Upload a circular, timetable or notice - a photo, a screenshot or a PDF - or paste its text. The portal reads it on your device, finds the dates, and lets you add them to <a href="#dates">Dates &amp; alerts</a>.</p>
  <div class="drop" id="drop"><input type="file" id="cf" accept="image/*,application/pdf" hidden><button class="cont" id="pick">Choose photo or PDF</button><span class="small">or drop a file here</span></div>
  <div class="prog" id="cp" hidden><i></i><span></span></div>
  <label class="small" style="display:block;margin-top:12px;font-weight:600">Text of the circular (you can edit or paste here)<textarea id="ct" rows="8" placeholder="Paste circular text…">${esc(CIRC.text)}</textarea></label>
  <div class="bar2"><button class="cont" id="fr">Find dates</button>${ai.p&&ai.k?`<button class="cont alt" id="fa">✨ Find dates with AI (${ai.p==='claude'?'Claude':'Gemini'})</button>`:`<a class="small" href="#profile">Add an AI key in settings for smarter reading</a>`}</div>
  <div id="cres"></div>
  ${list.length?`<h3 class="cat">Circulars read (${list.length})</h3>${list.slice().reverse().map(c=>`<div class="ev"><div class="evb"><b>${esc(c.title)}</b><small>Read ${fmtD(c.at)} · ${c.n} date${c.n===1?'':'s'} added${c.by?' · '+esc(c.by):''}</small>${c.sum?`<p class="small">${esc(c.sum)}</p>`:''}</div><div class="eva"><button class="ghostb" data-cdel="${c.id}" title="Remove from list">✕</button></div></div>`).join('')}`:''}
  </article>`;
  const cf=$('cf');$('pick').onclick=()=>cf.click();cf.onchange=()=>cf.files[0]&&readFile(cf.files[0]);
  const dr=$('drop');['dragover','dragenter'].forEach(t=>dr.addEventListener(t,e=>{e.preventDefault();dr.classList.add('on')}));['dragleave','drop'].forEach(t=>dr.addEventListener(t,e=>{e.preventDefault();dr.classList.remove('on')}));dr.addEventListener('drop',e=>{const f=e.dataTransfer.files[0];if(f)readFile(f)});
  $('ct').oninput=e=>{CIRC.text=e.target.value};
  $('fr').onclick=()=>{CIRC.text=$('ct').value;CIRC.found=ruleFind(CIRC.text);CIRC.by='rules';showFound()};
  if($('fa'))$('fa').onclick=async()=>{CIRC.text=$('ct').value;if(!CIRC.text.trim()){$('cres').innerHTML='<p class="err">Add the circular text first.</p>';return}$('cres').innerHTML='<p class="small">Asking AI…</p>';try{const r=await aiFind(CIRC.text);CIRC.found=r.events;CIRC.title=r.title;CIRC.sum=r.summary;CIRC.by='AI';showFound()}catch(x){$('cres').innerHTML=`<p class="err">AI request failed: ${esc(x.message)}. Rules-based reading still works.</p>`}};
  view.querySelectorAll('[data-cdel]').forEach(b=>b.onclick=()=>{LS.set('circulars',(LS.get('circulars',[])||[]).filter(c=>c.id!==b.dataset.cdel));circulars()});
  if(CIRC.found.length)showFound()}
function prog(p,t){const c=$('cp');if(!c)return;c.hidden=false;c.querySelector('i').style.width=Math.round(p*100)+'%';c.querySelector('span').textContent=t}
let _tess=null,_pdf=null;
const loadScript=src=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=()=>no(new Error('Could not load '+src));document.head.appendChild(s)});
async function ocrWorker(){if(_tess)return _tess;if(!window.Tesseract)await loadScript('vendor/tesseract/tesseract.min.js');const base=new URL('vendor/tesseract/',location.href).href;
  _tess=await Tesseract.createWorker('eng',1,{workerPath:base+'worker.min.js',corePath:base+'core',langPath:base+'lang',logger:m=>{if(m.status)prog(m.progress||0,m.status==='recognizing text'?'Reading text…':m.status.replace(/^./,c=>c.toUpperCase())+'…')}});return _tess}
async function ocr(img){const w=await ocrWorker();const r=await w.recognize(img);return r.data.text}
async function pdfLib(){if(_pdf)return _pdf;_pdf=await import(new URL('vendor/pdfjs/pdf.min.mjs',location.href).href);_pdf.GlobalWorkerOptions.workerSrc=new URL('vendor/pdfjs/pdf.worker.min.mjs',location.href).href;return _pdf}
async function readFile(f){CIRC={text:'',name:f.name,found:[]};$('cres').innerHTML='';prog(0,'Opening '+f.name+'…');
  try{let text='';
    if(f.type==='application/pdf'||/\.pdf$/i.test(f.name)){const lib=await pdfLib();const doc=await lib.getDocument({data:await f.arrayBuffer()}).promise;const n=Math.min(doc.numPages,10);
      for(let i=1;i<=n;i++){prog((i-1)/n,`Reading page ${i} of ${n}…`);const pg=await doc.getPage(i);const tc=await pg.getTextContent();let line='',lastY=null;for(const it of tc.items){const y=it.transform[5];if(lastY!==null&&Math.abs(y-lastY)>3){text+=line.trim()+'\n';line=''}line+=it.str+(it.hasEOL?'\n':' ');lastY=y}text+=line.trim()+'\n\n'}
      if(text.replace(/\s/g,'').length<40){text='';for(let i=1;i<=Math.min(doc.numPages,5);i++){prog(0,`Scanned PDF - reading page ${i} with OCR…`);const pg=await doc.getPage(i);const vp=pg.getViewport({scale:2});const cv=document.createElement('canvas');cv.width=vp.width;cv.height=vp.height;await pg.render({canvasContext:cv.getContext('2d'),viewport:vp}).promise;text+=await ocr(cv)+'\n\n'}}}
    else if(f.type.startsWith('image/')){prog(0,'Loading text reader (first time only, about 7 MB)…');text=await ocr(f)}
    else throw new Error('Unsupported file type');
    CIRC.text=text.replace(/[ \t]+\n/g,'\n').replace(/\n{3,}/g,'\n\n').trim();$('ct').value=CIRC.text;prog(1,'Done - check the text, then find dates.');
    CIRC.found=ruleFind(CIRC.text);CIRC.by='rules';showFound()}
  catch(x){prog(0,'');$('cres').innerHTML=`<p class="err">Could not read the file: ${esc(x.message)}</p>`}}
const MON={jan:1,feb:2,mar:3,apr:4,may:5,jun:6,jul:7,aug:8,sep:9,sept:9,oct:10,nov:11,dec:12};
function isoOf(d,m,y){if(!y){const t=new Date();y=t.getFullYear();if(new Date(y,m-1,d)<new Date(t.getFullYear(),t.getMonth(),t.getDate()-30))y++}if(y<100)y+=2000;if(m<1||m>12||d<1||d>31)return null;const dt=new Date(y,m-1,d);if(dt.getMonth()!==m-1)return null;return `${y}-${String(m).padStart(2,'0')}-${String(d).padStart(2,'0')}`}
function typeOf(t){const s=t.toLowerCase().replace(/\b(cat|internal)([\s\-–]*)([il|1]{2})\b/g,'$1-ii').replace(/\b(cat|internal)([\s\-–]*)([l|])\b/g,'$1-i');if(/cat[\s\-–]*(ii|2)\b|second (internal|cat|assessment)|internal[\s\-]*(ii|2)\b/.test(s))return 'CAT-II';if(/cat[\s\-–]*(i|1)\b|first (internal|cat|assessment)|internal[\s\-]*(i|1)\b/.test(s))return 'CAT-I';if(/model/.test(s))return 'Model exam';if(/semester|end[\s\-]*sem|university exam|theory exam/.test(s))return 'Semester exam';if(/assignment|submission|submit|record/.test(s))return 'Assignment';if(/lab|practical|viva/.test(s))return 'Lab / practical';if(/fee|registration|register|enrol/.test(s))return 'Fee / registration';if(/holiday|leave|vacation/.test(s))return 'Holiday';return 'Other'}
function ruleFind(text){const out=[];const seen=new Set();const lines=text.split(/\n/).map(l=>l.trim()).filter(Boolean);
  const mn='(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)';
  const RX=[[new RegExp('\\b(\\d{1,2})[./\\-](\\d{1,2})[./\\-](\\d{2,4})\\b','g'),m=>isoOf(+m[1],+m[2],+m[3])],
    [new RegExp('\\b(\\d{1,2})(?:st|nd|rd|th)?[\\s\\-.]*'+mn+'[,\\s\\-.]*(\\d{4}|\\d{2})?','gi'),m=>isoOf(+m[1],MON[m[2].toLowerCase().slice(0,m[2].toLowerCase().startsWith('sept')?4:3)],m[3]?+m[3]:0)],
    [new RegExp('\\b'+mn+'[\\s\\-.]+(\\d{1,2})(?!\\d)(?:st|nd|rd|th)?,?[\\s]*(\\d{4})?','gi'),m=>isoOf(+m[2],MON[m[1].toLowerCase().slice(0,m[1].toLowerCase().startsWith('sept')?4:3)],m[3]?+m[3]:0)]];
  lines.forEach((ln,i)=>{const hits=[];for(const [rx,fn] of RX){rx.lastIndex=0;let m;while((m=rx.exec(ln))){const iso=fn(m);if(iso)hits.push({iso,at:m.index,len:m[0].length})}}
    if(!hits.length)return;hits.sort((a,b)=>a.at-b.at);
    let ctx=ln;for(const h of hits.slice().reverse())ctx=ctx.slice(0,h.at)+ctx.slice(h.at+h.len);ctx=ctx.replace(/\b(to|from|on|dated?|date|day|w\.?e\.?f\.?)\b/gi,' ').replace(/\b(will be held|is scheduled|last date|commences?)\b/gi,' ').replace(/\bat\s+\d{1,2}[.:]\d{2}\s*(am|pm)?/gi,' ').replace(/[|:;,\-–()]+/g,' ').replace(/\s+/g,' ').replace(/[\s.]+$/,'').trim();
    if(ctx.length<4&&i>0)ctx=lines[i-1].replace(/\s+/g,' ').trim();
    const tm=(ln.match(/\b(\d{1,2})([.:])(\d{2})(?![.\/\-]?\d)\s*(am|pm|a\.m\.|p\.m\.|hrs)?/i)||null);let time='';if(tm&&(tm[2]===':'||tm[4])){tm.splice(2,1);let hh=+tm[1];const ap=(tm[3]||'').toLowerCase();if(ap.startsWith('p')&&hh<12)hh+=12;if(ap.startsWith('a')&&hh===12)hh=0;if(hh<24)time=`${String(hh).padStart(2,'0')}:${tm[2]}`}
    const isRange=hits.length===2&&/\bto\b|–|-/.test(ln.slice(hits[0].at+hits[0].len,hits[1].at));
    const pick=isRange?[hits[0]]:hits;pick.forEach(h=>{const title=(ctx||'Date from circular').replace(/\b(CAT|Assignment|Internal)[\s\-]*([lI|]{1,3})\b/g,(m,a,b)=>a+' '+b.replace(/[l|]/g,'I')).slice(0,90);const k=h.iso+'|'+title.toLowerCase();if(seen.has(k))return;seen.add(k);out.push({title,type:(t=>t!=='Other'?t:typeOf(lines[i-1]||''))(typeOf(ln)),date:h.iso,time,notes:isRange?`${fmtD(hits[0].iso)} to ${fmtD(hits[1].iso)}`:'',sel:daysTo(h.iso)>=-1})})});
  return out}
async function aiFind(text){const c=aiCfg();const sys=`You extract dates from Indian engineering college circulars for an M.E. CSE student at VMKVEC. Today is ${todayISO()}. Return ONLY JSON: {"title": short circular title, "summary": one sentence, "events": [{"title": short event name, "type": one of ${JSON.stringify(ETYPES)}, "date": "YYYY-MM-DD", "time": "HH:MM" or "", "notes": short extra detail like subject, venue or end date}]}. Dates in circulars are day-first (DD.MM.YYYY). For a date range, use the start date and put the range in notes. Only include events relevant to students.`;
  const t=text.slice(0,12000);let raw;
  if(c.p==='gemini'){const m=c.m||'gemini-2.5-flash';const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(m)}:generateContent?key=${encodeURIComponent(c.k)}`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({systemInstruction:{parts:[{text:sys}]},contents:[{role:'user',parts:[{text:t}]}],generationConfig:{responseMimeType:'application/json',temperature:0}})});
    const j=await r.json();if(!r.ok)throw new Error(j.error&&j.error.message||('HTTP '+r.status));raw=j.candidates&&j.candidates[0]&&j.candidates[0].content.parts.map(p=>p.text).join('')}
  else{const r=await fetch('https://api.anthropic.com/v1/messages',{method:'POST',headers:{'content-type':'application/json','x-api-key':c.k,'anthropic-version':'2023-06-01','anthropic-dangerous-direct-browser-access':'true'},body:JSON.stringify({model:c.m||'claude-haiku-5-5',max_tokens:2000,system:sys,messages:[{role:'user',content:t}]})});
    const j=await r.json();if(!r.ok)throw new Error(j.error&&j.error.message||('HTTP '+r.status));raw=j.content.map(p=>p.text||'').join('')}
  const js=JSON.parse((raw||'').replace(/^[\s\S]*?(\{)/,'$1').replace(/\}[^}]*$/,'}'));
  return {title:js.title||'',summary:js.summary||'',events:(js.events||[]).filter(e=>/^\d{4}-\d{2}-\d{2}$/.test(e.date)).map(e=>({title:String(e.title||'Event').slice(0,90),type:ETYPES.includes(e.type)?e.type:typeOf(e.title||''),date:e.date,time:/^\d{2}:\d{2}$/.test(e.time||'')?e.time:'',notes:e.notes||'',sel:daysTo(e.date)>=-1}))}}
function showFound(){const f=CIRC.found;const r=$('cres');if(!r)return;
  if(!f.length){r.innerHTML='<p class="small">No dates found. Check the text above (you can correct it), or add the date by hand on the <a href="#dates">Dates</a> page.</p>';return}
  r.innerHTML=`<h3 class="cat">Dates found (${f.length}) - check, edit, then add</h3>${CIRC.sum?`<p class="small">${esc(CIRC.sum)}</p>`:''}<div class="found">${f.map((e,i)=>`<div class="fr"><input type="checkbox" data-fi="${i}" ${e.sel?'checked':''} aria-label="Include"><input class="fi" data-ff="title" data-fi2="${i}" value="${esc(e.title)}"><select data-ff="type" data-fi2="${i}">${ETYPES.map(t=>`<option ${t===e.type?'selected':''}>${t}</option>`).join('')}</select><input type="date" data-ff="date" data-fi2="${i}" value="${e.date}"><input type="time" data-ff="time" data-fi2="${i}" value="${e.time||''}"></div>${e.notes?`<p class="small" style="margin:-2px 0 8px 34px">${esc(e.notes)}</p>`:''}`).join('')}</div>
  <label class="small" style="font-weight:600;display:block;margin-top:8px">Circular title<input id="cti" class="fi" value="${esc(CIRC.title||CIRC.name.replace(/\.[a-z]+$/i,'')||'Circular')}"></label><div class="bar2"><button class="cont" id="addf">Add selected to my dates</button></div>`;
  r.querySelectorAll('[data-fi]').forEach(c=>c.onchange=()=>{f[+c.dataset.fi].sel=c.checked});
  r.querySelectorAll('[data-ff]').forEach(c=>c.oninput=()=>{f[+c.dataset.fi2][c.dataset.ff]=c.value});
  $('addf').onclick=()=>{const pick=f.filter(e=>e.sel);if(!pick.length)return;const cid=uid();const ev=getEvents();pick.forEach(e=>ev.push({id:uid(),title:e.title,type:e.type,date:e.date,time:e.time||'',notes:e.notes||'',src:cid}));saveEvents(ev);
    const cl=LS.get('circulars',[])||[];cl.push({id:cid,title:$('cti').value.trim()||'Circular',at:todayISO(),n:pick.length,sum:CIRC.sum||'',by:CIRC.by==='AI'?'read with AI':''});LS.set('circulars',cl.slice(-50));CIRC={text:'',name:'',found:[]};drawNav();location.hash='#dates'}}

/* ---------- references for a topic ---------- */
function refLinks(topic,subject){const q=encodeURIComponent(topic.replace(/[-–:()]/g,' ').replace(/\s+/g,' ').trim());const qs=encodeURIComponent((topic+' '+subject).replace(/[-–:()]/g,' ').replace(/\s+/g,' ').trim());
  return `<p class="refs"><span>Learn more:</span><a href="https://en.wikipedia.org/w/index.php?search=${q}" target="_blank" rel="noopener">Wikipedia</a><a href="https://www.google.com/search?q=${qs}+site%3Ageeksforgeeks.org" target="_blank" rel="noopener">GeeksforGeeks</a><a href="https://www.youtube.com/results?search_query=${qs}+NPTEL" target="_blank" rel="noopener">NPTEL video</a><a href="https://www.youtube.com/results?search_query=${qs}+lecture" target="_blank" rel="noopener">YouTube</a><a href="https://scholar.google.com/scholar?q=${q}" target="_blank" rel="noopener">Scholar</a></p>`}
function addRefs(t,subject){const h=t.querySelector('h4');if(!h||t.querySelector('.refs'))return;const name=h.textContent.replace(/\s+/g,' ').trim();const where=t.querySelector('.prac')||null;const div=document.createElement('div');div.innerHTML=refLinks(name,subject);where?where.after(div.firstChild):t.appendChild(div.firstChild)}
