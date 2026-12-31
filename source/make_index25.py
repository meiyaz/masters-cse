import os
import json, re
W = '/home/claude/work'
D = json.load(open(W + '/data3.json'))
css = open(W + '/site_style.css').read()
css = re.sub(r'@page[^}]*}', '', css)
css = re.sub(r'@media print[^}]*}\s*}', '', css)
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/').replace('<!--', '<\\u0021--')
blob = js(D)
import sys; sys.path.insert(0, W)
from r2025_parse import parse
r25blob = js(parse(W + '/r2025_courses.txt'))

page = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0b3d6e">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icons/favicon.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Semora">
<title>Semora - M.E. CSE study companion</title>
<meta name="claude:search" content="Study portal for M.E. Computer Science, chosen by semester. Each subject has its syllabus with unit-wise class notes for revision, a checklist that tracks revised topics and finished questions, and CAT and assignment papers with full answers, each downloadable as PDF. Looks like a course notes site with tabs and progress bars.">
<style>
:root{color-scheme:light dark;--bg:light-dark(#eef2f6,#0e1620);--ink:light-dark(#14202b,#e6edf3);--navy:#0b3d6e;--brand:light-dark(#0b3d6e,#9cc3ea);--card:light-dark(#fff,#172330);--soft:light-dark(#eef3f8,#1d2b3a);--line:light-dark(#d5dee8,#2a3a4b);--mut:light-dark(#566472,#9fb0c0);--acc:#d9480f;--ok:#1e7d46;--warn:#d9480f;--shadow:0 1px 3px rgba(0,0,0,.12)}
:root[data-theme=light]{color-scheme:light!important}:root[data-theme=dark]{color-scheme:dark!important}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",Roboto,Arial,"Liberation Sans",Helvetica,sans-serif;overflow-x:clip}
button,select,input{font:inherit}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style></head><body>
<script>try{let t=localStorage.getItem("mecse.theme");if(!t){const st=JSON.parse(localStorage.getItem("mecse.state.v2")||"{}");t=st.ui&&st.ui.theme}if(t&&t!=="auto"){document.documentElement.dataset.theme=t;document.documentElement.style.setProperty("color-scheme",t,"important")}}catch(e){}</script>
<style>
header{background:var(--navy);color:#fff;padding:18px 16px 0}
.wrap{max-width:1180px;margin:0 auto}
.hrow{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
header h1{margin:0;font-size:clamp(22px,4vw,32px);line-height:1.1;font-weight:650}
header p{margin:4px 0 12px;color:#c9d8ea;font-size:15px}
#sem{background:#fff;color:#14202b;border:0;border-radius:8px;min-height:44px;padding:8px 10px;font-size:16px}
.subs{display:flex;gap:2px;overflow-x:auto;scrollbar-width:thin}
.subs button{flex:none;border:0;background:transparent;color:#c9d8ea;padding:12px 14px;border-radius:8px 8px 0 0;cursor:pointer;font-weight:600;min-height:44px}
.subs button[aria-selected=true]{background:var(--bg);color:var(--ink)}
button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
</style>
<style>
.app{display:grid;grid-template-columns:270px minmax(0,1fr);min-height:100vh}
aside{background:var(--navy);color:#dbe6f3;padding:16px 12px;position:sticky;top:0;height:100vh;overflow-y:auto}
aside h1{font-size:20px;line-height:1.15;margin:0 0 4px;color:#fff;font-weight:650}
aside .tag{font-size:12px;line-height:1.35;color:#a9c0da;margin:2px 0 10px}
#q{width:100%;margin:10px 0 2px;min-height:44px;border-radius:8px;border:0;padding:8px 12px;font-size:16px;background:#fff;color:#14202b}
.topbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-bottom:10px}.topbar .crumb{margin:0}
#acct{display:flex;gap:8px;align-items:center;font-size:14px;color:var(--mut)}
#acct button{min-height:40px;border-radius:8px;padding:6px 14px;font-weight:600;cursor:pointer;border:1px solid var(--line);background:var(--card);color:var(--ink)}
#acct button.pri{background:var(--navy);border-color:var(--navy);color:#fff}
.dot{width:9px;height:9px;border-radius:50%;display:inline-block;background:#1e7d46}.dot.off{background:#d9480f}.dot.wait{background:#c9a400}
.modal{position:fixed;inset:0;background:rgba(10,20,30,.55);display:grid;place-items:center;z-index:60;padding:16px}
.modal form{background:var(--card);color:var(--ink);border-radius:14px;padding:22px;width:min(420px,100%);display:grid;gap:10px;box-shadow:0 10px 40px rgba(0,0,0,.35)}
.modal h2{margin:0;font-size:22px}.modal p{margin:0;color:var(--mut);font-size:14px}
.modal input{min-height:46px;border-radius:8px;border:1px solid var(--line);padding:8px 12px;font-size:16px;background:var(--bg);color:var(--ink)}
.modal .row{display:flex;flex-wrap:wrap;gap:8px}.modal button{min-height:44px;border-radius:8px;padding:8px 16px;font-weight:600;cursor:pointer;border:1px solid var(--line);background:var(--bg);color:var(--ink)}
.modal button.pri{background:var(--navy);color:#fff;border-color:var(--navy)}.modal .err{color:#c0392b;font-size:14px;min-height:18px}
.res{display:grid;gap:8px;max-width:1000px}.res a{display:block;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;color:var(--ink);text-decoration:none}.res a small{display:block;color:var(--mut);font-size:12px}.res mark{background:#ffe08a;color:inherit}
.elx{background:var(--card);border:1px dashed var(--line);border-radius:12px;padding:16px;margin-top:14px}.elx h3{margin:0 0 4px;font-size:18px}.elx p{margin:0;color:var(--mut)}
@media(max-width:700px){.ov{border:0;background:transparent}.lvl{min-width:0!important}.lvl,.lvl tbody{display:block;width:100%}.lvl .secs{flex-wrap:wrap}.lvl thead{display:none}.lvl tr{display:grid;grid-template-columns:1fr 1fr;gap:8px 14px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;margin-bottom:10px}.lvl tbody th{grid-column:1/-1;border:0;padding:0}.lvl td{border:0;padding:0}.lvl td::before{content:attr(data-l);display:block;font-size:12px;color:var(--mut)}.lvl td.na{display:none}}
.toast{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);background:#14202b;color:#fff;border-radius:10px;padding:10px 14px;display:flex;gap:12px;align-items:center;z-index:50;box-shadow:0 4px 18px rgba(0,0,0,.3)}
.toast button{background:#d9480f;color:#fff;border:0;border-radius:8px;min-height:40px;padding:6px 12px;font-weight:600;cursor:pointer}
aside label{font-size:12px;color:#a9c0da;display:block;margin:10px 0 4px}
#sem{width:100%;background:#fff;color:#14202b;border:0;border-radius:8px;min-height:44px;padding:8px 10px;font-size:16px}
.nav{list-style:none;margin:8px 0 0;padding:0}
.nav a{display:flex;justify-content:space-between;gap:8px;align-items:center;color:#dbe6f3;text-decoration:none;padding:9px 10px;border-radius:8px;min-height:40px;font-weight:600}
.nav a:hover{background:rgba(255,255,255,.08)}
.nav a[aria-current=page]{background:#fff;color:#0b3d6e}
.nav .lv2 a{font-weight:500;padding-left:24px;font-size:15px;min-height:36px}
.nav .pc{font-size:12px;font-weight:600;opacity:.85}
.nav .sep{font-size:12px;color:#a9c0da;margin:14px 10px 4px;display:flex;justify-content:space-between;align-items:center}
.nav .sep button{background:none;border:0;color:#a9c0da;font-size:12px;cursor:pointer;padding:4px 0;text-decoration:underline}
.grp{border-top:1px solid rgba(255,255,255,.16);padding:4px 0}
.grp:last-of-type{border-bottom:1px solid rgba(255,255,255,.16)}
.gh{display:flex;align-items:center;gap:2px}
.gh a{flex:1}
.gh button{flex:none;width:40px;height:40px;border:0;border-radius:8px;background:transparent;color:#dbe6f3;cursor:pointer;font-size:16px;transition:transform .15s}
.gh button:hover{background:rgba(255,255,255,.08)}
.grp.open .gh button{transform:rotate(90deg)}
.grp .lv2{display:none;border-left:2px solid rgba(255,255,255,.18);margin:2px 0 6px 18px}
.grp.open .lv2{display:block}
.nav .lv2 a{padding-left:12px}
.gh small{display:block;font-weight:400;font-size:11px;color:#a9c0da;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.gh a[aria-current=page] small{color:#4b6580}
.pn{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;max-width:1000px;margin-top:16px}
.pn a{flex:1 1 220px;display:block;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:10px;padding:10px 14px;text-decoration:none;min-height:44px}
.pn a small{display:block;color:var(--mut);font-size:12px}.pn a.nx{text-align:right}
.cont{display:inline-flex;margin-top:12px;background:var(--navy);color:#fff;text-decoration:none;border-radius:8px;padding:10px 16px;font-weight:600;min-height:44px;align-items:center}
.lvl .secs a{font-size:12px;font-weight:500}.doc h3 .m{flex:none}.secs{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.secs a{font-size:12px;padding:3px 9px;border-radius:12px;background:var(--bg);color:var(--ink);text-decoration:none;border:1px solid var(--line)}
#menu{display:none}
.content{padding:18px 18px 48px;min-width:0}
.crumb{font-size:14px;color:var(--mut);margin-bottom:10px}
@media(max-width:860px){.app{grid-template-columns:1fr}aside{position:fixed;inset:0 auto 0 0;width:86%;max-width:320px;z-index:20;transform:translateX(-105%);transition:transform .2s}
 aside.open{transform:none;box-shadow:0 0 0 100vmax rgba(0,0,0,.4)}#menu{display:inline-flex}}
#menu{align-items:center;gap:6px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:8px;min-height:44px;padding:8px 14px;font-weight:600;cursor:pointer;margin-bottom:10px}
button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
.pgp{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 14px;border-radius:8px;border:1px solid var(--line);background:var(--card);font-size:15px}.pgp:empty{display:none}.pgp i{display:inline-block;width:90px;height:8px;border-radius:4px;background:var(--line);overflow:hidden}.pgp i b{display:block;height:100%;background:#1e7d46}
.bar a{display:inline-flex;align-items:center;min-height:44px;padding:9px 16px;border-radius:8px;text-decoration:none;font-weight:600}
.dl{background:var(--acc);color:#fff}
.ghost{border:1px solid var(--line);color:var(--ink);background:var(--card)}
select.j{min-height:44px;padding:8px 10px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:16px;max-width:100%}
#msg{font-size:14px;color:var(--mut);min-height:18px;margin:-4px 0 8px}
.doc{background:#fff;color:#1a1a1a;border-radius:10px;padding:clamp(16px,4vw,40px);box-shadow:0 1px 3px rgba(0,0,0,.12);max-width:1000px}
.doc .tbl{overflow-x:auto}.doc table{font-size:14px}
.doc h3{scroll-margin-top:12px;display:flex;gap:10px;align-items:flex-start}
.doc h3.unit{background:#0b3d6e;color:#fff;border:0}
.doc .topic{border-bottom:1px solid #e6ecf2;padding-bottom:6px}
.doc .topic h4{display:flex;gap:10px;align-items:center;font-size:16px;border:0;margin-top:16px}
.doc .syl{background:#f4f7fb;padding:6px 10px;border:1px solid #d3dfec}
.doc .syltab{border-collapse:collapse;width:100%;margin:8px 0;font-size:14px}.doc .syltab th,.doc .syltab td{border:1px solid #c9d5e3;padding:6px 9px;text-align:left;vertical-align:top}.doc .syltab th{background:#eef3f9}.doc .map td,.doc .map th{text-align:center}
.doc .cinfo{border:1px solid #d3dfec;border-radius:10px;padding:4px 16px 10px;margin:14px 0;background:#fbfcfe}.doc .cinfo summary{cursor:pointer;font-weight:600;padding:10px 0;color:#0b3d6e}.doc .glance li{margin:4px 0}
.doc .notes-h{margin-top:26px;font-size:20px;border:0}
.doc input[type=checkbox]{width:22px;height:22px;flex:none;accent-color:#1e7d46;margin-top:1px;cursor:pointer}
.doc .done{opacity:.75}
.prac{font-size:14px}.prac a{display:inline-block;margin:2px 4px 2px 0;padding:3px 10px;border-radius:12px;background:#e8eef6;color:#0b3d6e;text-decoration:none;font-weight:600}
</style>
<div class="app">
<aside id="side"><div class="sscroll" id="sscroll"><a class="brand" href="#home" aria-label="Semora home"><span class="logo">S</span><span><b>Semora</b><small>M.E. CSE study companion</small></span></a><p class="semtag" id="semtag"></p><div class="ppills" id="prog"></div>
<ul class="nav" id="nav"></ul><div class="side-foot" id="me"></div></div></aside>
<main class="content">
<button id="menu" aria-controls="side" aria-expanded="false">☰ Menu</button>
<div class="topbar"><div class="crumb" id="crumb"></div><div class="tbr"><div id="modesw"></div><div id="acct"></div></div></div>
<div class="bar" id="bar"><span class="pgp" id="pgp"></span><a class="dl" id="dl" href="#" download>Download PDF</a></div>
<div id="msg" role="status"></div>
<section id="view"></section>
</main></div>
<style>
.ov{overflow-x:auto;background:var(--card);border:1px solid var(--line);border-radius:12px;margin-bottom:16px}
.lvl{border-collapse:collapse;width:100%;font-size:14px;min-width:820px}
.lvl th,.lvl td{border:0;border-bottom:1px solid var(--line);padding:10px 10px;text-align:left;vertical-align:middle;background:transparent;color:var(--ink)}
.lvl thead th{font-size:12px;color:var(--mut);font-weight:600;white-space:nowrap}
.lvl tbody th a{color:var(--ink);font-weight:700;text-decoration:none;font-size:16px}.lvl tbody th small{display:block;color:var(--mut);font-weight:400;font-size:12px}
.lvl .lv{display:flex;justify-content:space-between;gap:6px;font-size:13px}.lvl .lv span{color:var(--mut)}
.lvl .na{color:var(--mut)}.lvl tr.tot th,.lvl tr.tot td{background:light-dark(#f4f7fb,#1d2b3a)}
h3.sub{margin:8px 0 8px;font-size:18px}.key{color:var(--mut);margin-top:14px}a.card{text-decoration:none;display:block}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;cursor:pointer;color:var(--ink);text-align:left;font:inherit}
.card h3{margin:0 0 2px;font-size:18px}.card .c{color:var(--mut);font-size:13px;margin:0 0 10px}
.meter{font-size:13px;color:var(--mut);margin-top:8px}
.track{height:8px;background:var(--line);border-radius:4px;overflow:hidden;margin-top:3px}.track i{display:block;height:100%;background:var(--ok)}
.hero{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px;margin-bottom:14px}
.hero h2{margin:0 0 4px;font-size:clamp(22px,3vw,28px)}.hero p{margin:0;color:var(--mut)}
.big{font-size:40px;font-weight:700;color:var(--ok);line-height:1}
.cl h3{margin:20px 0 6px;font-size:17px}
.cl label{display:flex;gap:10px;align-items:flex-start;padding:7px 4px;border-bottom:1px solid var(--line);cursor:pointer}
.cl input{width:22px;height:22px;flex:none;accent-color:#1e7d46}
.cl .pp{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}
.cl .pp label{border:1px solid var(--line);border-radius:16px;padding:4px 10px;font-size:14px}
.reset{background:transparent;border:1px solid var(--line);color:var(--mut);border-radius:8px;min-height:44px;padding:8px 14px;cursor:pointer}
</style>
<script type="application/json" id="data">''' + blob + '''</script>
<script type="application/json" id="r25">''' + r25blob + '''</script>
<script>
{
const D=JSON.parse(document.getElementById('data').textContent);const R25=JSON.parse(document.getElementById('r25').textContent);const RC=Object.fromEntries(R25.map(c=>[c.code,c]));
const $=id=>document.getElementById(id);
const nav=$('nav'),view=$('view'),dl=$('dl'),pgp=$('pgp'),msg=$('msg'),bar=$('bar'),crumb=$('crumb'),side=$('side'),menu=$('menu');
/* Semester I, and the subjects that come after it. All parts of the site see them as one list. */
const NOW=D.sems[0],NXT=D.sems[1]||{name:'Later semesters',subjects:[]};
const SEM={id:NOW.id,name:NOW.name,subjects:[...NOW.subjects,...NXT.subjects]};
const semOf=s=>s.nx?NXT.name:NOW.name;

/* ---------- progress store: local cache + Turso cloud sync ---------- */
const CK='mecse.state.v2';
let ST=(()=>{try{return JSON.parse(localStorage.getItem(CK))||null}catch(e){return null}})()||{t:{},ui:{}};
if(!ST.migrated){try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);
  if(k.startsWith('mecse.s1.')&&localStorage.getItem(k)==='1')ST.t[k.slice(9)]={v:1,ts:Date.now()};
  if(k.startsWith('mecse.ui.'))ST.ui[k.slice(9)]=JSON.parse(localStorage.getItem(k))}}catch(e){}ST.migrated=1}
const saveLocal=()=>{try{localStorage.setItem(CK,JSON.stringify(ST))}catch(e){}};saveLocal();
ST.uts=ST.uts||{};ST.act=ST.act||{};if(!ST.v3){const n=Date.now();for(const k of Object.keys(ST.ui))if(!['open','events','circulars'].includes(k))ST.uts[k]=ST.uts[k]||n;['events','circulars'].forEach(k=>{(ST.ui[k]||[]).forEach(e=>{e.ts=e.ts||n})});ST.lp=0;ST.v3=1}
const DEV=(()=>{try{let d=localStorage.getItem('mecse.dev');if(!d){d='d'+Date.now().toString(36)+Math.random().toString(36).slice(2,6);localStorage.setItem('mecse.dev',d)}return d}catch(e){return 'dx'}})();
const dayKey=()=>{const d=new Date();return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const store={get(k){const e=ST.t[k];return !!(e&&e.v)},set(k,v){const now=Date.now();ST.t[k]={v:v?1:0,ts:now};if(v){const a=ST.act[dayKey()]||{n:0};a.n++;a.ts=now;ST.act[dayKey()]=a}saveLocal();cloud.push()}};
const LOCAL_KEYS=new Set(['open','mode','tvoice','more']);
const LS={get(k,d){return k in ST.ui?ST.ui[k]:d},set(k,v){ST.ui[k]=v;if(!LOCAL_KEYS.has(k))ST.uts[k]=Date.now();saveLocal();if(!LOCAL_KEYS.has(k))cloud.push(true)}};
const TK='mecse.turso',TURL='https://masters-meiyaz.aws-ap-south-1.turso.io',ROW='me';
/* Semora's own data service, which stands in front of MongoDB and keeps its password. On Vercel it is on the same address as the site. The local server fills it in when server/.env has a MongoDB address. Anywhere else API_URL is empty and the app uses Turso */
const API_URL=/\.vercel\.app$/.test(location.hostname)?'/api/db':'',API=(()=>{try{const a=localStorage.getItem('mecse.api');return a==='turso'?'':a||API_URL}catch(e){return API_URL}})(),SKEY=API?'mecse.sync':TK;
const cloud={cfg:(()=>{let c=null;try{c=JSON.parse(localStorage.getItem(SKEY))}catch(e){}return c&&c.token&&!c.builtin?c:null})(),status:'off',timer:null,busy:false,
  ok(){return !/claude|claudeusercontent/.test(location.hostname)},
  get user(){return this.cfg&&this.cfg.token?this.cfg:null},
  /* notes, stories and recordings: with the data service every device may read them, signed in or not */
  get open(){return this.ok()&&(API?true:!!this.user)},
  saveCfg(){try{this.cfg?localStorage.setItem(SKEY,JSON.stringify(this.cfg)):localStorage.removeItem(SKEY)}catch(e){}},
  async api(body,token){const t=token||(this.cfg&&this.cfg.token);const r=await fetch(API,{method:'POST',cache:'no-store',headers:Object.assign({'Content-Type':'application/json'},t?{Authorization:'Bearer '+t}:null),body:JSON.stringify(body)});let j={};try{j=await r.json()}catch(x){}if(!r.ok){const e=new Error(j.error||('HTTP '+r.status));e.code=r.status;throw e}return j},
  sql(stmts,token){return API&&token!=='turso'?this.api({ops:stmts.map(([q,a])=>[q,(a||[]).map(String)])}).then(j=>j.results):this.tsql(stmts,token==='turso'?JSON.parse(localStorage.getItem(TK)).token:token)},
  async tsql(stmts,token){const body={requests:stmts.map(([sql,args])=>({type:'execute',stmt:{sql,args:(args||[]).map(v=>({type:'text',value:String(v)}))}})).concat([{type:'close'}])};
    const r=await fetch(TURL+'/v2/pipeline',{method:'POST',cache:'no-store',headers:{'Authorization':'Bearer '+(token||this.cfg.token),'Content-Type':'application/json'},body:JSON.stringify(body)});
    if(!r.ok){let t='';try{t=await r.text()}catch(x){}let m=t;try{m=JSON.parse(t).error||t}catch(x){}const auth=r.status===401||r.status===403||/jwt|token|auth|unauthori/i.test(t);const e=new Error(m||('HTTP '+r.status));e.code=auth?401:r.status;throw e}
    const j=await r.json();const bad=(j.results||[]).find(x=>x.type==='error');if(bad){const e=new Error(bad.error&&bad.error.message||'sql');e.code='sql';throw e}
    return j.results.filter(x=>x.type==='ok').map(x=>x.response&&x.response.result)},
  async connect(token){if(API){const j=await this.api({pin:token,device:DEV});this.cfg={token:j.token};ST.lp=0}else{await this.sql([['SELECT 1']],token);this.cfg={token}}this.saveCfg();await this.pull()},
  disconnect(){},
  init(){if(!this.ok()){acct();return}
    addEventListener('online',()=>this.pull());document.addEventListener('visibilitychange',()=>{if(!document.hidden)this.pull()});
    if(this.user)this.pull();else acct()},
  schema:[
    'CREATE TABLE IF NOT EXISTS ticks (key TEXT PRIMARY KEY, done INTEGER NOT NULL, ts INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT, ts INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS events (id TEXT PRIMARY KEY, title TEXT, type TEXT, date TEXT, time TEXT, notes TEXT, source TEXT, deleted INTEGER DEFAULT 0, ts INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS circulars (id TEXT PRIMARY KEY, title TEXT, read_on TEXT, dates_added INTEGER, summary TEXT, read_by TEXT, file TEXT, text TEXT, deleted INTEGER DEFAULT 0, ts INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS activity (day TEXT, device TEXT, ticks INTEGER, ts INTEGER, PRIMARY KEY (day, device))',
    'CREATE TABLE IF NOT EXISTS devices (id TEXT PRIMARY KEY, agent TEXT, screen TEXT, first_seen TEXT, last_seen TEXT)',
    'CREATE TABLE IF NOT EXISTS progress (id TEXT PRIMARY KEY, data TEXT NOT NULL, updated_at TEXT NOT NULL)'],
  rows(res){return ((res&&res.rows)||[]).map(r=>r.map(c=>c&&typeof c==='object'?(c.type==='null'?null:c.value):c))},
  mergeList(key,remote){const loc=LS.get(key,[])||[];const m=Object.fromEntries(loc.map(e=>[e.id,e]));let ch=false;
    for(const r of remote){const l=m[r.id];if(!l||(r.ts||0)>(l.ts||0)){m[r.id]=r;ch=true}}
    if(ch)ST.ui[key]=Object.values(m);return ch},
  async pull(){if(!this.user||this.busy||!navigator.onLine)return;this.busy=true;this.set('wait');
    try{const res=await this.sql([...this.schema.map(q=>[q]),['SELECT key, done, ts FROM ticks'],['SELECT key, value, ts FROM settings'],['SELECT id,title,type,date,time,notes,source,deleted,ts FROM events'],['SELECT id,title,read_on,dates_added,summary,read_by,file,text,deleted,ts FROM circulars'],['SELECT data FROM progress WHERE id = ?',[ROW]]]);
      const n=this.schema.length;const [T,S,E,C,P]=[res[n],res[n+1],res[n+2],res[n+3],res[n+4]].map(x=>this.rows(x));let ch=false;
      if(P[0]&&!ST.legacyMerged){try{const d=JSON.parse(P[0][0]);for(const [k,e] of Object.entries(d.t||{})){const l=ST.t[k];if(!l||(e.ts||0)>(l.ts||0)){ST.t[k]=e;ch=true}}for(const [k,v] of Object.entries(d.ui||{}))if(!(k in ST.ui)){ST.ui[k]=v;ST.uts[k]=1;ch=true}}catch(e){}ST.legacyMerged=1}
      for(const [k,d,ts] of T){const l=ST.t[k];if(!l||(+ts)>(l.ts||0)){ST.t[k]={v:+d,ts:+ts};ch=true}}
      for(const [k,v,ts] of S){if(LOCAL_KEYS.has(k)||k==='events'||k==='circulars')continue;if(!ST.uts[k]||(+ts)>ST.uts[k]){try{ST.ui[k]=JSON.parse(v)}catch(e){ST.ui[k]=v}ST.uts[k]=+ts;ch=true}}
      ch=this.mergeList('events',E.map(([id,title,type,date,time,notes,source,deleted,ts])=>({id,title,type,date,time:time||'',notes:notes||'',src:source||'',deleted:+deleted||0,ts:+ts})))||ch;
      ch=this.mergeList('circulars',C.map(([id,title,at,nd,sum,by,file,text,deleted,ts])=>({id,title,at,n:+nd||0,sum:sum||'',by:by||'',file:file||'',text:text||'',deleted:+deleted||0,ts:+ts})))||ch;
      saveLocal();if(ch){route(true);if(typeof setTheme==='function'&&ST.ui.theme)setTheme(ST.ui.theme)}this.busy=false;await this.write(true)}
    catch(e){this.busy=false;this.fail(e)}},
  push(quiet){if(!this.user)return;clearTimeout(this.timer);if(!quiet)this.set('wait');this.timer=setTimeout(()=>this.write(),1200)},
  async write(force){if(!this.user)return;if(!navigator.onLine){this.set('err');return}
    const since=ST.lp||0,start=Date.now(),q=[];
    for(const [k,e] of Object.entries(ST.t))if((e.ts||0)>since)q.push(['INSERT INTO ticks (key, done, ts) VALUES (?, ?, ?) ON CONFLICT(key) DO UPDATE SET done = excluded.done, ts = excluded.ts WHERE excluded.ts > ticks.ts',[k,e.v?1:0,e.ts||start]]);
    for(const [k,ts] of Object.entries(ST.uts))if(ts>since&&!LOCAL_KEYS.has(k)&&k!=='events'&&k!=='circulars')q.push(['INSERT INTO settings (key, value, ts) VALUES (?, ?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value, ts = excluded.ts WHERE excluded.ts > settings.ts',[k,JSON.stringify(ST.ui[k]===undefined?null:ST.ui[k]),ts]]);
    for(const e of (ST.ui.events||[]))if((e.ts||start)>since)q.push(['INSERT INTO events (id,title,type,date,time,notes,source,deleted,ts) VALUES (?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET title=excluded.title,type=excluded.type,date=excluded.date,time=excluded.time,notes=excluded.notes,source=excluded.source,deleted=excluded.deleted,ts=excluded.ts WHERE excluded.ts > events.ts',[e.id,e.title||'',e.type||'',e.date||'',e.time||'',e.notes||'',e.src||'',e.deleted?1:0,e.ts||start]]);
    for(const c of (ST.ui.circulars||[]))if((c.ts||start)>since)q.push(['INSERT INTO circulars (id,title,read_on,dates_added,summary,read_by,file,text,deleted,ts) VALUES (?,?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET title=excluded.title,read_on=excluded.read_on,dates_added=excluded.dates_added,summary=excluded.summary,read_by=excluded.read_by,file=excluded.file,text=excluded.text,deleted=excluded.deleted,ts=excluded.ts WHERE excluded.ts > circulars.ts',[c.id,c.title||'',c.at||'',c.n||0,c.sum||'',c.by||'',c.file||'',c.text||'',c.deleted?1:0,c.ts||start]]);
    for(const [d,a] of Object.entries(ST.act))if((a.ts||0)>since)q.push(['INSERT INTO activity (day, device, ticks, ts) VALUES (?, ?, ?, ?) ON CONFLICT(day, device) DO UPDATE SET ticks = excluded.ticks, ts = excluded.ts',[d,DEV,a.n,a.ts]]);
    const nowIso=new Date().toISOString();q.push(['INSERT INTO devices (id, agent, screen, first_seen, last_seen) VALUES (?, ?, ?, ?, ?) ON CONFLICT(id) DO UPDATE SET agent = excluded.agent, screen = excluded.screen, last_seen = excluded.last_seen',[DEV,navigator.userAgent.slice(0,200),screen.width+'x'+screen.height,nowIso,nowIso]]);
    try{if(!ST.schemaOk){await this.sql(this.schema.map(x=>[x]));ST.schemaOk=1}
      for(let i=0;i<q.length;i+=200)await this.sql(q.slice(i,i+200));
      ST.lp=start;saveLocal();this.set('ok')}
    catch(e){this.fail(e)}},
  fail(e){this.set(e&&e.code===401?'auth':'err')},
  set(st){this.status=st;acct()}};
function acct(){const a=$('acct');if(!a)return;if(!cloud.ok()){a.innerHTML='';return}
  const st=!cloud.user?['Ticks stay on this device only','Turn on sync']:{err:['Offline - changes will sync later'],auth:API?['Sync stopped - sign in again','Enter PIN']:['Sync stopped - token not accepted','Paste a new token']}[cloud.status];
  a.innerHTML=st?`<span class="syncwarn"><span class="dot off"></span> ${st[0]}</span>${st[1]?` <button type="button" class="syncbtn" data-sync>${st[1]}</button>`:''}`:'';
  const b=a.querySelector('[data-sync]');if(b)b.onclick=authModal}
function authModal(){const w=document.createElement('div');w.className='modal';
  w.innerHTML=API?`<form><h2>Turn on sync</h2>
  <p>Enter your Semora PIN once on this device. Your ticks, dates and profile then stay the same on phone and laptop.</p>
  <input type="password" name="tk" placeholder="Your PIN" required minlength="6" autocomplete="current-password" spellcheck="false">
  <div class="err" id="ae"></div><div class="row"><button class="pri" type="submit">Sign in</button><button type="button" data-x>Cancel</button></div></form>`:`<form><h2>Turn on cloud sync</h2>
  <p>Ticks are saved to your Turso database <b>masters</b> (free tier). Paste its database token once on each device - phone and laptop then stay in step.</p>
  <ol style="margin:0;padding-left:20px;font-size:14px;color:var(--mut)"><li>Turso dashboard → database <b>masters</b> → <b>Create token</b> (read &amp; write), or run <code>turso db tokens create masters</code>.</li><li>Copy it and paste below.</li></ol>
  <input type="password" name="tk" placeholder="Paste database token (eyJ…)" required autocomplete="off" spellcheck="false">
  <p style="font-size:13px">The token stays on this device and is sent only to your Turso database. It is not in the website code.</p>
  <div class="err" id="ae"></div><div class="row"><button class="pri" type="submit">Connect</button><button type="button" data-x>Cancel</button></div></form>`;
  document.body.appendChild(w);const f=w.querySelector('form'),er=w.querySelector('#ae');const close=()=>w.remove();
  w.querySelector('[data-x]').onclick=close;w.addEventListener('click',e=>{if(e.target===w)close()});f.tk.focus();
  f.onsubmit=async e=>{e.preventDefault();const tk=f.tk.value.trim();er.textContent='Connecting…';
    try{await cloud.connect(tk);close()}
    catch(x){er.textContent=API?(x.code?x.message:'Could not reach Semora. Check your internet connection.'):x.code===401?'Turso rejected that token ('+x.message+'). Create a new database token for "masters" (read & write) and paste it here.':x.code==='sql'?'Database error: '+x.message:x.code?'Turso error '+x.code+': '+x.message:'Could not reach Turso. Check your internet connection.'}}}
let downloads=null;try{if(window.claude&&claude.use)claude.use('downloads').then(d=>{downloads=d}).catch(()=>{})}catch(e){}
const subj=sid=>SEM.subjects.find(s=>s.sid===sid);
const tkeys=s=>s.units.flatMap((u,ui)=>u.names.map((_,ti)=>`t:${s.sid}:${ui}:${ti}`));
const pkeys=p=>p.qs.map(q=>`q:${p.pid}:${q}`);
const qkeys=s=>s.papers.flatMap(pkeys);
const pct=ks=>{const n=ks.length,d=ks.filter(k=>store.get(k)).length;return [d,n,n?Math.round(100*d/n):0]};
const meter=(label,ks)=>{const [d,n,p]=pct(ks);return `<div class="meter">${label}: ${d}/${n} (${p}%)<div class="track"><i style="width:${p}%"></i></div></div>`};
const cell=ks=>{if(!ks.length)return '<td class="na">-</td>';const [d,n,p]=pct(ks);return `<td><div class="lv"><b>${p}%</b><span>${d}/${n}</span></div><div class="track"><i style="width:${p}%;background:${p===100?'#0d9488':p>=50?'#6366f1':p>0?'#f59e0b':'transparent'}"></i></div></td>`};
let pendingGo=null,cur='home';
let openG=new Set(LS.get('open',[]));
let MODE=LS.get('mode','prep');
const BK=s=>((D.bank&&D.bank[s.sid])||[]).filter(x=>!x.x);const EXQ=s=>((D.bank&&D.bank[s.sid])||[]).filter(x=>x.x);
const eses=s=>s.papers.filter(p=>/-ese2?$/.test(p.pid)).reverse();/* newest first */const exl=l=>l.replace('Semester Exam Dec 2026','Dec 2026 exam').replace('Semester Exam','Jan 2026 exam');
const wpapers=s=>s.papers.filter(p=>!/-ese2?$/.test(p.pid));
const done=it=>it.ks.some(k=>store.get(k));
const bpct=items=>{const n=items.length,d=items.filter(done).length;return [d,n,n?Math.round(100*d/n):0]};
const pctAny=ks=>ks&&ks.items?bpct(ks.items):pct(ks);
/* the group to study now: Semester I, or the later subjects once the profile says Semester II or more */
const mainNx=()=>semInfo().n>1;const curS=()=>SEM.subjects.filter(s=>!!s.nx===mainNx());const restS=()=>SEM.subjects.filter(s=>!!s.nx!==mainNx());
const restName=()=>mainNx()?'Semester I':NXT.name;
/* a subject without question papers has nothing for Write work yet */
const hasQ=s=>s.papers.length>0||BK(s).length>0;const inMode=s=>MODE==='prep'||s.kind==='lab'||hasQ(s);
/* the CAT and assignment tabs of a subject: every question of those papers on one page */
const QT={cat:['CAT','CAT questions',/-cat-i+$/],asg:['Assignments','Assignment questions',/-a-i+$/]};
const qps=(s,t)=>s.papers.filter(p=>QT[t][2].test(p.pid));const qtabs=s=>Object.keys(QT).filter(t=>qps(s,t).length);
const KIT={};const kit=s=>KIT[s.sid]||(KIT[s.sid]=Object.fromEntries(BK(s).flatMap(x=>x.ks.map((k,i)=>[k,{it:x,i,ks:x.ks}]))));
const qsItems=(s,t)=>qps(s,t).flatMap(p=>pkeys(p).map(k=>kit(s)[k]||{ks:[k]}));
const seq=s=>{if(s.kind==='lab')return MODE==='prep'?[[s.sid+'-syllabus','Syllabus'],[s.sid+'-notes','Lab manual']]:[[s.sid+'-notes','Record']];
 if(MODE==='prep'||!hasQ(s)){return [[s.sid+'-syllabus','Syllabus'],...s.units.map((u,i)=>[s.sid+'-u'+(i+1),'Unit '+(i+1)+': '+u.title.replace(/&/g,'&amp;')]),...qtabs(s).map(t=>[s.sid+'-'+t,QT[t][1]]),...eses(s).map(e=>[e.pid,exl(e.label)+' paper']),[s.sid+'-checklist','Checklist']]}
 return [...wpapers(s).map(p=>[p.pid,p.label]),[s.sid+'-checklist','Checklist']]};
const subjProg=s=>{if(s.kind==='lab')return pct(tkeys(s));if(MODE==='prep'||!hasQ(s)){const it=BK(s),tk=tkeys(s);const d=it.filter(done).length+tk.filter(k=>store.get(k)).length,n=it.length+tk.length;return [d,n,n?Math.round(100*d/n):0]}return pct(wpapers(s).flatMap(pkeys))};
const utk=(s,ui)=>s.units[ui].names.map((_,ti)=>`t:${s.sid}:${ui}:${ti}`);const upct=(s,ui)=>{const it=BK(s).filter(x=>x.u===ui),tk=utk(s,ui);const d=it.filter(done).length+tk.filter(k=>store.get(k)).length,n=it.length+tk.length;return [d,n,n?Math.round(100*d/n):0]};
const pcOf=(s,k)=>{const p=s.papers.find(x=>x.pid===k);const m=k.match(/-u(\\d)$/);if(m){const a=upct(s,+m[1]-1);return a[2]}const w=k.match(/-(cat|asg)$/);if(w)return bpct(qsItems(s,w[1]))[2];if(k.endsWith('-notes'))return pct(tkeys(s))[2];if(p)return pct(pkeys(p))[2];return null};
const SC={cnm:'#3b82f6',dsa:'#8b5cf6',iot:'#06b6d4',pca:'#ec4899',oose:'#f97316',or:'#10b981',adslab:'#a855f7',nplab:'#0ea5e9',dbt:'#0891b2',aos:'#7c3aed',cot:'#db2777',wpd:'#ea580c',mbd:'#059669',rmi:'#2563eb',aoslab:'#9333ea',wplab:'#0284c7',erw:'#b45309',pdl:'#be185d',rps:'#4d7c0f'};const scs=s=>`--sc:${SC[s.sid]||'#818cf8'}`;
const ownerOf=h=>SEM.subjects.find(s=>h.startsWith(s.sid+'-'));
let FLOWNX=null;const mkFlow=()=>{FLOWNX=mainNx();return [...curS(),...restS()].flatMap(s=>seq(s).map(([h,l])=>({h,l,s})))};let FLOW=mkFlow();
function setMode(m){if(m===MODE)return;MODE=m;LS.set('mode',m);FLOW=mkFlow();const s=ownerOf(cur);if(s&&!seq(s).some(([h])=>h===cur)){const w=cur.match(/-(cat|asg)$/),t=qtabs(s).find(t=>qps(s,t).some(p=>p.pid===cur));location.hash=w?qps(s,w[1])[0].pid:t?s.sid+'-'+t:seq(s)[0][0];return}route(true)}
function modeSw(){return `<div class="modesw" role="radiogroup" aria-label="Study mode">${[['prep','Exam prep'],['write','Write work']].map(([k,l])=>`<button type="button" role="radio" data-mode="${k}" aria-checked="${MODE===k}">${l}</button>`).join('')}</div>`}
document.addEventListener('click',e=>{const b=e.target.closest('button[data-mode]');if(b)setMode(b.dataset.mode)});
function drawNav(){$('modesw').innerHTML=modeSw();
  const h=cur;const own=ownerOf(h);if(own&&!openG.has(own.sid))openG=new Set([own.sid]);if(openG.size>1)openG=new Set([...openG].slice(-1));
    const pf=LS.get('profile',{})||{};const si=semInfo();$('semtag').innerHTML=`${semName(si.n)}${si.auto?' · auto':''} <a href="#profile">change</a>`;$('me').innerHTML=`<a href="#profile" class="me" ${['profile','dates','circulars'].includes(h)?'aria-current="page"':''}><span class="av">${esc(((pf.name||'Me').trim()[0]||'M').toUpperCase())}</span><span>${esc(pf.name||'Set up your profile')}<small>${esc(pf.reg?'Reg. '+pf.reg:'Profile & settings')}</small></span>${soonEvents().length?`<span class="bdg" title="Dates coming up">${soonEvents().length}</span>`:''}</a>`;const ne=(LS.get('electives',[])||[]).length;$('prog').innerHTML=`<a href="#programme" ${h==='programme'?'aria-current="page"':''}>Curriculum</a><a href="#electives" ${h==='electives'?'aria-current="page"':''}>Electives${ne?' · '+ne:''}</a>`;let o='';
  const grp=s=>{const isOpen=openG.has(s.sid);const [,,sp]=subjProg(s);
    return `<li class="grp${isOpen?' open':''}" style="${scs(s)}"><div class="gh"><a href="#${seq(s)[0][0]}" role="button" aria-expanded="${isOpen}" ${own===s?'data-own="1"':''}><span>${s.abbr}<small>${s.name}</small></span><span class="pc">${sp}%</span></a><button data-tg="${s.sid}" aria-expanded="${isOpen}" aria-label="Show ${s.abbr} sections">›</button></div>`
    +'<ul class="nav lv2">'+seq(s).map(([k,l])=>{const pc=pcOf(s,k);return `<li><a href="#${k}" ${k===h?'aria-current="page"':''}>${l}${pc!==null?` <span class="pc">${pc}%</span>`:''}</a></li>`}).join('')+'</ul></li>'};
  const vis=s=>inMode(s)||s===own,A=curS().filter(vis),B=restS().filter(vis),mo=LS.get('more',false)||(own&&B.includes(own));
  o+=A.map(grp).join('');if(B.length)o+=`<li class="mor${mo?' open':''}"><button type="button" data-more aria-expanded="${!!mo}"><span>${restName()}<small>${mainNx()&&sem1Closed()?'closed · ':''}${B.length} subject${B.length===1?'':'s'}</small></span><i>›</i></button></li>`+(mo?B.map(grp).join(''):'');
  const chosen=(LS.get('electives',[])||[]).filter(c=>RC[c]);if(chosen.length)o+=`<li class="sep">My electives</li>`+chosen.map(c=>`<li><a href="#c-${c}" ${h==='c-'+c?'aria-current="page"':''}><span>${RC[c].title}</span> <span class="pc">${pct(ukeys(RC[c]))[2]}%</span></a></li>`).join('');
  nav.innerHTML=o;LS.set('open',[...openG]);setTimeout(()=>{const a=nav.querySelector('[aria-current=page]');if(!a)return;const sc=$('sscroll');const r=a.getBoundingClientRect(),sr=sc.getBoundingClientRect();if(r.bottom>sr.bottom||r.top<sr.top)sc.scrollTop+=r.top-sr.top-sr.height/3},60);
}
nav.addEventListener('click',e=>{const mb=e.target.closest('button[data-more]');if(mb){LS.set('more',mb.getAttribute('aria-expanded')!=='true');const y=$('sscroll').scrollTop;drawNav();$('sscroll').scrollTop=y;const n=nav.querySelector('button[data-more]');if(n)n.focus({preventScroll:true});return}const ga=e.target.closest('.gh a');if(ga){e.preventDefault();ga.parentNode.querySelector('button[data-tg]').click();return}const t=e.target.closest('button[data-tg]');if(t){e.preventDefault();const id=t.dataset.tg;openG=openG.has(id)?new Set():new Set([id]);LS.set('open',[...openG]);nav.querySelectorAll('.grp').forEach(g=>{const b=g.querySelector('button[data-tg]');const on=b.dataset.tg===id&&openG.has(id);g.classList.toggle('open',on);b.setAttribute('aria-expanded',on);g.querySelector('.gh a').setAttribute('aria-expanded',on)});return}
  const al=e.target.closest('button[data-all]');if(al){openG=al.dataset.all==='1'?new Set(SEM.subjects.map(s=>s.sid)):new Set();LS.set('open',[...openG]);drawNav()}});
function prevNext(){const i=FLOW.findIndex(f=>f.h===cur);if(i<0)return '';const p=FLOW[i-1],n=FLOW[i+1];
  return `<nav class="pn" aria-label="Previous and next">${p?`<a href="#${p.h}"><small>← Previous</small>${p.s.abbr} · ${p.l}</a>`:'<span></span>'}${n?`<a class="nx" href="#${n.h}"><small>Next →</small>${n.s.abbr} · ${n.l}</a>`:''}</nav>`}
let pgK=null,pgN='';function setPg(ks,noun){pgK=ks;pgN=noun;if(!ks){pgp.innerHTML='';return}const [d,n,p]=pctAny(ks);pgp.innerHTML=`<i><b style="width:${p}%"></b></i>${d} of ${n} ${noun} done`}
function setDl(href,name,label){if(!href){bar.style.display='none';return}bar.style.display='';dl.href=href;dl.dataset.f=name;dl.setAttribute('download',name);dl.textContent=label}
function wrapTables(){view.querySelectorAll('.doc table').forEach(t=>{if(t.parentNode.classList.contains('tbl'))return;const w=document.createElement('div');w.className='tbl';t.parentNode.insertBefore(w,t);w.appendChild(t)})}
const COLS=['CAT-I','CAT-II','Assignment I','Assignment II','Assignment III'];
function subjCard(s){const t=tkeys(s),q=qkeys(s),[,,pp]=pct([...t,...q]),[td,tn]=pct(t),[qd,qn]=pct(q);
    return `<div class="sc" style="${scs(s)}"><div class="sct"><a href="#${seq(s)[0][0]}"><b>${s.abbr}</b><small>${s.name}</small></a><span class="scp">${pp}%</span></div>
    <div class="track"><i style="width:${pp}%"></i></div>
    <div class="scs"><span>${s.kind==='lab'?'Experiments':'Topics'} <b>${td}/${tn}</b></span>${qn?`<span>Questions <b>${qd}/${qn}</b></span>`:''}</div>
    <div class="scl">${seq(s).filter(([k],i)=>i<6||/-(cat|asg)$/.test(k)).map(([k,l])=>`<a href="#${k}">${l.replace(/^(Unit [0-9]).*/,'$1').replace(/^CAT questions$/,'CAT').replace(/^Assignment questions$/,'Assignments').replace(/^Assignment /,'Asg ')}</a>`).join('')}</div></div>`}
function home(){setPg(null);
  crumb.textContent=SEM.name+' › Overview';setDl('pdf/All_Papers.pdf','ME_CSE_Sem1_All.pdf','Download everything (PDF)');
  const allT=curS().flatMap(tkeys),allQ=curS().flatMap(qkeys);const [d,n,p]=pct([...allT,...allQ]);
  const th=curS().filter(s=>s.kind==='theory'),labs=curS().filter(s=>s.kind==='lab');
  const last=LS.get('last',null),lf=last&&FLOW.find(f=>f.h===last);let h=`<div class="hero"><div class="ring" style="--p:${p}" role="img" aria-label="${p}% done"><b>${p}%</b></div><div class="hx"><h2>${p===0?'Let’s start Semester I':p===100?'Semester I complete 🎉':'Semester I in progress'}</h2><p>${d} of ${n} checklist items ticked</p><div class="chips"><span>Topics ${pct(allT)[2]}%</span><span>Questions ${pct(allQ)[2]}%</span></div>${lf?`<a class="cont" href="#${lf.h}">Continue: ${lf.s.abbr} · ${lf.l} →</a>`:`<a class="cont" href="#${FLOW[0].h}">Start with ${FLOW[0].s.abbr} syllabus →</a>`}</div></div>`;
  const sc=s=>{const t=tkeys(s),q=qkeys(s),[,,pp]=pct([...t,...q]),[td,tn]=pct(t),[qd,qn]=pct(q);
    return `<div class="sc" style="${scs(s)}"><div class="sct"><a href="#${seq(s)[0][0]}"><b>${s.abbr}</b><small>${s.name}</small></a><span class="scp">${pp}%</span></div>
    <div class="track"><i style="width:${pp}%"></i></div>
    <div class="scs"><span>${s.kind==='lab'?'Experiments':'Topics'} <b>${td}/${tn}</b></span>${qn?`<span>Questions <b>${qd}/${qn}</b></span>`:''}</div>
    <div class="scl">${seq(s).slice(0,6).map(([k,l])=>`<a href="#${k}">${l.replace(/^(Unit [0-9]).*/,'$1')}</a>`).join('')}</div></div>`};
  h+=`<h3 class="sub">Subjects</h3><div class="sgrid">${th.map(sc).join('')}</div><h3 class="sub">Labs</h3><div class="sgrid">${labs.map(sc).join('')}</div>`;
  view.innerHTML=h;
}
/* tested programs of the lab manuals, ready to run */
const PZ={aoslab:'AOS_Lab_Programs.zip',wplab:'WP_Lab_Programs.zip'};
function syllabus(s){
  crumb.textContent=`${semOf(s)} › ${s.name} › Syllabus`;setDl(null);
  view.innerHTML=`<article class="doc" style="${scs(s)}">${D.syl[s.sid]}</article>`+prevNext();setPg(null);
  addVerifiedRefs(s,false);wrapTables();
  const lab=s.kind==='lab',A=(f,l)=>`<a class="dlx" href="pdf/${f}" download="${f}" data-f="${f}">⬇ ${l}</a>`;
  const box=document.createElement('div');box.className='dlbox';box.innerHTML='<b>Download (PDF)</b><div>'+A(s.sylpdf,'Syllabus only')+A(s.notespdf,lab?'Syllabus + lab manual':'Syllabus + full notes')+(PZ[s.sid]?A(PZ[s.sid],'All programs (ZIP)'):'')+(lab||!hasQ(s)?'':A(s.abbr+'_Question_Bank.pdf','Questions with answers'))+'</div>';
  view.querySelector('.doc h2').after(box);
  if(!lab)[...view.querySelectorAll('.doc h3.unit')].filter(h=>/^Unit [0-9]/.test(h.textContent.trim())).forEach((h,i)=>{const p=document.createElement('p');p.className='dlu';p.innerHTML=`<a class="dlx" href="#${s.sid}-u${i+1}">Open notes</a>`+A(s.abbr+'_Unit_'+(i+1)+'_Notes.pdf','Unit '+(i+1)+' notes');h.after(p)});
}
function notes(s){const lab=s.kind==='lab';
  crumb.textContent=`${semOf(s)} › ${s.name} › ${lab?'Lab manual':'Notes'}`;setDl('pdf/'+s.notespdf,s.notespdf,'Download '+s.abbr+(lab?' manual':' notes')+' (PDF)');
  const toc=s.units.map((u,ui)=>`<li><a href="#${s.sid}-notes" data-go="n-${ui}-0">${lab?'':'Unit '+(ui+1)+': '}${esc(u.title)}</a> <small>${u.n} ${lab?'experiments':'topics'}</small></li>`).join('');
  view.innerHTML=`<article class="doc" style="${scs(s)}">${D.notes[s.sid]}</article>`+prevNext();setPg(tkeys(s),lab?'experiments':'topics');
  const doc=view.querySelector('.doc'),pp=doc.querySelector('.paper');if(pp&&!lab&&s.units.length>1){const n=document.createElement('nav');n.className='ntoc';n.innerHTML='<ol>'+toc+'</ol>';pp.after(n)}
  if(PZ[s.sid]&&pp){const z=document.createElement('p');z.innerHTML=`<a class="dlx" href="pdf/${PZ[s.sid]}" download="${PZ[s.sid]}" data-f="${PZ[s.sid]}">⬇ All programs (ZIP)</a>`;pp.after(z)}
  addVerifiedRefs(s,true);view.querySelectorAll('input.tk').forEach(c=>{const k='t:'+c.dataset.k;c.dataset.k=k;c.checked=store.get(k);c.closest('.topic').classList.toggle('done',c.checked)});
  wrapTables();addVideos(view);
}
function checklist(s){if((MODE==='prep'||!hasQ(s))&&s.kind==='theory')return prepList(s);setPg(null);
  crumb.textContent=`${semOf(s)} › ${s.name} › Checklist`;setDl(null);
  let h=`<article class="doc cl"><h2>${s.name} - checklist</h2>${meter(s.kind==='lab'?'Experiments done':'Topics revised',tkeys(s))}${s.papers.length?meter('Questions written',wpapers(s).flatMap(pkeys)):''}`;
  s.units.forEach((u,ui)=>{h+=`<h3>${s.kind==='lab'?'':'Unit '+(ui+1)+': '}${u.title}</h3>`+u.names.map((n,ti)=>`<label><input type="checkbox" data-k="t:${s.sid}:${ui}:${ti}">${n}</label>`).join('')});
  if(s.papers.length){h+='<h3>Papers - tick each question you have written or revised</h3>';
    wpapers(s).forEach(p=>{h+=`<p style="margin:10px 0 0"><b>${p.label}</b> · ${pct(pkeys(p))[2]}% · <a href="#${p.pid}">open paper</a></p><div class="pp">`+p.qs.map(q=>`<label><input type="checkbox" data-k="q:${p.pid}:${q}">${q.replace(/^A\d |^A-I+ /,'')}</label>`).join('')+'</div>'})}
  h+=`<p><button class="reset" id="reset">Clear ticks for ${s.abbr}</button></p></article>`+prevNext();
  view.innerHTML=h;view.querySelectorAll('input[data-k]').forEach(c=>c.checked=store.get(c.dataset.k));
  $('reset').onclick=e=>{const b=e.currentTarget;if(b.dataset.c){[...tkeys(s),...qkeys(s)].forEach(k=>store.set(k,false));route()}else{b.dataset.c='1';b.textContent='Click again to clear all '+s.abbr+' ticks'}};
}
const PCACHE={};
function pdoc(pid){let doc=PCACHE[pid];if(!doc){doc=document.createElement('div');doc.innerHTML=D.papers[pid];PCACHE[pid]=doc}return doc}
function qblock(pid,q){const doc=pdoc(pid),h=[...doc.querySelectorAll('h3[data-q]')].find(x=>x.dataset.q===q);if(!h)return '';let o='',n=h.nextElementSibling;while(n&&!/^H[23]$/.test(n.tagName)&&!n.classList.contains('part')&&!n.classList.contains('pb')){o+=n.outerHTML;n=n.nextElementSibling}return o}
/* all CAT questions, or all assignment questions, of a subject, grouped by marks.
   Assignment papers have no printed marks: a question that a CAT or the exam also asked gets that mark (the highest one),
   the others are estimated from their size, 12 unless they are in this list of 6-mark size questions */
const AM6=new Set(['cnm-a-iii:A-III Q3','dsa-a-i:A-I Q3','dsa-a-iii:A-III Q2','iot-a-i:A-I Q3','iot-a-iii:A-III Q3','pca-a-iii:A-III Q2','oose-a-iii:A-III Q4','or-a-i:A1 Q1','or-a-i:A1 Q3','or-a-i:A1 Q6','or-a-iii:A3 Q1','or-a-iii:A3 Q2','or-a-iii:A3 Q4','or-a-iii:A3 Q6','or-a-iii:A3 Q7']);
function qMark(x,k){const m=x.it.src[x.i].m;if(m)return {m};const o=Math.max(0,...x.it.src.map(y=>y.m||0));return o?{m:o}:{m:AM6.has(k.slice(2))?6:12,est:1}}
function qsPage(s,t){const ps=qps(s,t),M=kit(s),show=LS.get('qans',false),R=[];if(!ps.some(p=>p.pid===qsPick))qsPick='';crumb.textContent=`${semOf(s)} › ${s.name} › ${QT[t][1]}`;setDl(null);
  ps.forEach(p=>pdoc(p.pid).querySelectorAll('h3[data-q]').forEach(e=>{const q=e.dataset.q,k=`q:${p.pid}:${q}`,x=M[k];if(x)R.push({p,q,x,...qMark(x,k)})}));
  const ms=[2,6,12].filter(m=>R.some(r=>r.m===m));if(!ms.includes(+qsMark))qsMark='';
  let h=`<article class="doc w3 un" style="${scs(s)}"><h2>${esc(s.name)}</h2><nav class="uv" aria-label="Questions">${qtabs(s).map(x=>`<a href="#${s.sid}-${x}" ${x===t?'aria-current="page"':''}>${QT[x][0]} <small>${qsItems(s,x).length}</small></a>`).join('')}</nav>
  <div class="qtools"><div class="seg" role="group" aria-label="Filter by marks">${['',...ms].map(m=>`<button type="button" data-qm="${m}" aria-pressed="${String(m)===String(qsMark)}">${m?m+' marks':'All'}</button>`).join('')}</div>
  <select class="j" id="qpap" aria-label="Choose the paper"><option value="">${t==='cat'?'All CATs':'All assignments'}</option>${ps.map(p=>`<option value="${p.pid}" ${p.pid===qsPick?'selected':''}>${p.label}</option>`).join('')}</select><label class="stl"><input type="checkbox" id="qans" ${show?'checked':''}> Show all answers</label></div>${R.some(r=>r.est)?'<p class="small">Assignment papers have no printed marks. The marks here are from the same question in a CAT or an exam. "About" means estimated from the size of the question.</p>':''}`;
  ms.forEach(m=>{h+=`<section class="mg" data-mk="${m}"><h3 class="mh">${m} marks <small class="cnt"></small></h3>`+R.filter(r=>r.m===m).map(({p,q,x,est})=>{const me=x.it.src[x.i],oth=x.it.src.filter((_,i)=>i!==x.i),dn=done(x.it);
      return `<div class="qa${dn?' done':''}" data-pp="${p.pid}" data-tq="${x.it.u}-${x.it.ti}"><input type="checkbox" data-ks="${x.ks.join('|')}" ${dn?'checked':''} aria-label="Mark as learnt"><details ${show?'open':''}><summary><span class="qt">${esc(me.t)}</span><span class="qm"><i><b>${esc(p.label)}</b> ${esc(q.replace(/^(A-I+|A[0-9]) /,''))}</i>${est?`<i>About ${m} marks</i>`:''}<i>Unit ${x.it.u+1}</i>${oth.map(o=>`<i class="lk">Also in ${esc(o.l)}${o.m&&!me.m?` <b>${o.m}m</b>`:''}</i>`).join('')}</span></summary><div class="ans">${qblock(p.pid,q)}</div></details></div>`}).join('')+'</section>'});
  h+=`<p class="qpdf">${ps.map(p=>`<a class="dlx" href="pdf/${p.pdf}" download="${p.pdf}" data-f="${p.pdf}">⬇ ${p.label} PDF</a>`).join(' ')}</p>`;
  view.innerHTML=h+'</article>'+prevNext();dropRep();setPg({items:qsItems(s,t)},'questions');wrapTables();addVideos(view);
  const flt=()=>view.querySelectorAll('.mg').forEach(g=>{let n=0,d=0;g.querySelectorAll('.qa').forEach(q=>{q.hidden=!!qsPick&&q.dataset.pp!==qsPick;if(!q.hidden){n++;d+=q.classList.contains('done')?1:0}});g.hidden=!n||(!!qsMark&&g.dataset.mk!==String(qsMark));g.querySelector('.cnt').textContent=d+'/'+n});
  flt();view.querySelectorAll('[data-qm]').forEach(b=>b.onclick=()=>{qsMark=b.dataset.qm;view.querySelectorAll('[data-qm]').forEach(x=>x.setAttribute('aria-pressed',x===b));flt()});
  $('qpap').onchange=e=>{qsPick=e.target.value;flt()};
  $('qans').onchange=e=>{LS.set('qans',e.target.checked);view.querySelectorAll('.mg .qa details').forEach(d=>d.open=e.target.checked)};
}
let qsMark='';
let qsPick='';
const dropRep=()=>view.querySelectorAll('.ans div').forEach(x=>{const s=x.textContent.split(/\\s+/).join(' ');if(s.length<260&&s.includes('repeated here so this paper is complete'))x.remove()});
/* the tutor and voice of the whole app. v: which recorded voice, p: a little deeper and slower, cv: the voice inside Claude */
const TUTORS=[{id:'anna',n:'Anna',d:'Young techie, lively voice',g:'m',v:0,p:1,cv:'buttery',as:'a warm young tutor, like an elder brother'},{id:'akka',n:'Akka',d:'Young techie, warm voice',g:'f',v:1,p:1,cv:'airy',as:'a warm young woman tutor, like an elder sister'},{id:'sir',n:'Sir',d:'Professor, deep calm voice',g:'m',v:0,p:.91,cv:'rounded',as:'a calm and kind senior professor'},{id:'madam',n:'Madam',d:'Professor, soft steady voice',g:'f',v:1,p:.92,cv:'glassy',as:'a calm and kind senior woman professor'}];
const TFACE=__TFACES__;const tutorOf=()=>TUTORS.find(t=>t.id===LS.get('tutor','anna'))||TUTORS[0];
const tutorBox=()=>`<div class="tus" role="radiogroup" aria-label="Tutor and voice">${TUTORS.map(t=>`<button type="button" role="radio" aria-checked="${t.id===tutorOf().id}" data-tut="${t.id}"><img src="${TFACE[t.id]}" alt=""><b>${t.n}</b><small>${t.d}</small></button>`).join('')}</div>`;
const mkT=x=>x.m?x.m+' marks':'';
const qaRow=(it,open)=>{const other=it.x?[]:it.src.filter(x=>x.t!==it.t);return `<div class="qa${done(it)?' done':''}" data-ms="${it.x?it.m:it.ms.join(' ')}"><input type="checkbox" data-ks="${it.ks.join('|')}" ${done(it)?'checked':''} aria-label="Mark as learnt"><details ${open?'open':''}><summary><span class="qt">${esc(it.t)}</span><span class="qm">${it.x?`<i class="lk">${it.m} marks · extra practice</i>`:it.src.map(x=>`<i>${esc(x.l)}${x.m?` <b>${x.m}m</b>`:''}</i>`).join('')}</span></summary>${other.length?`<div class="oth"><b>Also asked as</b><ul>${other.map(x=>`<li>${esc(x.t)} <small>${esc(x.l)}${x.m?', '+x.m+' marks':''}</small></li>`).join('')}</ul></div>`:''}<div class="ans">${it.h||qblock(it.pid,it.q)}</div></details></div>`};
function unitPage(s,ui,qv){if(!hasQ(s))qv=false;const u=s.units[ui],items=BK(s).filter(x=>x.u===ui),base=s.sid+'-u'+(ui+1);
  crumb.textContent=`${semOf(s)} › ${s.name} › Unit ${ui+1}`;
  const head=`<h2>Unit ${ui+1}: ${esc(u.title)}</h2>${hasQ(s)?`<nav class="uv" aria-label="View"><a href="#${base}" ${qv?'':'aria-current="page"'}>Notes</a><a href="#${base}q" ${qv?'aria-current="page"':''}>Questions <small>${items.length}</small></a></nav>`:''}`;
  const asked=ti=>((u.links||[])[ti]||[]).length;
  if(!qv){const nf=s.abbr+'_Unit_'+(ui+1)+'_Notes.pdf';setDl('pdf/'+nf,nf,'Download Unit '+(ui+1)+' notes (PDF)');
    view.innerHTML=`<article class="doc w3 un" style="${scs(s)}">${D.notes[s.sid]}</article>`;addVerifiedRefs(s,true);
    const doc=view.querySelector('.doc'),hs=[...doc.querySelectorAll('h3.unit')],keep=document.createElement('div');let n=hs[ui].nextElementSibling;while(n&&n!==hs[ui+1]){const x=n.nextElementSibling;keep.appendChild(n);n=x}
    doc.innerHTML=head+`<nav class="ntoc"><ol>${u.names.map((nm,ti)=>`<li><a href="#${base}" data-go="n-${ui}-${ti}">${esc(nm)}</a>${asked(ti)>1?` <small>asked ${asked(ti)} times</small>`:''}</li>`).join('')}</ol></nav>`;
    while(keep.firstChild)doc.appendChild(keep.firstChild);
    const syl=doc.querySelector('p.syl');if(syl){const dt=document.createElement('details');dt.className='sylx';dt.innerHTML='<summary>Official syllabus for this unit</summary>';syl.before(dt);dt.appendChild(syl)}
    doc.querySelectorAll('.topic').forEach((t,ti)=>{const c=t.querySelector('input.tk'),k='t:'+c.dataset.k;c.dataset.k=k;c.checked=store.get(k);t.classList.toggle('done',c.checked);const pr=t.querySelector('.prac');if(pr)pr.remove();
      const L=(u.links||[])[ti]||[];if(L.length){const nq=items.filter(x=>x.ti===ti).length;const p=document.createElement('p');p.className='askd';p.innerHTML=`<b>Asked in:</b> ${L.map(([pid,q])=>{const P=s.papers.find(x=>x.pid===pid);return `<span>${esc(exl(P.label))} ${esc(q.replace(/^(A-I+|A[0-9]) /,''))}</span>`}).join('')} <a href="#${base}q" data-go="tq-${ui}-${ti}">See questions and answers →</a>`;t.appendChild(p)}});
    view.insertAdjacentHTML('beforeend',prevNext());setPg(utk(s,ui),'topics');wrapTables();addVideos(view);return}
  const st=LS.get('selftest',false),ex=EXQ(s).filter(x=>x.u===ui),hasA=items.some(x=>x.ms.includes(0));setDl('pdf/'+s.abbr+'_Question_Bank.pdf',s.abbr+'_Question_Bank.pdf','Download '+s.abbr+' questions (PDF)');
  let h=`<article class="doc w3 un" style="${scs(s)}">${head}<div class="paper">From CATs, assignments${eses(s).length?' and the '+eses(s).map(e=>exl(e.label).replace(' exam','')).reverse().join(' and ')+' exam'+(eses(s).length>1?'s':''):''}. Similar questions are grouped under one topic.</div>
  <div class="qtools"><div class="seg" role="group" aria-label="Filter by marks">${[['','All'],['2','2 marks'],['6','6 marks'],['12','12 marks'],...(hasA?[['0','Assignment']]:[])].map(([m,l])=>`<button type="button" data-mf="${m}" aria-pressed="${m===''}">${l}</button>`).join('')}</div><label class="stl"><input type="checkbox" id="selft" ${st?'checked':''}> Hide answers (self-test)</label></div>`;
  u.names.forEach((nm,ti)=>{const g=items.filter(x=>x.ti===ti);const al=((s.also||[])[ui]||[])[ti]||[];const alt=al.map(([a,b])=>`<a href="#${s.sid}-u${a+1}q" data-go="tq-${a}-${b}">${esc(s.units[a].names[b])}</a>`).join(', ');
    h+=`<section class="mg" id="tq-${ui}-${ti}"><h3 class="mh">${esc(nm)} <small class="cnt">${g.length?g.filter(done).length+'/'+g.length:''}</small> <a class="small" href="#${base}" data-go="n-${ui}-${ti}">notes</a></h3>${g.map(it=>qaRow(it,!st)).join('')}${alt?`<p class="small alt">Also part of a question under: ${alt}</p>`:g.length?'':'<p class="small alt">Not asked yet in the papers we have.</p>'}</section>`});
  if(ex.length)h+=`<details class="exq"><summary>Extra practice, not from your papers (${ex.length})</summary>${ex.map(it=>qaRow(it,false)).join('')}</details>`;
  view.innerHTML=h+'</article>'+prevNext();dropRep();setPg({items},'questions');wrapTables();addVideos(view);
  view.querySelectorAll('[data-mf]').forEach(b=>b.onclick=()=>{const m=b.dataset.mf;view.querySelectorAll('[data-mf]').forEach(x=>x.setAttribute('aria-pressed',x===b));view.querySelectorAll('.mg').forEach(g=>{let k=0;g.querySelectorAll('.qa').forEach(q=>{const on=!m||q.dataset.ms.split(' ').includes(m);q.hidden=!on;k+=on});g.hidden=!!m&&!k})});
  $('selft').onchange=e=>{LS.set('selftest',e.target.checked);view.querySelectorAll('.mg .qa details').forEach(d=>d.open=!e.target.checked)};
}
function prepList(s){crumb.textContent=`${semOf(s)} › ${s.name} › Checklist`;setDl('pdf/'+s.notespdf,s.notespdf,'Download '+s.abbr+' syllabus + notes (PDF)');const all=BK(s),hq=all.length>0;hq?setPg({items:all},'questions'):setPg(tkeys(s),'topics');
  let h=`<article class="doc cl"><h2>${s.name} - checklist</h2>${meter('Topics revised',tkeys(s))}${hq?`<div class="meter">Questions learnt: ${bpct(all)[0]}/${all.length} (${bpct(all)[2]}%)<div class="track"><i style="width:${bpct(all)[2]}%"></i></div></div>`:''}`;
  h+='<div class="tbl"><table class="prept"><thead><tr><th>Unit</th><th>Topics</th>'+(hq?'<th>Questions</th>':'')+'</tr></thead><tbody>'+s.units.map((u,ui)=>{const [a,b]=pct(utk(s,ui)),[c,e]=bpct(all.filter(x=>x.u===ui));return `<tr><td><a href="#${s.sid}-u${ui+1}">Unit ${ui+1}</a><br><small>${esc(u.title)}</small></td><td>${a}/${b}</td>${hq?`<td>${c}/${e}</td>`:''}</tr>`}).join('')+'</tbody></table></div>';
  s.units.forEach((u,ui)=>{h+=`<h3>Unit ${ui+1}: ${esc(u.title)}</h3>`;u.names.forEach((n,ti)=>{h+=`<label class="tpc"><input type="checkbox" data-k="t:${s.sid}:${ui}:${ti}">${esc(n)}</label>`+all.filter(x=>x.u===ui&&x.ti===ti).map(it=>`<label class="sq"><input type="checkbox" data-ks="${it.ks.join('|')}" ${done(it)?'checked':''}><span>${esc(it.t)} <small class="small">${esc(it.src.map(x=>x.l).join(' · '))}</small></span></label>`).join('')})});
  h+='</article>'+prevNext();view.innerHTML=h;view.querySelectorAll('input[data-k]').forEach(c=>c.checked=store.get(c.dataset.k));wrapTables()}
function paper(s,p){
  crumb.textContent=`${semOf(s)} › ${s.name} › ${p.label}`;setDl('pdf/'+p.pdf,p.pdf,'Download '+s.abbr+' '+p.label+' (PDF)');
  view.innerHTML=`<article class="doc" style="${scs(s)}">${D.papers[p.pid]}</article>`+prevNext();setPg(pkeys(p),'questions');
  view.querySelectorAll('.doc h3[data-q]').forEach(h=>{const k='q:'+p.pid+':'+h.dataset.q;const c=document.createElement('input');c.type='checkbox';c.dataset.k=k;c.setAttribute('aria-label','Mark answered');c.checked=store.get(k);h.prepend(c)});
  wrapTables();addVideos(view);
}

/* ---------- programme (R2025, from the VMKVEC M.E. CSE curriculum) ---------- */
const PROG=[
 ['Foundation courses','5',[['45125B01','Operations Research','FC-BS','2 1 0 3'],['45125H01','Research Methodology and IPR','FC-HS','2 0 0 2']]],
 ['Professional core','32',[['45125C01','Object Oriented Software Engineering','CC-C','3 0 0 3'],['45125C02','Computer Networks and Management','CC-C','3 0 0 3'],['45125C03','Data Structures and Algorithms','CC-C','3 0 0 3'],['45125C04','Parallel Computing Architecture','CC-C','3 0 0 3'],['45125C05','Database Technology','CC-C','3 0 0 3'],['45125C06','Advanced Operating System','CC-C','3 0 0 3'],['45125C07','Compiler Optimization Techniques','CC-C','3 0 0 3'],['45125C08','Web Programming and Design','CC-C','3 0 0 3'],['45125C09','IoT Architecture','CC-C','3 0 0 3'],['45125C10','Managing Big Data','CC-C','3 0 0 3'],['45125C81','Algorithmic Design and Data Structures Lab','CC-C','0 0 4 2'],['45125C82','Network Protocols Lab','CC-C','0 0 4 2'],['45125C83','Advanced Operating Systems Lab','CC-C','0 0 4 2'],['45125C84','Web Programming Lab','CC-C','0 0 4 2']]],
 ['Employability enhancement','19',[['45125RP1','Project Work Phase I','EEC','0 0 12 6'],['45125RP2','Project Work Phase II','EEC','0 0 24 12'],['45125D81','Research Presentation Skills','EEC','0 0 2 1']]],
 ['Mandatory (not counted in CGPA)','-',[['44125Z81','English for Research Paper Writing','MC','0 0 2 1'],['44125Z82','Personality Development Through Life Enlighten Skills','MC','0 0 2 1']]]];
const PE=['Ad-Hoc Networks','Advanced Artificial Intelligence','Advanced Databases','Agent Based Intelligent Systems','Bio Informatics','Advanced Cloud Computing','Cognitive Computing','Component Based Technology','Data Warehousing and Data Mining','Digital Imaging','Distributed System and Management','Embedded Systems','Expert Systems','Grid Computing','Information Security','Mobile Application Design and Development','Wireless Communications and Mobile Computing','Multimedia Systems','Network Security','Predictive Analysis','Performance Evaluation of Computer Systems and Networks','Principles of Cyber Security','Project Management in Software Development','Prompt Engineering','Quantum Computing','Soft Computing','Software Architecture','Software Quality Assurance','Theory of Computation and Automata','Virtual Reality and Augmented Reality','Visualization Techniques','XML and Web Services'].map((n,i)=>['45125P'+String(i+1).padStart(2,'0'),n]);
const OE=[['43425O01','Biomedical Product Design and Development','BME'],['41025O01','Agro-Food Systems','BTE'],['48125O01','Waste to Energy','BTE'],['40925O01','Environmental Impact Assessment','Civil'],['44725O01','Solar and Energy Storage Systems','EEE'],['43325O01','Bio MEMS','ECE'],['41125O01','Industrial Safety','Mech-ISE'],['40225O01','Metal Additive Manufacturing','Mech-MFE']];


/* ---------- landing + profile ---------- */
const EXAMS=[['cat1','CAT-I'],['cat2','CAT-II'],['sem','Semester exam']];
function upNext(n){const last=LS.get('last',null),l0=last&&ownerOf(last),ls=l0&&!!l0.nx===mainNx()?l0:null;const order=ls?[ls,...curS().filter(x=>x!==ls)]:curS();const out=[];
  for(const s of order){s.units.forEach((u,ui)=>u.names.forEach((nm,ti)=>{const k=`t:${s.sid}:${ui}:${ti}`;if(!store.get(k))out.push({k,t:nm,w:`${s.abbr} · ${s.kind==='lab'?'Lab':'Unit '+(ui+1)}`,h:s.kind==='lab'?s.sid+'-notes':s.sid+'-u'+(ui+1),g:`n-${ui}-${ti}`})}));
    s.papers.forEach(p=>p.qs.forEach(q=>{const k=`q:${p.pid}:${q}`;if(!store.get(k))out.push({k,t:`${p.label} - ${q}`,w:`${s.abbr} · question`,h:p.pid})}));if(out.length>=n)break}
  return out.slice(0,n)}
function landing(){setPg(null);setDl(null);crumb.textContent='Home';
  const pf=LS.get('profile',{})||{};const hr=new Date().getHours();const g=hr<12?'Good morning':hr<17?'Good afternoon':'Good evening';
  const allK=[...curS().flatMap(tkeys),...curS().flatMap(qkeys)];const [d,n,p]=pct(allK);
  const last=LS.get('last',null),lf=last&&FLOW.find(f=>f.h===last&&!!f.s.nx===mainNx());
  const today=new Date();today.setHours(0,0,0,0);
  const cd=upcoming().slice(0,4).map(e=>({l:e.title,days:daysTo(e.date),v:e.date}));const si=semInfo();
  let h=`<div class="hero"><div class="ring" style="--p:${p}" role="img" aria-label="${p}% done"><b>${p}%</b></div><div class="hx"><h2>${g}${pf.name?', '+esc(pf.name.split(' ')[0]):''}</h2><p>M.E. CSE${pf.stream?' ('+esc(pf.stream)+')':''} · ${semName(si.n)}${pf.batch?' · Batch '+esc(pf.batch):''} · VMKVEC</p><div class="chips"><span>${d} of ${n} done</span>${cd[0]?`<span>${cd[0].l} in ${cd[0].days} day${cd[0].days===1?'':'s'}</span>`:''}</div>${lf?`<a class="cont" href="#${lf.h}">Continue: ${lf.s.abbr} · ${lf.l} →</a>`:`<a class="cont" href="#${FLOW[0].h}">Start with ${FLOW[0].s.abbr} syllabus →</a>`}</div></div>`;
  h+=alertBanner();if(!pf.name)h+=`<a class="elx" href="#profile" style="display:block;text-decoration:none;color:inherit;margin:0 0 14px"><h3>Set up your profile</h3><p>Name, register number and batch.</p></a>`;
  h+='<div class="lgrid"><section class="lbox"><h3>Up next</h3>';
  const un=upNext(6);h+=un.length?'<div class="cl">'+un.map(x=>`<label><input type="checkbox" data-k="${x.k}"><span>${esc(x.t)}<small class="small" style="display:block"><a href="#${x.h}"${x.g?` data-go="${x.g}"`:''}>${esc(x.w)}</a></small></span></label>`).join('')+'</div>':'<p>Everything is ticked - well done!</p>';
  h+='</section><section class="lbox"><h3>Coming up <a class="small" href="#dates" style="float:right;font-weight:600">All dates →</a></h3>';
  h+=cd.length?'<ul class="cdl">'+cd.map(c=>`<li><b>${c.days===0?'Today':c.days}</b><span>${c.days===0?'':'day'+(c.days===1?'':'s')+' to '}${c.l}<small>${new Date(c.v+'T00:00:00').toLocaleDateString('en-IN',{weekday:'short',day:'numeric',month:'short',year:'numeric'})}</small></span></li>`).join('')+'</ul>':'<p class="small">No upcoming dates. <a href="#dates">Add one</a> or <a href="#circulars">read a circular</a>.</p>';
  h+=`<div class="bar2" style="margin:12px 0 0"><a class="ghostb" href="#dates">＋ Add a date</a><a class="ghostb" href="#circulars">📄 Read a circular</a></div></section></div>`;
  const cs=curS().filter(inMode),rs=restS().filter(inMode),th=cs.filter(x=>x.kind==='theory'),labs=cs.filter(x=>x.kind==='lab');const ch=(LS.get('electives',[])||[]).filter(c=>RC[c]);
  h+=`<div class="hsub"><h3 class="sub">${si.n>1?'Subjects after Semester I':semName(si.n)+' subjects'}</h3>${si.n>1?'':'<span class="hbt"><button type="button" class="ghostb" data-sem1="close">Close Semester I</button><a class="ghostb" href="pdf/All_Papers.pdf" download>⬇ All papers (PDF)</a></span>'}</div>${th.length?`<div class="sgrid">${th.map(subjCard).join('')}</div>`:'<p class="small">Question papers of these subjects are not here yet. The notes are under Exam prep.</p>'}<h3 class="sub">Labs</h3><div class="sgrid">${labs.map(subjCard).join('')}</div>`;
  if(rs.length)h+=`<div class="hsub"><h3 class="sub" id="later">${restName()}${mainNx()&&sem1Closed()?' <span class="badge on">closed</span>':''}</h3>${mainNx()?`<span class="hbt"><button type="button" class="ghostb" data-sem1="open">Reopen</button><a class="ghostb" href="pdf/All_Papers.pdf" download>⬇ All papers (PDF)</a></span>`:''}</div>${mainNx()||MODE==='write'?'':'<p class="small" style="margin:-4px 0 8px">Notes are ready. Question papers can be added when you get them.</p>'}<div class="lrs">${rs.map(s=>`<a href="#${seq(s)[0][0]}"><span><b>${s.abbr}</b><small>${s.name}</small></span><i>${subjProg(s)[2]}%</i></a>`).join('')}</div>`;
  h+=ch.length?`<h3 class="sub">My electives</h3><div class="sgrid">${ch.map(c=>{const [d2,n2,p2]=pct(ukeys(RC[c]));return `<div class="sc"><div class="sct"><a href="#c-${c}"><b>${esc(RC[c].title)}</b><small>${c} · elective</small></a><span class="scp">${p2}%</span></div><div class="track"><i style="width:${p2}%"></i></div><div class="scs"><span>Units <b>${d2}/${n2}</b></span></div><div class="scl"><a href="#c-${c}">Syllabus</a></div></div>`}).join('')}</div>`:`<p class="small" style="margin-top:14px">Electives: <a href="#electives">choose yours</a> to see them here.</p>`;
  view.innerHTML=h;view.querySelectorAll('input[data-k]').forEach(c=>c.onchange=()=>setTimeout(landing,250))}
/* ---------- profile ---------- */
const hubTabs=cur=>`<nav class="tabs" aria-label="Profile sections">${[['profile','Profile & settings'],['dates','Dates & alerts'],['circulars','Circulars']].map(([k,l])=>`<a href="#${k}" ${k===cur?'aria-current="page"':''}>${l}${k==='dates'&&soonEvents().length?` <span class="bdg">${soonEvents().length}</span>`:''}</a>`).join('')}</nav>`;
function profile(){setPg(null);setDl(null);crumb.textContent='Profile & settings';const pf=LS.get('profile',{})||{};const v=k=>esc(pf[k]||'');
  const th=document.documentElement.dataset.theme||LS.get('theme','auto')||'auto';const ai=aiCfg();
  view.innerHTML=hubTabs('profile')+`<article class="doc"><h2>Profile &amp; settings</h2>
  <h3 class="cat">About you</h3><p class="inst"><b>M.E. Computer Science and Engineering</b><br>VMKVEC - Vinayaka Mission's Kirupananda Variyar Engineering College, Salem</p>
  <form id="pf" class="pform">
  <label>Full name<input name="name" value="${v('name')}" autocomplete="name"></label>
  <label>Register number<input name="reg" value="${v('reg')}"></label>
  <label>Programme stream<select name="stream">${['','Full time','Working professionals'].map(o=>`<option ${pf.stream===o?'selected':''} value="${o}">${o||'-'}</option>`).join('')}</select></label>
  <label>Batch (year of admission)<input name="batch" value="${v('batch')}" inputmode="numeric" placeholder="2026"></label>
  <label>Current semester<select name="semsel">${[['1','Semester I'],['2','Semester II'],['3','Semester III'],['4','Semester IV']].map(([k,l])=>`<option value="${k}" ${String(semInfo().n)===k?'selected':''}>${l}</option>`).join('')}</select><small class="small" style="font-weight:400">Semester I is the default. Your choice here stays until you change it.</small></label>
  <label>Email<input name="email" type="email" value="${v('email')}" autocomplete="email"></label>
  <label>Faculty advisor<input name="advisor" value="${v('advisor')}"></label>
  <div class="frow"><button class="cont" type="submit">Save profile</button><span id="pfm" class="small"></span></div></form>
  <h3 class="cat">Tutor and voice</h3><p class="small">Semora teaches with the face and voice you choose here, everywhere: stories, revision, answers and live talk, on all your devices. Tap one to hear the voice.</p>${tutorBox()}
  <h3 class="cat">Study mode</h3><p class="small">Exam prep shows notes and questions unit by unit, all CAT and assignment questions, and a checklist. Write work shows CAT papers, assignments and lab records. You can also switch at the top of every page. This choice stays on this device only.</p>${modeSw()}<h3 class="cat">Appearance</h3><div class="seg" role="radiogroup" aria-label="Theme">${['auto','light','dark'].map(t=>`<button type="button" role="radio" aria-checked="${th===t}" data-th="${t}">${{auto:'Auto (follow device)',light:'Light',dark:'Dark'}[t]}</button>`).join('')}</div>
  <h3 class="cat">Alerts</h3>
  <div class="pform"><label>Remind me before a date<select id="alDays">${[[ '7,3,1,0','7, 3 and 1 day before, and on the day'],['3,1,0','3 and 1 day before, and on the day'],['1,0','1 day before, and on the day'],['0','On the day only']].map(([k,l])=>`<option value="${k}" ${alertCfg().days.join(',')===k?'selected':''}>${l}</option>`).join('')}</select></label>
  <label>Device notifications<button type="button" id="notif" class="ghostb">${notifState()}</button></label></div>
  <h3 class="cat">AI for Semora tutor and circulars</h3>
  <div class="pform"><label>Provider<select id="aiP"><option value="">None</option><option value="gemini" ${ai.p==='gemini'?'selected':''}>Google Gemini (free tier)</option><option value="claude" ${ai.p==='claude'?'selected':''}>Anthropic Claude</option></select></label>
  <label>API key<input id="aiK" type="password" value="${esc(ai.k||'')}" autocomplete="off" spellcheck="false" placeholder="Paste key"></label>
  <label>Model<input id="aiM" value="${esc(ai.m||'')}" placeholder="${ai.p==='claude'?'claude-haiku-5-5':'Chosen automatically'}"></label>
  <div class="frow"><button type="button" class="cont" id="aiS">Save AI settings</button><span id="aim" class="small"></span></div></div>
  <p class="small"><a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">Get a free Gemini key</a></p></article>`;
  $('pf').onsubmit=e=>{e.preventDefault();const f=new FormData(e.target);const o={};for(const [k,val] of f.entries())if(String(val).trim())o[k]=String(val).trim();for(const k of ['cat1','cat2','sem'])if(pf[k])o[k]=pf[k];LS.set('profile',o);if(o.semsel)LS.set('sem1done',o.semsel!=='1');FLOW=mkFlow();drawNav();$('pfm').textContent='Saved.'};
  view.querySelectorAll('[data-th]').forEach(b=>b.onclick=()=>{setTheme(b.dataset.th);view.querySelectorAll('[data-th]').forEach(x=>x.setAttribute('aria-checked',x===b))});
  $('alDays').onchange=e=>{LS.set('alerts',Object.assign(alertCfg(),{days:e.target.value.split(',').map(Number)}))};
  $('notif').onclick=async()=>{if(!('Notification' in window))return;if(Notification.permission==='default')await Notification.requestPermission();$('notif').textContent=notifState();runAlerts(true)};
  $('aiP').onchange=e=>{$('aiM').placeholder=e.target.value==='claude'?'claude-haiku-5-5':'Chosen automatically'};
  $('aiS').onclick=()=>{try{localStorage.setItem('mecse.ai',JSON.stringify({p:$('aiP').value,k:$('aiK').value.trim(),m:$('aiM').value.trim()}))}catch(e){}$('aim').textContent='Saved on this device.'}}
/* on this computer only: a key file that Git ignores (docs/local-key.json) */
let fileKey={};if(location.hostname==='localhost')fetch('local-key.json',{cache:'no-store'}).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.k)fileKey=j}).catch(()=>{});
const aiCfg=()=>{let c={};try{c=JSON.parse(localStorage.getItem('mecse.ai'))||{}}catch(e){}return c.k?c:fileKey.k?Object.assign({},fileKey):c};
function notifState(){if(!('Notification' in window))return 'Not supported on this browser';return {granted:'Allowed ✓',denied:'Blocked in browser settings',default:'Allow notifications'}[Notification.permission]}

/* ---------- current semester: from profile, or worked out from batch ---------- */
function sem1Closed(){return LS.get('sem1done',false)===true}
function closeSem1(v){LS.set('sem1done',v);const pf=LS.get('profile',{})||{};if(v?pf.semsel==='1':pf.semsel){const o=Object.assign({},pf);delete o.semsel;LS.set('profile',o)}FLOW=mkFlow();openG=new Set();LS.set('open',[]);LS.set('more',false);route(true);scrollTo(0,0)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-sem1]');if(b)closeSem1(b.dataset.sem1==='close')});
function semInfo(){const r=semNow();return sem1Closed()&&r.n<2?{n:2,auto:false,closed:1,txt:'Semester I is closed. Choose Semester I here to open it again.'}:r}
function semNow(){const pf=LS.get('profile',{})||{};const R=['I','II','III','IV'];
  if(pf.semsel)return {n:+pf.semsel,auto:false,txt:'Set by you.'};
  return {n:1,auto:false,txt:'Semester I is the default.'}}
const semName=n=>'Semester '+['I','II','III','IV'][n-1];
/* ---------- events (dates) ---------- */
const ETYPES=['CAT-I','CAT-II','Model exam','Semester exam','Assignment','Lab / practical','Fee / registration','Holiday','Other'];
const todayISO=()=>{const d=new Date();return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const daysTo=iso=>{const t=new Date();t.setHours(0,0,0,0);return Math.round((new Date(iso+'T00:00:00')-t)/864e5)};
const fmtD=iso=>new Date(iso+'T00:00:00').toLocaleDateString('en-IN',{weekday:'short',day:'numeric',month:'short',year:'numeric'});
function getEvents(){let ev=LS.get('events',null);if(!ev){ev=[];const pf=LS.get('profile',{})||{};[['cat1','CAT-I'],['cat2','CAT-II'],['sem','Semester exam']].forEach(([k,l])=>{if(pf[k])ev.push({id:'m'+k,title:l,type:l,date:pf[k],src:'profile',ts:Date.now()})});LS.set('events',ev)}return ev.filter(e=>!e.deleted)}
function keepList(key,list){const now=Date.now();const raw=LS.get(key,[])||[];const old=Object.fromEntries(raw.map(e=>[e.id,e]));const ids=new Set(list.map(e=>e.id));const out=[];
  for(const e of list){const o=old[e.id];const strip=x=>JSON.stringify(Object.assign({},x,{ts:0}));out.push(o&&strip(o)===strip(e)?o:Object.assign({},e,{ts:now,deleted:0}))}
  for(const o of raw)if(!ids.has(o.id))out.push(o.deleted?o:Object.assign({},o,{deleted:1,ts:now}));LS.set(key,out)}
const getCircs=()=>(LS.get('circulars',[])||[]).filter(c=>!c.deleted);const saveCircs=l=>keepList('circulars',l);
const saveEvents=ev=>{ev.sort((a,b)=>a.date.localeCompare(b.date));keepList('events',ev)};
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
function ics(list){const p=n=>String(n).padStart(2,'0');const st=new Date();const stamp=`${st.getUTCFullYear()}${p(st.getUTCMonth()+1)}${p(st.getUTCDate())}T${p(st.getUTCHours())}${p(st.getUTCMinutes())}00Z`;const esc2=t=>String(t||'').replace(/[\\\\,;]/g,m=>'\\\\'+m).replace(/\\n/g,'\\\\n');
  const body=list.map(e=>{const d=e.date.replace(/-/g,'');let dt;if(e.time&&/^\\d{1,2}:\\d{2}/.test(e.time)){const [hh,mm]=e.time.split(':');dt=`DTSTART;TZID=Asia/Kolkata:${d}T${p(hh)}${p(mm.slice(0,2))}00`}else{const n=new Date(e.date+'T00:00:00');n.setDate(n.getDate()+1);dt=`DTSTART;VALUE=DATE:${d}\\r\\nDTEND;VALUE=DATE:${n.getFullYear()}${p(n.getMonth()+1)}${p(n.getDate())}`}
    return ['BEGIN:VEVENT',`UID:${e.id}@mecse-portal`,`DTSTAMP:${stamp}`,dt,`SUMMARY:${esc2(e.title)}`,`DESCRIPTION:${esc2((e.type||'')+(e.notes?' - '+e.notes:''))}`,'BEGIN:VALARM','ACTION:DISPLAY',`DESCRIPTION:${esc2(e.title)}`,'TRIGGER:-P1D','END:VALARM','BEGIN:VALARM','ACTION:DISPLAY',`DESCRIPTION:${esc2(e.title)}`,'TRIGGER:-P3D','END:VALARM','END:VEVENT'].join('\\r\\n')}).join('\\r\\n');
  return `BEGIN:VCALENDAR\\r\\nVERSION:2.0\\r\\nPRODID:-//ME CSE portal//EN\\r\\nCALSCALE:GREGORIAN\\r\\n${body}\\r\\nEND:VCALENDAR\\r\\n`}
async function dlText(name,text,type){const blob=new Blob([text],{type});if(downloads){try{await downloads.save({filename:name,data:blob});msg.textContent='Saved '+name+'.';return}catch(e){}}const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000)}
function evRow(e){const d=daysTo(e.date);return `<div class="ev ${d<0?'past':''}"><div class="evd"><b>${new Date(e.date+'T00:00:00').getDate()}</b><small>${new Date(e.date+'T00:00:00').toLocaleDateString('en-IN',{month:'short',year:'2-digit'})}</small></div><div class="evb"><b>${esc(e.title)}</b><small>${esc(e.type||'Other')} · ${d<0?Math.abs(d)+' days ago':d===0?'today':d===1?'tomorrow':'in '+d+' days'}${e.time?' · '+esc(e.time):''}${e.src&&e.src!=='manual'&&e.src!=='profile'?' · from circular':''}</small>${e.notes?`<p class="small">${esc(e.notes)}</p>`:''}</div><div class="eva"><button class="ghostb" data-ics="${e.id}" title="Add to calendar">📅</button><button class="ghostb" data-del="${e.id}" title="Delete">✕</button></div></div>`}
function dates(){setPg(null);setDl(null);crumb.textContent='Profile › Dates & alerts';const ev=getEvents();const up=ev.filter(e=>daysTo(e.date)>=0),past=ev.filter(e=>daysTo(e.date)<0).reverse();
  view.innerHTML=hubTabs('dates')+`<article class="doc"><h2>Dates &amp; alerts</h2>${alertBanner()}
  <div class="bar2"><a class="cont" href="#circulars">📄 Add from a circular</a>${up.length?'<button class="ghostb" id="icsAll">📅 Add all to my calendar</button>':''}</div>
  <h3 class="cat">Coming up</h3>${up.length?up.map(evRow).join(''):'<p class="small">Nothing yet.</p>'}
  <h3 class="cat">Add a date</h3><form id="evf" class="pform"><label>Title<input name="title" required placeholder="e.g. CAT-I - CNM"></label><label>Type<select name="type">${ETYPES.map(t=>`<option>${t}</option>`).join('')}</select></label><label>Date<input name="date" type="date" required value="${todayISO()}"></label><label>Time (optional)<input name="time" type="time"></label><label style="grid-column:1/-1">Notes (optional)<input name="notes"></label><div class="frow"><button class="cont" type="submit">Add date</button></div></form>
  ${past.length?`<details><summary class="cat" style="cursor:pointer">Past (${past.length})</summary>${past.map(evRow).join('')}</details>`:''}
  </article>`;
  $('evf').onsubmit=e=>{e.preventDefault();const f=Object.fromEntries(new FormData(e.target));const ev2=getEvents();ev2.push({id:uid(),title:f.title.trim(),type:f.type,date:f.date,time:f.time||'',notes:(f.notes||'').trim(),src:'manual'});saveEvents(ev2);drawNav();dates()};
  view.querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{if(b.dataset.c){saveEvents(getEvents().filter(x=>x.id!==b.dataset.del));drawNav();dates()}else{b.dataset.c=1;b.textContent='Delete?';b.classList.add('warn')}});
  view.querySelectorAll('[data-ics]').forEach(b=>b.onclick=()=>{const e=getEvents().find(x=>x.id===b.dataset.ics);dlText(e.title.replace(/[^\\w\\- ]+/g,'').trim().replace(/\\s+/g,'_')+'.ics',ics([e]),'text/calendar')});
  if($('icsAll'))$('icsAll').onclick=()=>dlText('ME_CSE_dates.ics',ics(up),'text/calendar')}

/* ---------- circulars: read (PDF text / OCR) + find dates (rules or AI) ---------- */
let CIRC={text:'',name:'',found:[]};
function circulars(){setPg(null);setDl(null);crumb.textContent='Profile › Circulars';const list=getCircs();const ai=aiCfg();
  view.innerHTML=hubTabs('circulars')+`<article class="doc"><h2>Read a circular</h2>
  <div class="drop" id="drop"><input type="file" id="cf" accept="image/*,application/pdf" hidden><button class="cont" id="pick">Choose photo or PDF</button><span class="small">or drop it here</span></div>
  <div class="prog" id="cp" hidden><i></i><span></span></div>
  <label class="small" style="display:block;margin-top:12px;font-weight:600">Circular text<textarea id="ct" rows="8" placeholder="Paste circular text…">${esc(CIRC.text)}</textarea></label>
  <div class="bar2"><button class="cont" id="fr">Find dates</button>${ai.p&&ai.k?`<button class="cont alt" id="fa">✨ Find dates with AI (${ai.p==='claude'?'Claude':'Gemini'})</button>`:''}</div>
  <div id="cres"></div>
  ${list.length?`<h3 class="cat">Circulars read (${list.length})</h3>${list.slice().reverse().map(c=>`<div class="ev"><div class="evb"><b>${esc(c.title)}</b><small>Read ${fmtD(c.at)} · ${c.n} date${c.n===1?'':'s'} added${c.by?' · '+esc(c.by):''}</small>${c.sum?`<p class="small">${esc(c.sum)}</p>`:''}</div><div class="eva"><button class="ghostb" data-cdel="${c.id}" title="Remove from list">✕</button></div></div>`).join('')}`:''}
  </article>`;
  const cf=$('cf');$('pick').onclick=()=>cf.click();cf.onchange=()=>cf.files[0]&&readFile(cf.files[0]);
  const dr=$('drop');['dragover','dragenter'].forEach(t=>dr.addEventListener(t,e=>{e.preventDefault();dr.classList.add('on')}));['dragleave','drop'].forEach(t=>dr.addEventListener(t,e=>{e.preventDefault();dr.classList.remove('on')}));dr.addEventListener('drop',e=>{const f=e.dataTransfer.files[0];if(f)readFile(f)});
  $('ct').oninput=e=>{CIRC.text=e.target.value};
  $('fr').onclick=()=>{CIRC.text=$('ct').value;CIRC.found=ruleFind(CIRC.text);CIRC.by='rules';showFound()};
  if($('fa'))$('fa').onclick=async()=>{CIRC.text=$('ct').value;if(!CIRC.text.trim()){$('cres').innerHTML='<p class="err">Add the circular text first.</p>';return}$('cres').innerHTML='<p class="small">Asking AI…</p>';try{const r=await aiFind(CIRC.text);CIRC.found=r.events;CIRC.title=r.title;CIRC.sum=r.summary;CIRC.by='AI';showFound()}catch(x){$('cres').innerHTML=`<p class="err">AI request failed: ${esc(x.message)}. Rules-based reading still works.</p>`}};
  view.querySelectorAll('[data-cdel]').forEach(b=>b.onclick=()=>{saveCircs(getCircs().filter(c=>c.id!==b.dataset.cdel));circulars()});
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
    if(f.type==='application/pdf'||/\\.pdf$/i.test(f.name)){const lib=await pdfLib();const doc=await lib.getDocument({data:await f.arrayBuffer()}).promise;const n=Math.min(doc.numPages,10);
      for(let i=1;i<=n;i++){prog((i-1)/n,`Reading page ${i} of ${n}…`);const pg=await doc.getPage(i);const tc=await pg.getTextContent();let line='',lastY=null;for(const it of tc.items){const y=it.transform[5];if(lastY!==null&&Math.abs(y-lastY)>3){text+=line.trim()+'\\n';line=''}line+=it.str+(it.hasEOL?'\\n':' ');lastY=y}text+=line.trim()+'\\n\\n'}
      if(text.replace(/\\s/g,'').length<40){text='';for(let i=1;i<=Math.min(doc.numPages,5);i++){prog(0,`Scanned PDF - reading page ${i} with OCR…`);const pg=await doc.getPage(i);const vp=pg.getViewport({scale:2});const cv=document.createElement('canvas');cv.width=vp.width;cv.height=vp.height;await pg.render({canvasContext:cv.getContext('2d'),viewport:vp}).promise;text+=await ocr(cv)+'\\n\\n'}}}
    else if(f.type.startsWith('image/')){prog(0,'Reading image…');text=await ocr(f)}
    else throw new Error('Unsupported file type');
    CIRC.text=text.replace(/[ \\t]+\\n/g,'\\n').replace(/\\n{3,}/g,'\\n\\n').trim();$('ct').value=CIRC.text;prog(1,'Done');
    CIRC.found=ruleFind(CIRC.text);CIRC.by='rules';showFound()}
  catch(x){prog(0,'');$('cres').innerHTML=`<p class="err">Could not read the file: ${esc(x.message)}</p>`}}
const MON={jan:1,feb:2,mar:3,apr:4,may:5,jun:6,jul:7,aug:8,sep:9,sept:9,oct:10,nov:11,dec:12};
function isoOf(d,m,y){if(!y){const t=new Date();y=t.getFullYear();if(new Date(y,m-1,d)<new Date(t.getFullYear(),t.getMonth(),t.getDate()-30))y++}if(y<100)y+=2000;if(m<1||m>12||d<1||d>31)return null;const dt=new Date(y,m-1,d);if(dt.getMonth()!==m-1)return null;return `${y}-${String(m).padStart(2,'0')}-${String(d).padStart(2,'0')}`}
function typeOf(t){const s=t.toLowerCase().replace(/\\b(cat|internal)([\\s\\-–]*)([il|1]{2})\\b/g,'$1-ii').replace(/\\b(cat|internal)([\\s\\-–]*)([l|])\\b/g,'$1-i');if(/cat[\\s\\-–]*(ii|2)\\b|second (internal|cat|assessment)|internal[\\s\\-]*(ii|2)\\b/.test(s))return 'CAT-II';if(/cat[\\s\\-–]*(i|1)\\b|first (internal|cat|assessment)|internal[\\s\\-]*(i|1)\\b/.test(s))return 'CAT-I';if(/model/.test(s))return 'Model exam';if(/semester|end[\\s\\-]*sem|university exam|theory exam/.test(s))return 'Semester exam';if(/assignment|submission|submit|record/.test(s))return 'Assignment';if(/lab|practical|viva/.test(s))return 'Lab / practical';if(/fee|registration|register|enrol/.test(s))return 'Fee / registration';if(/holiday|leave|vacation/.test(s))return 'Holiday';return 'Other'}
function ruleFind(text){const out=[];const seen=new Set();const lines=text.split(/\\n/).map(l=>l.trim()).filter(Boolean);
  const mn='(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)';
  const RX=[[new RegExp('\\\\b(\\\\d{1,2})[./\\\\-](\\\\d{1,2})[./\\\\-](\\\\d{2,4})\\\\b','g'),m=>isoOf(+m[1],+m[2],+m[3])],
    [new RegExp('\\\\b(\\\\d{1,2})(?:st|nd|rd|th)?[\\\\s\\\\-.]*'+mn+'[,\\\\s\\\\-.]*(\\\\d{4}|\\\\d{2})?','gi'),m=>isoOf(+m[1],MON[m[2].toLowerCase().slice(0,m[2].toLowerCase().startsWith('sept')?4:3)],m[3]?+m[3]:0)],
    [new RegExp('\\\\b'+mn+'[\\\\s\\\\-.]+(\\\\d{1,2})(?!\\\\d)(?:st|nd|rd|th)?,?[\\\\s]*(\\\\d{4})?','gi'),m=>isoOf(+m[2],MON[m[1].toLowerCase().slice(0,m[1].toLowerCase().startsWith('sept')?4:3)],m[3]?+m[3]:0)]];
  lines.forEach((ln,i)=>{const hits=[];for(const [rx,fn] of RX){rx.lastIndex=0;let m;while((m=rx.exec(ln))){const iso=fn(m);if(iso)hits.push({iso,at:m.index,len:m[0].length})}}
    if(!hits.length)return;hits.sort((a,b)=>a.at-b.at);
    let ctx=ln;for(const h of hits.slice().reverse())ctx=ctx.slice(0,h.at)+ctx.slice(h.at+h.len);ctx=ctx.replace(/\\b(to|from|on|dated?|date|day|w\\.?e\\.?f\\.?)\\b/gi,' ').replace(/\\b(will be held|is scheduled|last date|commences?)\\b/gi,' ').replace(/\\bat\\s+\\d{1,2}[.:]\\d{2}\\s*(am|pm)?/gi,' ').replace(/[|:;,\\-–()]+/g,' ').replace(/\\s+/g,' ').replace(/[\\s.]+$/,'').trim();
    if(ctx.length<4&&i>0)ctx=lines[i-1].replace(/\\s+/g,' ').trim();
    const tm=(ln.match(/\\b(\\d{1,2})([.:])(\\d{2})(?![.\\/\\-]?\\d)\\s*(am|pm|a\\.m\\.|p\\.m\\.|hrs)?/i)||null);let time='';if(tm&&(tm[2]===':'||tm[4])){tm.splice(2,1);let hh=+tm[1];const ap=(tm[3]||'').toLowerCase();if(ap.startsWith('p')&&hh<12)hh+=12;if(ap.startsWith('a')&&hh===12)hh=0;if(hh<24)time=`${String(hh).padStart(2,'0')}:${tm[2]}`}
    const isRange=hits.length===2&&/\\bto\\b|–|-/.test(ln.slice(hits[0].at+hits[0].len,hits[1].at));
    const pick=isRange?[hits[0]]:hits;pick.forEach(h=>{const title=(ctx||'Date from circular').replace(/\\b(CAT|Assignment|Internal)[\\s\\-]*([lI|]{1,3})\\b/g,(m,a,b)=>a+' '+b.replace(/[l|]/g,'I')).slice(0,90);const k=h.iso+'|'+title.toLowerCase();if(seen.has(k))return;seen.add(k);out.push({title,type:(t=>t!=='Other'?t:typeOf(lines[i-1]||''))(typeOf(ln)),date:h.iso,time,notes:isRange?`${fmtD(hits[0].iso)} to ${fmtD(hits[1].iso)}`:'',sel:daysTo(h.iso)>=-1})})});
  return out}
async function aiFind(text){const c=aiCfg();const sys=`You extract dates from Indian engineering college circulars for an M.E. CSE student at VMKVEC. Today is ${todayISO()}. Return ONLY JSON: {"title": short circular title, "summary": one sentence, "events": [{"title": short event name, "type": one of ${JSON.stringify(ETYPES)}, "date": "YYYY-MM-DD", "time": "HH:MM" or "", "notes": short extra detail like subject, venue or end date}]}. Dates in circulars are day-first (DD.MM.YYYY). For a date range, use the start date and put the range in notes. Only include events relevant to students.`;
  const t=text.slice(0,12000);let raw;
  if(c.p==='gemini'){const m=c.m||(await TUT.gemModels(c.k))[0];const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(m)}:generateContent`,{method:'POST',headers:{'Content-Type':'application/json','x-goog-api-key':c.k},body:JSON.stringify({systemInstruction:{parts:[{text:sys}]},contents:[{role:'user',parts:[{text:t}]}],generationConfig:{responseMimeType:'application/json',temperature:0}})});
    const j=await r.json();if(!r.ok)throw new Error(j.error&&j.error.message||('HTTP '+r.status));raw=j.candidates&&j.candidates[0]&&j.candidates[0].content.parts.map(p=>p.text).join('')}
  else{const r=await fetch('https://api.anthropic.com/v1/messages',{method:'POST',headers:{'content-type':'application/json','x-api-key':c.k,'anthropic-version':'2023-06-01','anthropic-dangerous-direct-browser-access':'true'},body:JSON.stringify({model:c.m||'claude-haiku-5-5',max_tokens:2000,system:sys,messages:[{role:'user',content:t}]})});
    const j=await r.json();if(!r.ok)throw new Error(j.error&&j.error.message||('HTTP '+r.status));raw=j.content.map(p=>p.text||'').join('')}
  const js=JSON.parse((raw||'').replace(/^[\\s\\S]*?(\\{)/,'$1').replace(/\\}[^}]*$/,'}'));
  return {title:js.title||'',summary:js.summary||'',events:(js.events||[]).filter(e=>/^\\d{4}-\\d{2}-\\d{2}$/.test(e.date)).map(e=>({title:String(e.title||'Event').slice(0,90),type:ETYPES.includes(e.type)?e.type:typeOf(e.title||''),date:e.date,time:/^\\d{2}:\\d{2}$/.test(e.time||'')?e.time:'',notes:e.notes||'',sel:daysTo(e.date)>=-1}))}}
function showFound(){const f=CIRC.found;const r=$('cres');if(!r)return;
  if(!f.length){r.innerHTML='<p class="small">No dates found.</p>';return}
  r.innerHTML=`<h3 class="cat">Dates found (${f.length})</h3>${CIRC.sum?`<p class="small">${esc(CIRC.sum)}</p>`:''}<div class="found">${f.map((e,i)=>`<div class="fr"><input type="checkbox" data-fi="${i}" ${e.sel?'checked':''} aria-label="Include"><input class="fi" data-ff="title" data-fi2="${i}" value="${esc(e.title)}"><select data-ff="type" data-fi2="${i}">${ETYPES.map(t=>`<option ${t===e.type?'selected':''}>${t}</option>`).join('')}</select><input type="date" data-ff="date" data-fi2="${i}" value="${e.date}"><input type="time" data-ff="time" data-fi2="${i}" value="${e.time||''}"></div>${e.notes?`<p class="small" style="margin:-2px 0 8px 34px">${esc(e.notes)}</p>`:''}`).join('')}</div>
  <label class="small" style="font-weight:600;display:block;margin-top:8px">Circular title<input id="cti" class="fi" value="${esc(CIRC.title||CIRC.name.replace(/\\.[a-z]+$/i,'')||'Circular')}"></label><div class="bar2"><button class="cont" id="addf">Add selected to my dates</button></div>`;
  r.querySelectorAll('[data-fi]').forEach(c=>c.onchange=()=>{f[+c.dataset.fi].sel=c.checked});
  r.querySelectorAll('[data-ff]').forEach(c=>c.oninput=()=>{f[+c.dataset.fi2][c.dataset.ff]=c.value});
  $('addf').onclick=()=>{const pick=f.filter(e=>e.sel);if(!pick.length)return;const cid=uid();const ev=getEvents();pick.forEach(e=>ev.push({id:uid(),title:e.title,type:e.type,date:e.date,time:e.time||'',notes:e.notes||'',src:cid}));saveEvents(ev);
    const cl=getCircs();cl.push({id:cid,title:$('cti').value.trim()||'Circular',at:todayISO(),n:pick.length,sum:CIRC.sum||'',by:CIRC.by==='AI'?'read with AI':'',text:(CIRC.text||'').slice(0,20000),file:CIRC.name||''});saveCircs(cl);CIRC={text:'',name:'',found:[]};drawNav();location.hash='#dates'}}



/* ---------- verified references (real course pages only; nothing if none found) ---------- */
const REFS={
 or:[['Introduction to Operations Research - NPTEL, Prof. G. Srinivasan, IIT Madras','https://onlinecourses.nptel.ac.in/noc25_mg34/preview','LP, transportation, assignment, duality'],
     ['Operations Research Applications: Linear and Integer Programming - NPTEL, IIT Madras','https://nptel.ac.in/courses/110106059','LP formulations, duality and sensitivity, transportation variants'],
     ['Operations Research - NPTEL syllabus, Prof. Kusum Deep, IIT Roorkee','https://archive.nptel.ac.in/content/syllabus_pdf/111107128.pdf','Includes two-person zero-sum games']],
 cnm:[['Computer Networks and Internet Protocol - NPTEL, IIT Kharagpur','https://nptel.ac.in/courses/106105183','TCP/IP stack, congestion control, Internet QoS lectures'],
      ['Lecture list with Internet QoS (lectures 31-33) - NPTEL archive','https://archive.nptel.ac.in/courses/106105183','QoS architecture, policing and shaping']],
 dsa:[['Design and Analysis of Algorithms - NPTEL, Prof. Madhavan Mukund, CMI','https://nptel.ac.in/courses/106106131','Asymptotics, sorting, graphs, greedy, divide and conquer, DP'],
      ['Design and Analysis of Algorithms - NPTEL, IIT Bombay','https://nptel.ac.in/courses/106101060','']],
 iot:[['Introduction to Internet of Things - NPTEL, Prof. Sudip Misra, IIT Kharagpur','https://nptel.ac.in/courses/106105166','']],
 pca:[['Advanced Computer Architecture - NPTEL, Prof. John Jose, IIT Guwahati','https://onlinecourses.nptel.ac.in/noc21_cs47/preview','Pipelining, ILP, Tomasulo, speculation, multicore'],
      ['Multi-Core Computer Architecture - NPTEL, Prof. John Jose, IIT Guwahati','https://onlinecourses.nptel.ac.in/noc24_cs93/preview','Multicore, caches, memory']],
 oose:[['Object Oriented Analysis and Design - NPTEL, IIT Kharagpur','https://nptel.ac.in/courses/106105153','Object model, UML diagrams'],
       ['Object Oriented System Development Using UML, Java and Patterns - NPTEL, Prof. Rajib Mall','https://onlinecourses.nptel.ac.in/noc26_cs46/preview','Use cases, class and sequence diagrams, GRASP and GoF patterns']],
 adslab:[['Design and Analysis of Algorithms - NPTEL, Prof. Madhavan Mukund, CMI','https://nptel.ac.in/courses/106106131','']],
 nplab:[['Computer Networks and Internet Protocol - NPTEL, IIT Kharagpur','https://nptel.ac.in/courses/106105183','']]};
const UREFS={or:{4:[['Game theory (week 8), Kusum Deep','https://archive.nptel.ac.in/content/syllabus_pdf/111107128.pdf']]},
 cnm:{3:[['Internet QoS lectures','https://archive.nptel.ac.in/courses/106105183']],4:[['Internet QoS lectures','https://archive.nptel.ac.in/courses/106105183']]},
 pca:{0:[['Pipelining (weeks 1-2)','https://onlinecourses.nptel.ac.in/noc21_cs47/preview']],1:[['Tomasulo and speculation (week 3)','https://onlinecourses.nptel.ac.in/noc21_cs47/preview']],2:[['Compiler techniques for ILP (week 3)','https://onlinecourses.nptel.ac.in/noc21_cs47/preview']],3:[['Multicore architecture','https://onlinecourses.nptel.ac.in/noc24_cs93/preview']]},
 oose:{2:[['GRASP patterns (week 10)','https://onlinecourses.nptel.ac.in/noc26_cs46/preview']],3:[['Design patterns (weeks 9-12)','https://onlinecourses.nptel.ac.in/noc26_cs46/preview']],4:[['UML diagrams','https://nptel.ac.in/courses/106105153']]}};
function addVerifiedRefs(s,watch){const R=REFS[s.sid];const doc=view.querySelector('.doc');if(!doc)return;
  if(!watch&&R&&R.length){const box=document.createElement('div');box.className='vrefs';box.innerHTML='<h4>References</h4><ul>'+R.map(([t,u,n])=>`<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a>${n?`<small>${esc(n)}</small>`:''}</li>`).join('')+'</ul>';
    const at=doc.querySelector('.notes-h')||doc.querySelector('h3.unit');at?at.before(box):doc.appendChild(box)}
  if(!watch)return;const U=UREFS[s.sid]||{};doc.querySelectorAll('h3.unit').forEach((h,i)=>{const L=U[i];if(!L||h.nextElementSibling&&h.nextElementSibling.classList.contains('urefs'))return;const p=document.createElement('p');p.className='urefs';p.innerHTML='Watch: '+L.map(([t,u])=>`<a href="${u}" target="_blank" rel="noopener">${esc(t)}</a>`).join(' ');const syl=h.nextElementSibling&&h.nextElementSibling.classList.contains('syl')?h.nextElementSibling:h;syl.after(p)})}
/* ---------- other R2025 courses ---------- */
const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const GRP=c=>c.cat.startsWith('EC')?'Professional elective':c.cat.startsWith('OE')?'Open elective':c.cat.startsWith('EE')?'Project & skills':c.cat==='MC'?'Mandatory course':c.cat.startsWith('FC')?'Foundation course':'Professional core';
const ukeys=c=>[...c.units.map((u,i)=>`u:${c.code}:${i}`),...c.ex.map((x,i)=>`x:${c.code}:${i}`)];
const cLink=(code,label)=>RC[code]?`<a href="#c-${code}">${label}</a>`:label;
function course(code){const c=RC[code];if(!c){home();return}const e=esc;
  crumb.textContent=`Programme › ${GRP(c)} › ${c.title}`;setDl(null);
  const lab=/ 4 2$/.test(c.ltpc)||c.cat.startsWith('EE');
  let h=`<article class="doc"><h2>${e(c.title)} (${c.code})</h2><div class="paper">Category ${c.cat} · L T P C: ${c.ltpc} · ${GRP(c)} · Regulation R2025 · Prerequisite: ${e(c.req||'-')}</div>`;
  h+=`<div class="ok" style="display:block">Summary of the R2025 syllabus${c.gap==='units'?' · unit titles only':''}.</div>`;
  if(c.note)h+=`<p class="small">Note: ${e(c.note)}</p>`;
  h+=`<details class="cinfo" open><summary>Course information - objectives, outcomes, CO–PO mapping</summary><h4>Preamble</h4><p>${e(c.pre)}</p>`;
  if(c.obj.length)h+=`<h4>Course objectives</h4><ol>${c.obj.map(o=>`<li>${e(o)}</li>`).join('')}</ol>`;
  if(c.co.length)h+=`<h4>Course outcomes</h4><table class="syltab"><thead><tr><th>CO</th><th>Outcome</th><th>Level</th></tr></thead><tbody>${c.co.map(([t,l],i)=>`<tr><td>CO${i+1}</td><td>${e(t)}</td><td>${e(l)}</td></tr>`).join('')}</tbody></table>`;
  if(c.map.length)h+=`<h4>Mapping with POs and PSOs</h4><table class="syltab map"><thead><tr><th>CO</th><th>PO1</th><th>PO2</th><th>PO3</th><th>PSO1</th><th>PSO2</th><th>PSO3</th></tr></thead><tbody>${c.map.map((r,i)=>`<tr><td>CO${i+1}</td>${r.map(v=>`<td>${v==='?'?'<span class="small">n/a</span>':v}</td>`).join('')}</tr>`).join('')}</tbody></table><p class="small">S – Strong · M – Medium · L – Low · – not mapped · n/a – not given in the PDF</p>`;
  h+='</details>';
  if(c.units.length){h+=`<h3 class="notes-h">Syllabus - tick each unit when revised</h3>`;c.units.forEach(([t,tp],i)=>{h+=`<div class="topic"><h4><input type="checkbox" data-k="u:${c.code}:${i}" aria-label="Mark unit revised">${c.units.length>1&&!lab?'Unit '+(i+1)+': ':''}${e(t)}</h4>${tp?`<p class="syl small">${e(tp)}</p>`:''}</div>`})}
  if(c.ex.length){h+=`<h3 class="notes-h">${c.cat.startsWith('EE')?'Project requirements':'List of experiments'}</h3>`;c.ex.forEach((x,i)=>{h+=`<div class="topic"><h4><input type="checkbox" data-k="x:${c.code}:${i}" aria-label="Mark done">${c.cat.startsWith('EE')?'':(i+1)+'. '}${e(x)}</h4></div>`})}
  if(c.tb.length||c.rf.length){h+='<h3 class="unit">Books</h3>';if(c.tb.length)h+=`<h4>Text books</h4><ol>${c.tb.map(b=>`<li>${e(b)}</li>`).join('')}</ol>`;if(c.rf.length)h+=`<h4>Reference books</h4><ol>${c.rf.map(b=>`<li>${e(b)}</li>`).join('')}</ol>`}
  h+='</article>';view.innerHTML=h;
  view.querySelectorAll('input[data-k]').forEach(x=>{x.checked=store.get(x.dataset.k)});setPg(ukeys(c),c.ex.length&&!c.units.length?'items':'units');wrapTables()}
const progTabs=cur=>`<nav class="tabs" aria-label="Programme">${[['programme','Curriculum (R2025)'],['electives','My electives']].map(([k,l])=>`<a href="#${k}" ${k===cur?'aria-current="page"':''}>${l}</a>`).join('')}</nav>`;
function programme(){setPg(null);setDl(null);crumb.textContent='Programme › Curriculum (R2025)';
  const have=new Set(SEM.subjects.map(s=>s.code));
  let h=progTabs('programme')+`<article class="doc"><h2>M.E. Computer Science and Engineering - curriculum</h2><p class="small">R2025 · CBCS · 77 credits · 4 semesters</p>`;
  for(const [cat,cr,rows] of PROG){h+=`<h3 class="cat">${cat}${cr!=='-'?` <span class="badge">${cr} credits</span>`:''}</h3><div class="tbl"><table class="ptab"><thead><tr><th>Code</th><th>Course</th><th>Category</th><th>L T P C</th></tr></thead><tbody>`+
    rows.map(([c,n,k,l])=>{const s=SEM.subjects.find(x=>x.code===c);return `<tr class="${s?'here':''}"><td class="c">${c}</td><td>${s?`<a href="#${s.sid}-syllabus">${n}</a> <span class="badge on">${s.nx?'Notes':'Sem I'}</span>`:cLink(c,n)}</td><td>${k}</td><td class="c">${l}</td></tr>`}).join('')+'</tbody></table></div>'}
  const etab=(ttl,list)=>`<h3 class="cat">${ttl}</h3><div class="tbl"><table class="ptab"><thead><tr><th>Code</th><th>Course</th><th>Category</th><th>L T P C</th></tr></thead><tbody>`+list.map(([c,n,x])=>`<tr><td class="c">${c}</td><td>${cLink(c,n)}${x?` <span class="small">(${x})</span>`:''}</td><td>${RC[c]?RC[c].cat:''}</td><td class="c">3 0 0 3</td></tr>`).join('')+'</tbody></table></div>';
  h+=`<h3 class="cat">Electives <span class="badge">19 credits</span></h3><p>Professional electives (15 credits, 5 × 3-credit courses, EC-PS), one interdepartmental open elective (3 credits, OE-EA) and one university multidisciplinary open elective (1 credit, OE-UOE, codes 40625U01–U21, or an approved SWAYAM/NPTEL/MOOC course outside your discipline). <a href="#electives">Choose yours →</a></p>`+etab('Professional electives (15 credits)',PE)+etab('Interdepartmental open electives (3 credits)',OE)+'</article>';
  view.innerHTML=h}
function electives(){setPg(null);setDl(null);crumb.textContent='Programme › My electives';
  const sel=new Set(LS.get('electives',[]));const box=([c,n,x])=>`<label><input type="checkbox" data-el="${c}" ${sel.has(c)?'checked':''}><span>${n}<small>${c}${x?' · '+x:''} · 3 0 0 3${RC[c]?` · <a href="#c-${c}">syllabus</a>`:''}</small></span></label>`;
  const npe=PE.filter(([c])=>sel.has(c)).length,noe=OE.filter(([c])=>sel.has(c)).length;
  view.innerHTML=progTabs('electives')+`<article class="doc"><h2>My electives</h2>
  <h3 class="cat">Professional electives <span class="badge ${npe>=5?'on':''}">${npe} of 5 chosen</span></h3><div class="elg">${PE.map(box).join('')}</div>
  <h3 class="cat">Interdepartmental open elective <span class="badge ${noe>=1?'on':''}">${noe} of 1 chosen</span></h3><div class="elg">${OE.map(box).join('')}</div>
  <h3 class="cat">University multidisciplinary open elective</h3><p class="small">1 credit · 40625U01–U21, or an approved SWAYAM / NPTEL course.</p></article>`;
  view.querySelectorAll('input[data-el]').forEach(c=>c.onchange=()=>{const s2=new Set(LS.get('electives',[]));c.checked?s2.add(c.dataset.el):s2.delete(c.dataset.el);LS.set('electives',[...s2]);electives();drawNav()})}
function setTheme(n){const r=document.documentElement;if(n==='auto'){delete r.dataset.theme;r.style.removeProperty('color-scheme');try{localStorage.removeItem('mecse.theme')}catch(e){}}else{r.dataset.theme=n;r.style.setProperty('color-scheme',n,'important');try{localStorage.setItem('mecse.theme',n)}catch(e){}}LS.set('theme',n)}
(()=>{const t=LS.get('theme',null);if(t&&!document.documentElement.dataset.theme&&t!=='auto')setTheme(t)})();
function route(keep){
  {const lm=LS.get('mode','prep');if(lm!==MODE||FLOWNX!==mainNx()){MODE=lm;FLOW=mkFlow()}}
  const h=location.hash.slice(1)||'home';cur=h;msg.textContent='';side.classList.remove('open');menu.setAttribute('aria-expanded','false');
  if(h==='electives')electives();
  else if(h==='programme')programme();
  else if(h.startsWith('c-'))course(h.slice(2));
  else if(h==='home')landing();
  else if(h==='overview'){location.replace('#home');return}
  else if(h==='profile')profile();
  else if(h==='dates')dates();
  else if(h==='circulars')circulars();
  else{const mu=h.match(/^([a-z]+)-u([0-9])(q?)$/);const mn=h.match(/^([a-z]+)-notes$/);if(mn&&subj(mn[1])&&subj(mn[1]).kind==='theory'){const g=/^n-([0-9])-/.exec(pendingGo||'');location.replace('#'+mn[1]+'-u'+(g?+g[1]+1:1));return}if(mu&&subj(mu[1])&&subj(mu[1]).units[+mu[2]-1]){cur=mu[1]+'-u'+mu[2];unitPage(subj(mu[1]),+mu[2]-1,!!mu[3])}else{const qm=h.match(/^([a-z]+)-(cat|asg)$/);if(qm&&subj(qm[1])&&qps(subj(qm[1]),qm[2]).length)qsPage(subj(qm[1]),qm[2]);else{const m=h.match(/^([a-z]+)-(syllabus|notes|checklist)$/);
    if(m&&subj(m[1])){const S=subj(m[1]);m[2]==='syllabus'?syllabus(S):m[2]==='notes'?notes(S):checklist(S)}
    else{let f=null;for(const s of SEM.subjects)for(const p of s.papers)if(p.pid===h)f=[s,p];if(f)paper(...f);else{cur='home';home()}}}}}
  if(FLOW.some(f=>f.h===cur))LS.set('last',cur);
  drawNav();
  if(keep)return;
  if(pendingGo){const el=document.getElementById(pendingGo);pendingGo=null;if(el){el.scrollIntoView();return}}
  window.scrollTo(0,0);
}
menu.addEventListener('click',()=>{const o=side.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
const closeSide=()=>{side.classList.remove('open');menu.setAttribute('aria-expanded','false')};
document.addEventListener('pointerdown',e=>{if(side.classList.contains('open')&&!side.contains(e.target)&&!menu.contains(e.target))closeSide()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&side.classList.contains('open')){closeSide();menu.focus()}});
document.addEventListener('click',e=>{const a=e.target.closest('a[data-go]');if(a){pendingGo=a.dataset.go;if(location.hash==='#'+a.getAttribute('href').slice(1)){e.preventDefault();route()}}});
document.addEventListener('change',e=>{const c=e.target;if(c.matches('input[type=checkbox][data-ks]')){const ks=c.dataset.ks.split('|');ks.forEach(k=>store.set(k,c.checked));view.querySelectorAll('input[data-ks]').forEach(x=>{if(x.dataset.ks===c.dataset.ks)x.checked=c.checked;const q=x.closest('.qa');if(q)q.classList.toggle('done',x.checked)});view.querySelectorAll('.mg').forEach(g=>{const b=g.querySelectorAll((g.dataset.mk?'.qa:not([hidden]) ':'')+'input[data-ks]');const sm=g.querySelector('.cnt');if(sm)sm.textContent=[...b].filter(x=>x.checked).length+'/'+b.length});if(view.querySelector('.cl')){const y=scrollY;route(true);scrollTo(0,y)}else{drawNav();setPg(pgK,pgN)}return}if(c.matches('input[type=checkbox][data-k]')){store.set(c.dataset.k,c.checked);const t=c.closest('.topic');if(t)t.classList.toggle('done',c.checked);
  if(view.querySelector('.cl')){const y=scrollY;route(true);scrollTo(0,y)}else{drawNav();setPg(pgK,pgN)}}});
async function save(a,name,e){if(!downloads)return;e.preventDefault();msg.textContent='Preparing '+name+'…';
  try{const r=await fetch(a.getAttribute('href'));const b=await r.blob();await downloads.save({filename:name,data:b});msg.textContent='Saved '+name+'.'}
  catch(err){msg.textContent=err&&err.code==='declined'?'Download cancelled.':'Could not save here; opening the file instead.';if(!err||err.code!=='declined')window.open(a.href,'_blank')}}
dl.addEventListener('click',e=>save(dl,dl.dataset.f,e));
view.addEventListener('click',e=>{const a=e.target.closest('a.dlx[data-f]');if(a)save(a,a.dataset.f,e)});

route();/* back.js listens for page changes */

/* ---------- PWA: install, offline, updates (works when served from GitHub Pages) ---------- */
if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')&&!/claude|claudeusercontent/.test(location.hostname)){
  try{navigator.serviceWorker.register('sw.js').then(reg=>{
    const ask=w=>{const t=document.createElement('div');t.className='toast';t.innerHTML='A new version is available <button>Reload</button>';t.querySelector('button').onclick=()=>{w.postMessage('skip');};document.body.appendChild(t)};
    if(reg.waiting&&navigator.serviceWorker.controller)ask(reg.waiting);
    reg.addEventListener('updatefound',()=>{const w=reg.installing;w&&w.addEventListener('statechange',()=>{if(w.state==='installed'&&navigator.serviceWorker.controller)ask(w)})});
  }).catch(()=>{});
  let reloaded=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(!reloaded){reloaded=true;location.reload()}});}catch(e){}
}
cloud.init();runAlerts();

/*TUTOR*/
}
</script>
<style>
/* ---------- theme layer ---------- */
body{font-family:"Segoe UI Variable","Segoe UI",Inter,Roboto,Arial,"Liberation Sans",sans-serif;letter-spacing:.005em}
aside{background:linear-gradient(180deg,#1b1840 0%,#29246b 55%,#312a80 100%);color:#e0e2ff}
aside h1{letter-spacing:-.01em}aside .tag,aside label,.nav .sep,.nav .sep button,.gh small{color:#b5b8ea}
#q,#sem{background:rgba(255,255,255,.1);color:#fff;border:1px solid rgba(255,255,255,.18)}#q::placeholder{color:#c3c6f0}#sem option{color:#171a2c}
.nav a{color:#e0e2ff;border-radius:10px}.nav a:hover{background:rgba(255,255,255,.09)}
.nav a[aria-current=page]{background:#fff;color:#312e81;box-shadow:0 2px 8px rgba(0,0,0,.18)}.gh a[aria-current=page] small{color:#6366a8}
.grp{border-top:1px solid rgba(255,255,255,.1)}.grp:last-of-type{border-bottom:1px solid rgba(255,255,255,.1)}
.gh a>span:first-child{display:flex;flex-direction:column}
.grp .lv2{border-left-color:var(--sc,rgba(255,255,255,.2))}
.gh button{color:#e0e2ff}
.side-foot{margin-top:18px;padding-top:12px;border-top:1px solid rgba(255,255,255,.12);display:flex;gap:8px;align-items:center;font-size:12px;color:#b5b8ea}
.side-foot button{background:rgba(255,255,255,.1);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:999px;min-height:36px;padding:4px 14px;cursor:pointer;font-weight:600}
.content{padding:22px clamp(14px,3vw,34px) 56px}
.crumb{font-size:13px}
#acct button,#menu,.ghost,.pn a,.res a,.card,.ov,.hero,.pgp{border-radius:14px}
#acct button.pri,.modal button.pri,.cont{background:var(--acc);border-color:var(--acc)}
.dl{background:var(--acc);box-shadow:0 2px 10px rgba(79,70,229,.3)}.dl:hover,.cont:hover{filter:brightness(1.08)}
.dot{background:var(--ok)}.dot.off{background:var(--warn)}.dot.wait{background:#eab308}
.pgp i b{background:var(--ok)}
.card,.ov,.pn a,.res a,.pgp,#menu,.ghost{box-shadow:var(--shadow);border-color:var(--line)}
.card{border-top:4px solid var(--sc,var(--acc));transition:transform .15s,box-shadow .15s}.card:hover,.pn a:hover,.res a:hover{transform:translateY(-1px);box-shadow:0 6px 22px rgba(20,20,60,.12)}
.track{background:var(--soft)!important;border-radius:99px;overflow:hidden}.track i{border-radius:99px}
.lvl tbody tr:not(.tot) th{border-left:4px solid var(--sc,transparent);padding-left:12px}
.lvl tbody tr:hover td,.lvl tbody tr:hover th{background:var(--soft)}.lvl tr.tot th,.lvl tr.tot td{background:var(--soft)}
.secs a{background:var(--soft);border-color:transparent;color:var(--brand)}
/* hero */
.hero{background:linear-gradient(120deg,#312e81 0%,#4f46e5 55%,#0d9488 130%);color:#fff;border:0;padding:22px 24px;display:flex;gap:22px;align-items:center;flex-wrap:wrap;box-shadow:0 10px 30px rgba(67,56,202,.3)}
.hero h2{color:#fff}.hero p{color:#dfe1ff}
.ring{--p:0;width:108px;height:108px;flex:none;border-radius:50%;background:conic-gradient(#5eead4 calc(var(--p)*1%),rgba(255,255,255,.18) 0);display:grid;place-items:center}
.ring b{width:84px;height:84px;border-radius:50%;background:#3b34a8;display:grid;place-items:center;font-size:24px;font-weight:700}
.hero .hx{flex:1 1 260px}.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 0}.chips span{background:rgba(255,255,255,.14);border-radius:999px;padding:4px 12px;font-size:13px}
.hero .cont{background:#fff;color:#312e81;border:0;margin-top:14px}
/* document pages follow the theme */
.doc{background:var(--card);color:var(--ink);box-shadow:var(--shadow);border:1px solid var(--line);border-radius:16px}
.doc h2{color:var(--brand);border-bottom-color:var(--brand)}
.doc h3{color:var(--brand);background:var(--soft);border-left-color:var(--sc,var(--acc));border-radius:0 8px 8px 0}
.doc h3.unit{background:linear-gradient(90deg,#3730a3,#4f46e5);color:#fff;border-radius:10px;border-left:0}
.doc h4{color:var(--ink);border-bottom-color:var(--line)}
.doc .paper,.doc .syl,.doc .cinfo{background:var(--soft);border-color:var(--line);color:var(--ink);border-radius:10px}
.doc .cinfo summary{color:var(--brand)}
.doc th,.doc td,.doc .syltab th,.doc .syltab td{border-color:var(--line)}.doc th,.doc .syltab th{background:var(--soft);color:var(--ink)}
.doc pre{background:light-dark(#f6f7fb,#11132a);border-color:var(--line);color:var(--ink);border-radius:8px}
.doc .small{color:var(--mut)}.doc .part{color:var(--brand);border-bottom-color:var(--line)}
.doc .topic{border-bottom-color:var(--line)}.doc input[type=checkbox]{accent-color:var(--ok)}
.prac a{background:var(--soft);color:var(--brand)}
.doc .fix{background:light-dark(#fff6e8,#3a2a12)}.doc .ok{background:light-dark(#e9f8f4,#0f2f2b)}.doc .ref{background:light-dark(#f2f0fb,#24203f);color:var(--ink)}
.doc a{color:var(--brand)}
/* programme + electives */
.cat{margin:18px 0 6px;font-size:17px;color:var(--brand)}
.ptab{width:100%;border-collapse:collapse;font-size:14px;background:var(--card)}.ptab th,.ptab td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left}.ptab th{font-size:12px;color:var(--mut);font-weight:600}
.ptab td.c{white-space:nowrap;font-variant-numeric:tabular-nums}.ptab tr.here td{background:light-dark(#ecfdf5,#0f2f2b)}
.badge{display:inline-block;font-size:11px;font-weight:700;border-radius:999px;padding:2px 9px;background:var(--soft);color:var(--brand);margin-left:6px;vertical-align:middle}.badge.on{background:var(--ok);color:#fff}
@media(max-width:600px){.ptab th:nth-child(3),.ptab td:nth-child(3){display:none}.ptab td,.ptab th{padding:8px 6px}.hero{padding:18px;gap:14px}.ring{width:84px;height:84px}.ring b{width:64px;height:64px;font-size:19px}}
.elg{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:8px;margin:8px 0}
.elg label{display:flex;gap:10px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px;cursor:pointer;box-shadow:var(--shadow)}
.elg label:has(input:checked){border-color:var(--ok);background:light-dark(#ecfdf5,#0f2f2b)}
.elg input{width:20px;height:20px;accent-color:var(--ok);flex:none;margin-top:2px}.elg small{display:block;color:var(--mut);font-size:12px}

/* custom checkboxes */
.content input[type=checkbox]{-webkit-appearance:none;appearance:none;width:22px;height:22px;flex:none;margin:1px 0 0;border:2px solid light-dark(#b9bdd6,#4a4e72);border-radius:7px;background:var(--card);display:inline-grid;place-content:center;cursor:pointer;transition:background .15s,border-color .15s,transform .1s;vertical-align:middle}
.content input[type=checkbox]::before{content:"";width:11px;height:6px;border:solid #fff;border-width:0 0 2.5px 2.5px;transform:translateY(-1px) rotate(-45deg) scale(0);transition:transform .15s ease-out}
.content input[type=checkbox]:hover{border-color:var(--ok)}
.content input[type=checkbox]:checked{background:var(--ok);border-color:var(--ok)}
.content input[type=checkbox]:checked::before{transform:translateY(-1px) rotate(-45deg) scale(1)}
.content input[type=checkbox]:active{transform:scale(.92)}
.content input[type=checkbox]:focus-visible{outline:3px solid light-dark(#a5b4fc,#6366f1);outline-offset:2px}
.doc h3 input[type=checkbox]{margin-top:2px;background:var(--card)}
.doc .topic h4:has(input:checked){color:var(--mut)}.doc .topic:has(h4 input:checked){opacity:.8}
.cl label{border-bottom:1px solid var(--line);border-radius:0;padding:9px 6px;align-items:center}.cl label:hover{background:var(--soft)}
.cl label:has(input:checked){color:var(--mut)}
.cl .pp label{border:1px solid var(--line);border-radius:999px;padding:5px 12px 5px 6px;gap:8px;background:var(--card);box-shadow:var(--shadow)}
.cl .pp label input{width:18px;height:18px;border-radius:50%}.cl .pp label input::before{width:8px;height:4px;border-width:0 0 2px 2px}
.cl .pp label:has(input:checked){border-color:var(--ok);background:light-dark(#ecfdf5,#0f2f2b);color:var(--ink)}
.elg label:has(input:checked){box-shadow:0 0 0 1px var(--ok)}
/* calmer sidebar: no white highlight */
.nav a[aria-current=page]{background:rgba(255,255,255,.14);color:#fff;box-shadow:inset 3px 0 0 var(--sc,#a5b4fc)}
.gh a[aria-current=page] small{color:#c7c9f2}
.nav .lv2 a[aria-current=page]{box-shadow:inset 3px 0 0 var(--sc,#a5b4fc)}
.nav li:not(.grp)>a[aria-current=page]{box-shadow:inset 3px 0 0 #a5b4fc}

/* simple overview cards */
.sub{margin:22px 0 10px}
.sgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
.sc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;box-shadow:var(--shadow);display:grid;gap:10px}
.sct{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}.sct a{text-decoration:none;color:var(--ink)}
.sct b{font-size:18px;display:block}.sct small{display:block;color:var(--mut);font-size:13px;line-height:1.35;margin-top:2px}.scp{font-size:20px;font-weight:700;color:var(--brand)}
.sc .track{height:6px;margin:0}.sc .track i{background:var(--ok)}
.scs{display:flex;gap:16px;font-size:13px;color:var(--mut)}.scs b{color:var(--ink);font-weight:600}
.scl{display:flex;gap:8px;align-self:end}.sc{grid-template-rows:auto auto auto 1fr}.scl a{flex:1 1 auto;text-align:center;text-decoration:none;font-size:14px;font-weight:600;color:var(--brand);background:var(--soft);border-radius:10px;padding:8px 0}
.scl a:hover{background:light-dark(#e2e5fb,#2d3160)}
.hbt{display:inline-flex;gap:8px;flex-wrap:wrap}.lrs{background:var(--card);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);overflow:hidden;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr))}.lrs a{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:56px;padding:8px 16px;text-decoration:none;color:var(--ink);box-shadow:0 0 0 .5px var(--line)}.lrs a:hover{background:var(--soft)}.lrs b{display:block;color:var(--brand)}.lrs small{color:var(--mut);font-size:13px}.lrs i{font-style:normal;font-weight:700;color:var(--mut);white-space:nowrap}
@media(max-width:480px){.scl{gap:5px;flex-wrap:wrap}.scl a{font-size:13px;white-space:nowrap;padding:8px 5px}}

/* landing + profile */
.lgrid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:14px;margin-top:4px}
@media(max-width:900px){.lgrid{grid-template-columns:1fr}}
.lbox{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 18px;box-shadow:var(--shadow)}.lbox h3{margin:2px 0 8px;font-size:17px}
.lbox .cl label{align-items:flex-start}.lbox .cl label:last-child{border-bottom:0}.lbox .cl small a{color:var(--brand);text-decoration:none}
.cdl{list-style:none;margin:0;padding:0;display:grid;gap:8px}.cdl li{display:flex;gap:12px;align-items:center;background:var(--soft);border-radius:12px;padding:10px 12px}
.cdl b{font-size:26px;min-width:52px;text-align:center;color:var(--brand)}.cdl small{display:block;color:var(--mut);font-size:12px}
.qk{display:grid;grid-template-columns:1fr 1fr;gap:8px}.qk a{text-align:center;text-decoration:none;font-weight:600;font-size:14px;color:var(--brand);background:var(--soft);border-radius:10px;padding:10px 0}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}
.tile{position:relative;overflow:hidden;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px 16px;text-decoration:none;color:var(--ink);display:flex;justify-content:space-between;box-shadow:var(--shadow)}
.tile span{color:var(--brand);font-weight:700}.tile i{position:absolute;left:0;bottom:0;height:4px;background:var(--ok)}
.nav a.me{display:flex;justify-content:flex-start;gap:10px;margin-bottom:6px}.nav a.me small{display:block;font-weight:400;font-size:11px;color:#b5b8ea}
.av{width:34px;height:34px;flex:none;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#818cf8,#2dd4bf);color:#fff;font-weight:700}
.pform{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.pform label{display:grid;gap:4px;font-size:13px;color:var(--mut);font-weight:600}
.pform input,.pform select{min-height:44px;border-radius:10px;border:1px solid var(--line);padding:8px 12px;font-size:16px;background:var(--bg);color:var(--ink);font-weight:400}

/* v14: settings, dates, circulars, refs */
.semtag{font-size:13px;color:#e0e2ff;margin:4px 0 6px;font-weight:600}.semtag a{color:#b5b8ea;font-weight:400;margin-left:4px}
.side-foot{display:block}.side-foot a.me{display:flex;gap:10px;align-items:center;text-decoration:none;color:#e0e2ff;padding:8px;border-radius:12px;font-weight:600}
.side-foot a.me:hover{background:rgba(255,255,255,.09)}.side-foot a.me[aria-current=page]{background:rgba(255,255,255,.14)}.side-foot a.me small{display:block;font-weight:400;font-size:11px;color:#b5b8ea}
aside{display:flex;flex-direction:column}aside .nav{flex:1 0 auto}.side-foot{position:sticky;bottom:-16px;background:#312a80;margin:12px -12px -16px;padding:10px 12px 14px}
.bdg{background:#f59e0b;color:#1b1840;border-radius:999px;font-size:11px;font-weight:700;padding:1px 7px;margin-left:auto}
.seg{display:inline-flex;flex-wrap:wrap;gap:4px;background:var(--soft);border-radius:12px;padding:4px}.seg button{border:0;background:transparent;color:var(--ink);border-radius:9px;min-height:40px;padding:6px 14px;cursor:pointer;font-weight:600}.seg button[aria-checked=true]{background:var(--card);color:var(--brand);box-shadow:var(--shadow)}
.frow{grid-column:1/-1;display:flex;gap:10px;align-items:center}.frow .cont,.bar2 .cont{border:0;cursor:pointer;margin:0}
.ghostb{background:var(--soft);border:1px solid var(--line);color:var(--ink);border-radius:10px;min-height:40px;padding:6px 12px;cursor:pointer;font-weight:600}.ghostb.warn{background:#fee2e2;color:#991b1b;border-color:#fca5a5}
.bar2{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:12px 0}.cont.alt{background:linear-gradient(90deg,#7c3aed,#0d9488)}
.alerts{display:grid;gap:8px;margin:0 0 14px}.al{display:flex;gap:12px;align-items:center;text-decoration:none;color:var(--ink);background:light-dark(#fffbeb,#2d2410);border:1px solid light-dark(#fcd34d,#6b5216);border-radius:12px;padding:10px 14px}.al.hot{background:light-dark(#fef2f2,#3a1616);border-color:light-dark(#fca5a5,#7f2a2a)}.al b{min-width:86px;color:light-dark(#b45309,#fbbf24)}.al.hot b{color:light-dark(#b91c1c,#fca5a5)}.al small{display:block;color:var(--mut);font-size:12px}
.ev{display:flex;gap:12px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:8px 0;background:var(--card)}.ev.past{opacity:.6}.evd{min-width:54px;text-align:center;background:var(--soft);border-radius:10px;padding:6px 4px}.evd b{display:block;font-size:22px;color:var(--brand);line-height:1.1}.evd small{font-size:11px;color:var(--mut)}.evb{flex:1}.evb small{display:block;color:var(--mut);font-size:12px}.evb p{margin:4px 0 0}.eva{display:flex;gap:6px}
.drop{border:2px dashed var(--line);border-radius:14px;padding:22px;display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:center;background:var(--soft)}.drop.on{border-color:var(--acc);background:light-dark(#eef2ff,#23264a)}.drop .cont{border:0;cursor:pointer;margin:0}
.prog{margin-top:10px;height:28px;border-radius:8px;background:var(--soft);position:relative;overflow:hidden}.prog i{position:absolute;inset:0 auto 0 0;background:light-dark(#c7d2fe,#3730a3);transition:width .2s}.prog span{position:relative;font-size:13px;line-height:28px;padding:0 10px}
.doc textarea{width:100%;margin-top:6px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);padding:10px;font:14px/1.45 ui-monospace,Consolas,monospace;font-weight:400}
.found .fr{display:grid;grid-template-columns:24px minmax(0,1fr) 150px 150px 110px;gap:8px;align-items:center;margin:6px 0}
@media(max-width:700px){.found .fr{grid-template-columns:24px 1fr 1fr}.found .fr .fi{grid-column:2/-1}}
.found select,.found input:not([type=checkbox]),input.fi{min-height:40px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--ink);padding:6px 8px;font-size:14px;width:100%}
.doc .err{color:#dc2626}
.refs{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:12px;margin:6px 0 10px}.refs span{color:var(--mut);font-weight:600}.refs a{padding:2px 9px;border-radius:999px;border:1px solid var(--line);color:var(--brand)!important;text-decoration:none;background:var(--card)}.refs a:hover{background:var(--soft)}

/* v15: nav restructure */
.ppills{display:flex;gap:6px;margin:0 0 8px}.ppills a{flex:1;text-align:center;text-decoration:none;font-size:13px;font-weight:600;color:#e0e2ff;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.16);border-radius:10px;padding:7px 4px}.ppills a:hover{background:rgba(255,255,255,.16)}.ppills a[aria-current=page]{background:rgba(255,255,255,.22);color:#fff}
.side-foot a.me .bdg{margin-left:auto}
.tabs{display:flex;gap:4px;flex-wrap:wrap;background:var(--soft);border-radius:12px;padding:4px;margin:0 0 14px;max-width:1000px}.tabs a{flex:1 1 auto;text-align:center;text-decoration:none;color:var(--ink);font-weight:600;font-size:14px;padding:9px 12px;border-radius:9px;display:flex;justify-content:center;gap:6px;align-items:center}.tabs a[aria-current=page]{background:var(--card);color:var(--brand);box-shadow:var(--shadow)}
.hsub{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}.hsub .ghostb{text-decoration:none;font-size:13px}
.bar2 .ghostb{text-decoration:none}
.doc a.cont,.hero a.cont{text-decoration:none}.doc a.cont{color:#fff!important}

/* v16: clean sidebar separators */
.ppills{padding-bottom:12px;border-bottom:1px solid rgba(255,255,255,.12);margin-bottom:8px}
.nav .mor{border-top:1px solid rgba(255,255,255,.12);margin-top:8px;padding-top:4px}.nav .mor button{all:unset;box-sizing:border-box;display:flex;justify-content:space-between;align-items:center;width:100%;min-height:48px;padding:6px 10px;cursor:pointer;color:#fff;font-weight:600;border-radius:8px}.nav .mor button:hover{background:rgba(255,255,255,.08)}.nav .mor button:focus-visible{outline:2px solid #fff;outline-offset:-2px}.nav .mor small{display:block;font-weight:400;font-size:12px;color:#a9c0da}.nav .mor i{font-style:normal;font-size:20px;line-height:1;transition:transform .15s;padding-right:6px}.nav .mor.open i{transform:rotate(90deg)}
.nav .grp{border-top:0!important;border-bottom:0!important}
.nav .grp+.grp{border-top:1px solid rgba(255,255,255,.09)!important}
.nav .sep{margin:16px 0 6px;padding:12px 10px 0;border-top:1px solid rgba(255,255,255,.12)}
.pform label{align-content:start}
.side-foot{border-top:1px solid rgba(255,255,255,.14)!important;box-shadow:0 -10px 18px rgba(20,16,60,.45);margin-top:16px!important}
aside .nav{padding-bottom:6px}

/* ===== classic theme (wins over everything above) ===== */
body{font-family:"Segoe UI",Roboto,Arial,"Liberation Sans",Helvetica,sans-serif;letter-spacing:0}
aside{background:#0b3d6e!important;color:#dbe6f3}
aside h1{color:#fff}aside .tag,.nav .sep,.gh small,.semtag a,.side-foot a.me small,.nav a small{color:#a9c0da!important}
.nav a,.gh button,.semtag,.side-foot a.me{color:#e6eef8!important}
.nav a:hover,.gh button:hover,.side-foot a.me:hover{background:rgba(255,255,255,.1)}
.nav a[aria-current=page],.side-foot a.me[aria-current=page]{background:rgba(255,255,255,.16)!important;color:#fff!important;box-shadow:inset 3px 0 0 #f59f6b!important}
.grp .lv2{border-left-color:rgba(255,255,255,.22)!important}
.side-foot{background:#0b3d6e!important;box-shadow:0 -8px 16px rgba(5,25,45,.45)!important}
.ppills a{color:#e6eef8;background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.2)}
.av{background:#d9480f}
.bdg{background:#f59f6b;color:#0b2540}
#acct button.pri,.modal button.pri,.cont{background:var(--navy)!important;border-color:var(--navy)!important;color:#fff!important}
.cont.alt{background:#1e7d46!important;border-color:#1e7d46!important}
.dl{background:var(--acc);box-shadow:none}
.card,.sc,.lbox,.tile,.pn a,.ov,.pgp,#menu,.ghost,.elx{border-radius:10px;box-shadow:var(--shadow)}
.card{border-top:1px solid var(--line)}
.secs a,.qk a,.scl a{color:var(--brand)}
.track{background:var(--line)!important}.track i,.sc .track i,.tile i,.pgp i b{background:var(--ok)!important}
.scp,.tile span,.cdl b{color:var(--brand)}
/* hero: plain card, like the classic overview */
.hero{background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important;box-shadow:var(--shadow)!important;border-radius:12px}
.hero h2{color:var(--ink)!important}.hero p{color:var(--mut)!important}
.ring{background:conic-gradient(var(--ok) calc(var(--p)*1%),var(--line) 0)!important}.ring b{background:var(--card)!important;color:var(--ink)}
.chips span{background:var(--soft)!important;color:var(--ink)!important}
.hero .cont{background:var(--navy)!important;color:#fff!important}
/* pages are always white paper, whatever the theme */
.doc{background:#fff!important;color:#1a1a1a!important;border:1px solid #d5dee8!important;border-radius:10px!important;box-shadow:0 1px 3px rgba(0,0,0,.12)!important;color-scheme:light;
  --ink:#1a1a1a;--bg:#f6f8fb;--card:#fff;--soft:#eef3f8;--line:#d3dfec;--mut:#566472;--brand:#0b3d6e}
.doc h2{color:#0b3d6e!important;border-bottom:2px solid #0b3d6e!important}
.doc h3{color:#0b3d6e!important;background:#eef3f8!important;border-left:4px solid #0b3d6e!important;border-radius:0!important}
.doc h3.unit{background:#0b3d6e!important;color:#fff!important;border-left:0!important}
.doc h4{color:#333!important;border-bottom:1px dashed #b9cbe0!important}
.doc .paper,.doc .syl,.doc .cinfo{background:#f4f7fb!important;border:1px solid #d3dfec!important;color:#333!important;border-radius:6px!important}
.doc .cinfo summary{color:#0b3d6e}
.doc th,.doc .syltab th{background:#e3ebf4!important;color:#1a1a1a!important}.doc th,.doc td{border-color:#c9d5e3!important}
.doc pre{background:#f7f7f7!important;color:#1a1a1a!important;border-color:#ddd!important}
.doc .small{color:#555!important}.doc .part{color:#0b3d6e!important}
.doc .fix{background:#fff4e5!important;color:#1a1a1a}.doc .ok{background:#eaf7ee!important;color:#1a1a1a}.doc .ref{background:#f3f0fa!important;color:#444}
.doc a{color:#0b3d6e}.doc a.cont{color:#fff!important}
.prac a,.refs a{background:#e8eef6!important;color:#0b3d6e!important;border-color:#d3dfec!important}
.doc .ptab tr.here td,.doc .elg label:has(input:checked),.doc .found .fr:has(input:checked){background:#eaf7ee}
.doc .ev,.doc .elg label{background:#fff}
.doc .al{background:#fff7ed;border-color:#fdba74}.doc .al.hot{background:#fef2f2;border-color:#fca5a5}.doc .al b{color:#c2410c}.doc .al.hot b{color:#b91c1c}
.doc .seg{background:#eef3f8}.doc .seg button[aria-checked=true]{background:#fff;color:#0b3d6e}
.doc .badge{background:#e8eef6;color:#0b3d6e}.doc .badge.on{background:#1e7d46;color:#fff}
.doc .drop{background:#f4f7fb;border-color:#b9cbe0}
.doc .ghostb{background:#f4f7fb;color:#1a1a1a;border-color:#d3dfec}
.tabs{background:var(--soft)}.tabs a{color:var(--ink)}.tabs a[aria-current=page]{background:var(--card);color:var(--brand);box-shadow:var(--shadow)}
.content input[type=checkbox]{border-color:#9aa9bb}
.doc input[type=checkbox]{background:#fff}
.lbox a,.lbox h3 a.small{color:var(--brand)!important}.lbox .cl small a{color:var(--brand)!important}

/* sidebar selection: one clear marker */
.nav a[aria-current=page],.side-foot a.me[aria-current=page]{position:relative;background:rgba(255,255,255,.13)!important;box-shadow:none!important;color:#fff!important;font-weight:600}
.nav a[aria-current=page]::before,.side-foot a.me[aria-current=page]::before{content:"";position:absolute;left:0;top:7px;bottom:7px;width:3px;border-radius:3px;background:#f59f6b}
.nav .lv2 a[aria-current=page]{padding-left:14px}
.gh a[data-own]{color:#fff!important}.gh a[data-own] small{color:#c9d8ea!important}
.grp.open .lv2{border-left-color:rgba(255,255,255,.18)!important}

/* subject header itself toggles; no separate arrow */
.gh button[data-tg]{display:none!important}.gh a{padding-right:10px}

/* sidebar: menu scrolls, profile stays at the bottom */
aside{display:flex!important;flex-direction:column;height:100vh;height:100dvh;overflow:hidden!important;padding:0!important}
.sscroll{flex:1 1 auto;min-height:0;overflow-y:auto;padding:16px 12px 12px;overscroll-behavior:contain;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.25) transparent}
.side-foot{position:static!important;flex:none;margin:0!important;padding:10px 12px calc(12px + env(safe-area-inset-bottom))!important;border-top:1px solid rgba(255,255,255,.14)!important;box-shadow:0 -6px 14px rgba(5,25,45,.35)!important}

/* brand + references */
.brand{display:flex;gap:10px;align-items:center;margin:0 0 12px}.brand .logo{width:38px;height:38px;border-radius:10px;background:#d9480f;color:#fff;font-weight:800;font-size:20px;display:grid;place-items:center;flex:none}
.brand b{display:block;color:#fff;font-size:20px;letter-spacing:.2px;line-height:1.1}.brand small{display:block;color:#a9c0da;font-size:12px}
.inst{background:#f4f7fb;border:1px solid #d3dfec;border-radius:6px;padding:8px 12px;font-size:14px;color:#333}
.vrefs{border:1px solid #d3dfec;border-radius:6px;padding:4px 16px 8px;margin:14px 0;background:#fbfcfe}.vrefs h4{margin:10px 0 4px;border:0!important}.vrefs li{margin:4px 0}.vrefs small{display:block;color:#566472;font-size:12px}
.urefs{font-size:13px;margin:4px 0 8px;color:#566472}.urefs a{display:inline-block;margin:2px 6px 2px 0;padding:2px 10px;border-radius:12px;background:#e8eef6;color:#0b3d6e!important;text-decoration:none;font-weight:600}

/* profile at the end of the menu, scrolls with it */
.sscroll{display:flex;flex-direction:column;padding-bottom:0!important}.sscroll .nav{flex:1 0 auto}
.sscroll .side-foot{margin:14px -12px 0!important;box-shadow:none!important;background:transparent!important;padding:10px 12px 14px!important}

/* nav pills: Home · Curriculum · Electives */
a.brand{text-decoration:none}
.ppills a[aria-current=page]{background:rgba(255,255,255,.2)!important;color:#fff!important;border-color:#f59f6b!important;box-shadow:inset 0 -2px 0 #f59f6b}
.ppills a{padding:7px 2px}
.nav>.grp:first-child{border-top:0!important}

.syncwarn{font-size:13px;color:var(--mut)}#acct:empty{display:none}
/* syllabus and notes tabs */
.doc .tlist{margin:4px 0 12px;padding-left:22px}.doc .tlist li{margin:3px 0}.doc .tlist a{text-decoration:none}.doc .tlist a:hover{text-decoration:underline}
.doc .tl-h{margin:8px 0 2px;color:#5a6b7d!important}
.doc .ntoc{background:#f4f7fb;border:1px solid #d3dfec;border-radius:6px;padding:8px 12px;margin:10px 0 4px}.doc .ntoc ol{margin:0;padding-left:20px}.doc .ntoc li{margin:3px 0}.doc .ntoc small{color:#5a6b7d}
.doc .topic pre{font-size:12.5px;line-height:1.4;max-height:none;overflow-x:auto;white-space:pre}
.doc .topic pre code{font-family:Consolas,"Liberation Mono","DejaVu Sans Mono",monospace}

.tbr{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.modesw{display:inline-flex;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--card)}
.modesw button{border:0;background:transparent;color:inherit;padding:8px 14px;font:inherit;font-size:14px;cursor:pointer;min-height:40px}
.modesw button[aria-checked=true]{background:#04AA6D;color:#fff;font-weight:600}
.doc .modesw{margin:4px 0 8px}
.qtools{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin:10px 0 6px}
.qtools .seg button[aria-pressed=true]{background:#04AA6D;color:#fff;border-color:#04AA6D}
.stl{display:inline-flex;gap:6px;align-items:center;font-size:14px}
.w3 .mh{margin:22px 0 8px;padding:8px 12px;background:color-mix(in srgb,#04AA6D 12%,var(--card));border-left:6px solid #04AA6D;border-radius:4px;font-size:17px}
.w3 .mh small{font-weight:400;color:var(--mut);margin-left:6px}
.qa{display:grid;grid-template-columns:28px 1fr;gap:6px;align-items:start;border:1px solid var(--line);border-radius:8px;margin:8px 0;padding:8px 10px;background:var(--card)}
.qa>input{margin-top:5px;width:18px;height:18px}
.qa.done{border-color:#04AA6D}.qa.done .qt{color:var(--mut)}
.qa summary{cursor:pointer;list-style:none;display:flex;flex-direction:column;gap:4px}
.qa summary::-webkit-details-marker{display:none}
.qa .qt{font-weight:600;font-size:16px;line-height:1.45}
.qa .qm{display:flex;flex-wrap:wrap;gap:6px;font-size:12px}
.qa .qm i{font-style:normal;padding:1px 8px;border-radius:10px;background:color-mix(in srgb,var(--mut) 14%,transparent)}
.qa .qm i.lk{background:color-mix(in srgb,#f59e0b 22%,transparent)}
.qa details[open] summary{padding-bottom:6px;border-bottom:1px solid var(--line);margin-bottom:8px}
.w3 .ans>p:first-child{background:color-mix(in srgb,#04AA6D 11%,var(--card));border-left:6px solid #04AA6D;padding:10px 14px;margin:6px 0 10px;border-radius:0 4px 4px 0}
.w3 .ans table{border-collapse:collapse;width:100%}.w3 .ans th{background:#04AA6D;color:#fff;text-align:left}
.w3 .ans td,.w3 .ans th{border:1px solid var(--line);padding:6px 10px}
.w3 .ans tbody tr:nth-child(even){background:color-mix(in srgb,var(--mut) 8%,transparent)}
.w3 .ans pre{background:color-mix(in srgb,var(--mut) 10%,var(--card));border-left:4px solid #04AA6D;padding:10px 12px;border-radius:0 4px 4px 0;overflow:auto}
.w3 .ans .diag,.doc .diag{margin:10px 0;padding:10px;border:1px solid var(--line);border-radius:6px;background:#fff;overflow:auto;text-align:center}
.doc .diag svg{max-width:100%;height:auto}
.prept td,.prept th{text-align:center}.prept td:first-child{text-align:left}
.stt{font-weight:600;font-size:13px;margin:0 0 6px;color:#1a365d}
.stk{display:flex;flex-direction:column;gap:3px;max-width:560px;margin:0 auto}
.stk .sr{display:flex;gap:3px}
.stk .sr>div{background:#e8f4fd;border:1.2px solid #2b6cb0;border-radius:4px;padding:6px 8px;font-size:13px;color:#1a202c;text-align:center}
.stk .sr:nth-child(even)>div{background:#e6fffa;border-color:#2c7a7b}
.doc .diag{page-break-inside:avoid}
.qa>details,.qa .ans{min-width:0;overflow-wrap:anywhere}.qa .ans td,.qa .ans th{overflow-wrap:normal}
@media (max-width:640px){.doc .d-dot svg{max-width:none;zoom:.78}.qa{grid-template-columns:24px 1fr;padding:8px}}
.uv{display:flex;gap:0;border-bottom:2px solid #04AA6D;margin:6px 0 12px}
.uv a{padding:10px 20px;text-decoration:none!important;color:inherit!important;font-weight:600;border-radius:8px 8px 0 0;min-height:44px;box-sizing:border-box}
.uv a[aria-current=page]{background:#04AA6D;color:#fff!important}.uv small{font-weight:400;opacity:.85}
.un .topic{border:1px solid var(--line);border-radius:8px;padding:4px 16px 12px;margin:16px 0;background:var(--card)}
.un .topic>h4{font-size:19px}
.un .topic>h4+p{background:color-mix(in srgb,#04AA6D 11%,var(--card));border-left:6px solid #04AA6D;padding:10px 14px;border-radius:0 4px 4px 0}
.un .tip{background:color-mix(in srgb,#f0b429 18%,var(--card));border-left:6px solid #f0b429;padding:10px 14px;border-radius:0 4px 4px 0}
.un .topic table{border-collapse:collapse}.un .topic th{background:#04AA6D!important;color:#fff!important;text-align:left}
.un .topic td,.un .topic th{border:1px solid var(--line);padding:6px 10px}.un .topic tbody tr:nth-child(even){background:color-mix(in srgb,var(--mut) 8%,transparent)}
.askd{font-size:14px;border-top:1px dashed var(--line);padding-top:10px}.askd span{display:inline-block;margin:2px 4px 2px 0;padding:2px 9px;border-radius:11px;background:color-mix(in srgb,var(--mut) 14%,transparent)}.askd a{display:inline-block;font-weight:600;padding:4px 0}
.sylx{margin:8px 0;font-size:14px}.sylx summary,.exq summary{cursor:pointer;padding:8px 0}
.mg{scroll-margin-top:70px}.mh a{font-weight:400;float:right}.alt{margin:6px 2px}
.qa .qm b{font-weight:600}.oth{font-size:14px;margin:0 0 8px;color:var(--mut)}.oth ul{margin:2px 0 0;padding-left:20px}
.exq{margin:22px 0 0;border-top:1px solid var(--line)}.exq>summary{font-weight:600}
.qa .qno{color:light-dark(#04794e,#5fd3a4);white-space:nowrap}.qpdf{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}
.cl .tpc{font-weight:600;margin-top:10px}.cl .sq{margin-left:26px}
@media (max-width:640px){.qtools .lw{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.qtools .seg button{min-width:48px}.un .topic{padding:2px 10px 10px}.uv a{flex:1;text-align:center;padding:10px 6px}}
.dlbox{border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:8px 0 12px;background:var(--card)}.dlbox div,.dlu{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 4px}
.dlx{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid #04AA6D;border-radius:8px;text-decoration:none!important;font-weight:600;font-size:14px;color:inherit!important}
.ab{font-weight:400;font-style:normal;color:var(--mut)}
.abk{font-size:14px;color:var(--mut);margin:2px 0 12px}
.doc .topic>h4{scroll-margin-top:70px}.doc .topic{scroll-margin-top:70px}
@media (max-width:640px){.doc .topic pre{font-size:11.5px}}
</style>
</body></html>'''
page = page.replace('</style>\n<script type="application/json"', '</style>\n<style>' + css + '</style>\n<script type="application/json"', 1)
import hashlib as _h, os as _o, json as _j0
page = page.replace('__TFACES__', open(W+'/tutors.json').read(), 1)
def _v(f): return _h.md5(open(f,'rb').read()).hexdigest()[:8] if _o.path.exists(f) else '0'
PACKV=_h.md5((_v(W+'/site/lessons-en.json')+_v(W+'/site/lessons-ta.json')).encode()).hexdigest()[:8]
AVV=_v(W+'/vendor_x/semora-avatar.js')
_pl=open(W+'/prepare_lessons.js').read(); _pl=_pl[_pl.index('  const TL = '):_pl.index('  const TAM = ')]
_acts=js(dict(l.rstrip('\n').split('|',1) for f in ('a1','a2','a3','a4') for l in open(W+'/acts/'+f+'.txt') if '|' in l))
_tj=open(W+'/tutor.js').read().replace('/*STORY*/',open(W+'/story.js').read().replace('/*ACTS*/',_acts).replace('/*CUES*/',js(dict(l.strip().split(' ',1) for l in open(W+'/acts/cues.txt') if l.strip()))).replace('/*STORIES*/',open(W+'/stories.json').read().replace('</','<\\/'))).replace('/*LIVE*/',open(W+'/live.js').read().replace('/*MEND*/',_pl)).replace('/*VOICE*/',open(W+'/voice.js').read()).replace('/*REVJS*/',open(W+'/revise.js').read().replace('/*REVISE*/',js(_j0.load(open(W+'/revise.json'))))).replace('/*PACKV*/',PACKV); _tj=re.sub(r"semora-avatar\.js\?v=\w+",'semora-avatar.js?v='+AVV,_tj)
_vj=open(W+'/video.js').read().replace('/*VIDEOS*/',open(W+'/videos.json').read())
page = page.replace('/*TUTOR*/', _vj+_tj+open(W+'/back.js').read(), 1).replace('</body></html>', '<style>'+open(W+'/tutor.css').read()+open(W+'/video.css').read()+open(W+'/story.css').read()+open(W+'/revise.css').read()+'</style></body></html>', 1)
OUTFILE=W + '/site/index.html'
open(OUTFILE, 'w').write(page)
print(len(page))
import time, json as _j
man={"name":"Semora - M.E. CSE study companion","short_name":"Semora","description":"Syllabus notes, checklist, CAT and assignment answers with PDFs for M.E. CSE at VMKVEC.","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#eef2f6","theme_color":"#0b3d6e",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
OUTD=os.path.dirname(OUTFILE)
open(os.path.join(OUTD,'manifest.webmanifest'),'w').write(_j.dumps(man,indent=1))
VER=time.strftime('%Y%m%d%H%M%S')
open(os.path.join(OUTD,'sw.js'),'w').write("""// Service worker for the M.E. CSE study portal. Version changes on every build.
const V='mecse-shell-%s';
const SHELL=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/maskable-512.png','icons/apple-touch-icon.png','icons/favicon.png'];
const MORE=['vendor/semora-avatar.js?v=__AVV__'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL).then(()=>Promise.all(MORE.map(u=>c.add(u).catch(()=>{})).concat(['lessons-en.json','lessons-ta.json'].map(async f=>{try{const r=await fetch(f,{cache:'no-cache'});if(r.ok)await(await caches.open('mecse-lessons')).put(new URL(f,location.href).pathname,r)}catch(x){}}))))))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('mecse-shell-')&&k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('message',e=>{if(e.data==='skip')self.skipWaiting()});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.endsWith('.pdf')){e.respondWith(caches.open('mecse-pdf').then(async c=>{try{const r=await fetch(e.request,{cache:'no-cache'});if(r.ok)c.put(e.request,r.clone());return r}catch(x){const hit=await c.match(e.request,{ignoreSearch:true});if(hit)return hit;throw x}}));return}
  if(e.request.mode==='navigate'){e.respondWith(fetch(e.request).then(r=>{if(r.ok&&/[/](index[.]html)?$/.test(u.pathname)){const cp=r.clone();caches.open(V).then(c=>c.put('index.html',cp))}return r}).catch(()=>caches.match('index.html')));return}
  if(/lessons-(en|ta)[.]json$/.test(u.pathname)&&e.request.cache!=='reload'){e.respondWith(caches.open('mecse-lessons').then(async c=>{const k=u.pathname,hit=await c.match(k);const net=fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok)c.put(k,r.clone());return r});if(hit){net.catch(()=>{});return hit}return net}));return}
  if(u.pathname.includes('/vendor/')){e.respondWith(caches.open('mecse-vendor').then(async c=>{const hit=await caches.match(e.request);if(hit)return hit;const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}));return}
  e.respondWith(caches.match(e.request).then(h=>h||fetch(e.request)));
});
""".replace("__AVV__",AVV).replace("__PACKV__",PACKV) % VER)
print('pwa files written', VER)
import shutil as _sh
_vd=os.path.join(OUTD,'vendor')
if os.path.isdir(os.path.join(W,'vendor_x')):
    _sh.rmtree(_vd,ignore_errors=True);_sh.copytree(os.path.join(W,'vendor_x'),_vd)
print('vendor copied')
