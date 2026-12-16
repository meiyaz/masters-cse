import os
import json, re
W = '/home/claude/work'
D = json.load(open(W + '/data3.json'))
css = open(W + '/site_style.css').read()
css = re.sub(r'@page[^}]*}', '', css)
css = re.sub(r'@media print[^}]*}\s*}', '', css)
blob = json.dumps(D).replace('<', '\\u003c')

page = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0b3d6e">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icons/favicon.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="ME CSE">
<title>M.E. CSE study portal — VMKVEC</title>
<meta name="claude:search" content="Study portal for M.E. Computer Science, chosen by semester. Each subject has its syllabus with unit-wise class notes for revision, a checklist that tracks revised topics and finished questions, and CAT and assignment papers with full answers, each downloadable as PDF. Looks like a course notes site with tabs and progress bars.">
<style>
:root{color-scheme:light dark;--bg:light-dark(#eef2f6,#0e1620);--ink:light-dark(#14202b,#e6edf3);--navy:#0b3d6e;--card:light-dark(#fff,#172330);--line:light-dark(#d5dee8,#2a3a4b);--mut:light-dark(#566472,#9fb0c0);--acc:#d9480f;--ok:#1e7d46}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",Roboto,Arial,"Liberation Sans",Helvetica,sans-serif;overflow-x:clip}
button,select,input{font:inherit}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style></head><body>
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
<aside id="side"><h1>M.E. CSE study portal</h1><p class="tag">VMKVEC — Vinayaka Mission's Kirupananda Variyar Engineering College, Salem</p><label for="sem">Semester</label><select id="sem"></select>
<input id="q" type="search" placeholder="Search topics and questions" aria-label="Search topics and questions" autocomplete="off">
<ul class="nav" id="nav"></ul></aside>
<main class="content">
<button id="menu" aria-controls="side" aria-expanded="false">☰ Subjects &amp; papers</button>
<div class="topbar"><div class="crumb" id="crumb"></div><div id="acct"></div></div>
<div class="bar" id="bar"><span class="pgp" id="pgp"></span><a class="dl" id="dl" href="#" download>Download PDF</a></div>
<div id="msg" role="status"></div>
<section id="view"></section>
<div class="bar" style="margin-top:18px"><a class="ghost" id="dlall" href="pdf/All_Papers.pdf" download>Everything in one PDF</a></div>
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
<script src="config.js"></script>
<script src="vendor/supabase-2.119.2.js"></script>
<script type="application/json" id="data">''' + blob + '''</script>
<script>
{
const D=JSON.parse(document.getElementById('data').textContent);
const $=id=>document.getElementById(id);
const sem=$('sem'),nav=$('nav'),view=$('view'),dl=$('dl'),pgp=$('pgp'),msg=$('msg'),bar=$('bar'),crumb=$('crumb'),side=$('side'),menu=$('menu');
const SEM=D.sems[0];
sem.innerHTML=D.sems.map(s=>`<option value="${s.id}">${s.name}</option>`).join('')+['II','III','IV'].map(r=>`<option disabled>Semester ${r} — not added yet</option>`).join('');
/* ---------- progress store: local cache + Supabase cloud sync ---------- */
const CK='mecse.state.v2';
let ST=(()=>{try{return JSON.parse(localStorage.getItem(CK))||null}catch(e){return null}})()||{t:{},ui:{}};
if(!ST.migrated){try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);
  if(k.startsWith('mecse.s1.')&&localStorage.getItem(k)==='1')ST.t[k.slice(9)]={v:1,ts:Date.now()};
  if(k.startsWith('mecse.ui.'))ST.ui[k.slice(9)]=JSON.parse(localStorage.getItem(k))}}catch(e){}ST.migrated=1}
const saveLocal=()=>{try{localStorage.setItem(CK,JSON.stringify(ST))}catch(e){}};saveLocal();
const store={get(k){const e=ST.t[k];return !!(e&&e.v)},set(k,v){ST.t[k]={v:v?1:0,ts:Date.now()};saveLocal();cloud.push()}};
const LS={get(k,d){return k in ST.ui?ST.ui[k]:d},set(k,v){ST.ui[k]=v;saveLocal();cloud.push(true)}};
const CFG=window.MECSE_CONFIG||{};
const cloud={sb:null,user:null,status:'off',timer:null,
  ok(){return !!(CFG.supabaseUrl&&CFG.supabaseAnonKey&&window.supabase&&!/claude|claudeusercontent/.test(location.hostname))},
  init(){if(!this.ok()){acct();return}
    this.sb=supabase.createClient(CFG.supabaseUrl,CFG.supabaseAnonKey,{auth:{persistSession:true,autoRefreshToken:true,detectSessionInUrl:true}});
    this.sb.auth.onAuthStateChange((ev,sess)=>{const u=sess&&sess.user;const changed=(u&&u.id)!==(this.user&&this.user.id);this.user=u||null;acct();if(u&&changed)this.pull();if(ev==='PASSWORD_RECOVERY')authModal('reset')});
    addEventListener('online',()=>this.pull());document.addEventListener('visibilitychange',()=>{if(!document.hidden)this.pull()});acct()},
  merge(remote){const r=remote||{t:{},ui:{}};let ch=false;
    for(const [k,e] of Object.entries(r.t||{})){const l=ST.t[k];if(!l||(e.ts||0)>(l.ts||0)){ST.t[k]=e;ch=true}}
    ST.ui=Object.assign({},r.ui||{},ST.ui);return ch},
  async pull(){if(!this.sb||!this.user)return;this.set('wait');
    const {data,error}=await this.sb.from('progress').select('data').eq('user_id',this.user.id).maybeSingle();
    if(error){this.set('err');return}
    const ch=this.merge(data&&data.data);saveLocal();if(ch)route(true);await this.write()},
  push(quiet){if(!this.sb||!this.user)return;clearTimeout(this.timer);if(!quiet)this.set('wait');this.timer=setTimeout(()=>this.write(),900)},
  async write(){if(!this.sb||!this.user)return;const {error}=await this.sb.from('progress').upsert({user_id:this.user.id,data:{t:ST.t,ui:ST.ui},updated_at:new Date().toISOString()});this.set(error?'err':'ok')},
  set(st){this.status=st;acct()}};
function acct(){const a=$('acct');if(!a)return;
  if(!cloud.ok()){a.innerHTML=`<span title="Progress is kept on this device. Cloud sync works on the GitHub Pages app once Supabase is configured."><span class="dot off"></span> Saved on this device</span>`;return}
  if(!cloud.user){a.innerHTML=`<span><span class="dot off"></span> Not synced</span><button class="pri" id="si">Sign in to sync</button>`;$('si').onclick=()=>authModal('in');return}
  const m={ok:['','Synced'],wait:['wait','Syncing…'],err:['off','Sync failed — will retry']}[cloud.status]||['wait','Syncing…'];
  a.innerHTML=`<span title="${cloud.user.email}"><span class="dot ${m[0]}"></span> ${m[1]} · ${cloud.user.email.replace(/</g,'&lt;')}</span><button id="so">Sign out</button>`;
  $('so').onclick=async()=>{await cloud.sb.auth.signOut();cloud.user=null;acct()}}
function authModal(mode){const w=document.createElement('div');w.className='modal';
  const T={in:['Sign in','Sync your ticks across phone and laptop.'],up:['Create account','Use any email; you will get a confirmation mail.'],forgot:['Reset password','We will email you a reset link.'],reset:['Set a new password','Enter your new password.']}[mode];
  w.innerHTML=`<form><h2>${T[0]}</h2><p>${T[1]}</p>${mode!=='reset'?'<input type="email" name="e" placeholder="Email" required autocomplete="email">':''}${mode==='in'||mode==='up'||mode==='reset'?`<input type="password" name="p" placeholder="Password (min 6 characters)" minlength="6" required autocomplete="${mode==='in'?'current-password':'new-password'}">`:''}
  <div class="err" id="ae"></div><div class="row"><button class="pri" type="submit">${T[0]}</button><button type="button" data-x>Cancel</button></div>
  ${mode==='in'?'<p><a href="#" data-m="up">Create an account</a> · <a href="#" data-m="forgot">Forgot password?</a></p>':mode==='up'||mode==='forgot'?'<p><a href="#" data-m="in">Back to sign in</a></p>':''}</form>`;
  document.body.appendChild(w);const f=w.querySelector('form'),er=w.querySelector('#ae');const close=()=>w.remove();
  w.querySelector('[data-x]').onclick=close;w.addEventListener('click',e=>{if(e.target===w)close();const m=e.target.closest('[data-m]');if(m){e.preventDefault();close();authModal(m.dataset.m)}});
  const fe=f.querySelector('input');if(fe)fe.focus();
  f.onsubmit=async e=>{e.preventDefault();er.textContent='Please wait…';const em=f.e&&f.e.value.trim(),pw=f.p&&f.p.value;const back=location.origin+location.pathname;let r;
    try{if(mode==='in')r=await cloud.sb.auth.signInWithPassword({email:em,password:pw});
      else if(mode==='up')r=await cloud.sb.auth.signUp({email:em,password:pw,options:{emailRedirectTo:back}});
      else if(mode==='forgot')r=await cloud.sb.auth.resetPasswordForEmail(em,{redirectTo:back});
      else r=await cloud.sb.auth.updateUser({password:pw});
      if(r.error){er.textContent=/fetch|network/i.test(r.error.message)?'Could not reach the sync server. Check your internet connection.':r.error.message;return}
      if(mode==='up'&&!r.data.session){er.textContent='Check your email and click the confirmation link, then sign in.';return}
      if(mode==='forgot'){er.textContent='Reset link sent. Check your email.';return}
      close()}catch(x){er.textContent='Could not reach the sync server. Check your connection.'}}}
let downloads=null;try{if(window.claude&&claude.use)claude.use('downloads').then(d=>{downloads=d}).catch(()=>{})}catch(e){}
const subj=sid=>SEM.subjects.find(s=>s.sid===sid);
const tkeys=s=>s.units.flatMap((u,ui)=>u.names.map((_,ti)=>`t:${s.sid}:${ui}:${ti}`));
const pkeys=p=>p.qs.map(q=>`q:${p.pid}:${q}`);
const qkeys=s=>s.papers.flatMap(pkeys);
const pct=ks=>{const n=ks.length,d=ks.filter(k=>store.get(k)).length;return [d,n,n?Math.round(100*d/n):0]};
const meter=(label,ks)=>{const [d,n,p]=pct(ks);return `<div class="meter">${label}: ${d}/${n} (${p}%)<div class="track"><i style="width:${p}%"></i></div></div>`};
const cell=ks=>{if(!ks.length)return '<td class="na">—</td>';const [d,n,p]=pct(ks);return `<td><div class="lv"><b>${p}%</b><span>${d}/${n}</span></div><div class="track"><i style="width:${p}%;background:${p===100?'#1e7d46':p>=50?'#2f7fbf':p>0?'#d9480f':'transparent'}"></i></div></td>`};
let pendingGo=null,cur='home';
let openG=new Set(LS.get('open',[]));
const seq=s=>[[s.sid+'-syllabus','Syllabus & notes'],...(s.papers.length?[[s.sid+'-checklist','Checklist']]:[[s.sid+'-checklist','Checklist']]),...s.papers.map(p=>[p.pid,p.label])];
const FLOW=SEM.subjects.flatMap(s=>seq(s).map(([h,l])=>({h,l,s})));
const ownerOf=h=>SEM.subjects.find(s=>h.startsWith(s.sid+'-'));
function drawNav(){
  const h=cur;const own=ownerOf(h);if(own)openG.add(own.sid);
  const [,,tp]=pct([...SEM.subjects.flatMap(tkeys),...SEM.subjects.flatMap(qkeys)]);
  let o=`<li><a href="#home" ${h==='home'?'aria-current="page"':''}>Overview <span class="pc">${tp}%</span></a></li><li class="sep">Subjects <span><button data-all="1">Expand all</button> · <button data-all="0">Collapse all</button></span></li>`;
  for(const s of SEM.subjects){const isOpen=openG.has(s.sid);const [,,sp]=pct([...tkeys(s),...qkeys(s)]);
    o+=`<li class="grp${isOpen?' open':''}"><div class="gh"><a href="#${s.sid}-syllabus" ${own===s&&h===s.sid+'-syllabus'?'aria-current="page"':''}><span>${s.abbr}<small>${s.name}</small></span><span class="pc">${sp}%</span></a><button data-tg="${s.sid}" aria-expanded="${isOpen}" aria-label="Show ${s.abbr} sections">›</button></div>`;
    o+='<ul class="nav lv2">'+seq(s).map(([k,l])=>{const p=s.papers.find(x=>x.pid===k);const ks=k.endsWith('-syllabus')?tkeys(s):p?pkeys(p):null;return `<li><a href="#${k}" ${k===h?'aria-current="page"':''}>${l}${ks?` <span class="pc">${pct(ks)[2]}%</span>`:''}</a></li>`}).join('')+'</ul></li>'}
  o+=`<li class="sep">Electives</li><li><a href="#electives" ${h==='electives'?'aria-current="page"':''}>Electives <span class="pc">to add</span></a></li>`;
  nav.innerHTML=o;LS.set('open',[...openG]);
}
nav.addEventListener('click',e=>{const t=e.target.closest('button[data-tg]');if(t){e.preventDefault();const id=t.dataset.tg;openG.has(id)?openG.delete(id):openG.add(id);LS.set('open',[...openG]);const g=t.closest('.grp');g.classList.toggle('open');t.setAttribute('aria-expanded',g.classList.contains('open'));return}
  const al=e.target.closest('button[data-all]');if(al){openG=al.dataset.all==='1'?new Set(SEM.subjects.map(s=>s.sid)):new Set();LS.set('open',[...openG]);drawNav()}});
function prevNext(){const i=FLOW.findIndex(f=>f.h===cur);if(i<0)return '';const p=FLOW[i-1],n=FLOW[i+1];
  return `<nav class="pn" aria-label="Previous and next">${p?`<a href="#${p.h}"><small>← Previous</small>${p.s.abbr} · ${p.l}</a>`:'<span></span>'}${n?`<a class="nx" href="#${n.h}"><small>Next →</small>${n.s.abbr} · ${n.l}</a>`:''}</nav>`}
let pgK=null,pgN='';function setPg(ks,noun){pgK=ks;pgN=noun;if(!ks){pgp.innerHTML='';return}const [d,n,p]=pct(ks);pgp.innerHTML=`<i><b style="width:${p}%"></b></i>${d} of ${n} ${noun} done`}
function setDl(href,name,label){if(!href){bar.style.display='none';return}bar.style.display='';dl.href=href;dl.dataset.f=name;dl.setAttribute('download',name);dl.textContent=label}
function wrapTables(){view.querySelectorAll('.doc table').forEach(t=>{if(t.parentNode.classList.contains('tbl'))return;const w=document.createElement('div');w.className='tbl';t.parentNode.insertBefore(w,t);w.appendChild(t)})}
const COLS=['CAT-I','CAT-II','Assignment I','Assignment II','Assignment III'];
function home(){setPg(null);
  crumb.textContent=SEM.name+' › Overview';setDl('pdf/All_Papers.pdf','ME_CSE_Sem1_All.pdf','Download everything (PDF)');
  const allT=SEM.subjects.flatMap(tkeys),allQ=SEM.subjects.flatMap(qkeys);const [d,n,p]=pct([...allT,...allQ]);
  const th=SEM.subjects.filter(s=>s.kind==='theory'),labs=SEM.subjects.filter(s=>s.kind==='lab');
  const last=LS.get('last',null),lf=last&&FLOW.find(f=>f.h===last);let h=`<div class="hero"><h2>${p}% of Semester I done</h2><p>${d} of ${n} checklist items ticked · topics ${pct(allT)[2]}% · questions ${pct(allQ)[2]}% · ${cloud.user?'synced to your account':'saved on this device — sign in to sync'}</p>${lf?`<a class="cont" href="#${lf.h}">Continue: ${lf.s.abbr} · ${lf.l} →</a>`:`<a class="cont" href="#${FLOW[0].h}">Start with ${FLOW[0].s.abbr} syllabus →</a>`}</div>`;
  h+=`<div class="ov"><table class="lvl"><thead><tr><th>Subject</th>${COLS.map(c=>`<th>${c.replace('Assignment','Asg')}</th>`).join('')}<th>Topics revised</th><th>All questions</th></tr></thead><tbody>`;
  for(const s of th){const pp=l=>s.papers.find(x=>x.label===l);
    h+=`<tr><th scope="row"><a href="#${s.sid}-checklist">${s.abbr}</a><small>${s.name}</small><span class="secs">${seq(s).map(([k,l])=>`<a href="#${k}">${l.replace('Assignment','Asg').replace('Syllabus & notes','Notes')}</a>`).join('')}</span></th>${COLS.map(c=>{const x=pp(c);return x?cell(pkeys(x)).replace('<td>',`<td data-l="${c}">`):'<td class="na">—</td>'}).join('')}${cell(tkeys(s)).replace('<td>','<td data-l="Topics">')}${cell(qkeys(s)).replace('<td>','<td data-l="Questions">')}</tr>`}
  h+=`<tr class="tot"><th scope="row">All theory</th>${COLS.map(c=>cell(th.flatMap(s=>{const x=s.papers.find(y=>y.label===c);return x?pkeys(x):[]})).replace('<td>',`<td data-l="${c}">`)).join('')}${cell(th.flatMap(tkeys)).replace('<td>','<td data-l="Topics">')}${cell(th.flatMap(qkeys)).replace('<td>','<td data-l="Questions">')}</tr></tbody></table></div>`;
  h+=`<h3 class="sub">Labs</h3><div class="grid">`+labs.map(s=>`<a class="card" href="#${s.sid}-syllabus"><h3>${s.name}</h3><p class="c">${s.code}</p>${meter('Experiments done',tkeys(s))}</a>`).join('')+'</div>';
  h+=`<a class="elx" href="#electives" style="display:block;text-decoration:none;color:inherit"><h3>Electives</h3><p>Not added yet. Send the elective syllabus and they will appear here with notes, checklist and papers.</p></a>`;
  h+=`<p class="small key">Bar colours: <span style="color:#d9480f">started</span> · <span style="color:#2f7fbf">half way</span> · <span style="color:#1e7d46">complete</span>. Tick questions on each paper page, or tick topics on the Syllabus &amp; notes and Checklist pages.</p>`;
  view.innerHTML=h;
}
function syllabus(s){
  crumb.textContent=`${SEM.name} › ${s.name} › Syllabus & notes`;setDl('pdf/'+s.sylpdf,s.sylpdf,'Download '+s.abbr+' syllabus & notes (PDF)');
  view.innerHTML=`<article class="doc">${D.syl[s.sid]}</article>`+prevNext();setPg(tkeys(s),s.kind==='lab'?'experiments':'topics');
  view.querySelectorAll('.topic').forEach((t,i)=>t.id='tp-'+i);view.querySelectorAll('input.tk').forEach(c=>{const k='t:'+c.dataset.k;c.dataset.k=k;c.checked=store.get(k);c.closest('.topic').classList.toggle('done',c.checked)});
  wrapTables();
}
function checklist(s){setPg(null);
  crumb.textContent=`${SEM.name} › ${s.name} › Checklist`;setDl(null);
  let h=`<article class="doc cl"><h2>${s.name} — checklist</h2>${meter(s.kind==='lab'?'Experiments done':'Topics revised',tkeys(s))}${s.papers.length?meter('Questions answered',qkeys(s)):''}`;
  s.units.forEach((u,ui)=>{h+=`<h3>${s.kind==='lab'?'':'Unit '+(ui+1)+': '}${u.title}</h3>`+u.names.map((n,ti)=>`<label><input type="checkbox" data-k="t:${s.sid}:${ui}:${ti}">${n}</label>`).join('')});
  if(s.papers.length){h+='<h3>Papers — tick each question you have written or revised</h3>';
    s.papers.forEach(p=>{h+=`<p style="margin:10px 0 0"><b>${p.label}</b> · ${pct(pkeys(p))[2]}% · <a href="#${p.pid}">open paper</a></p><div class="pp">`+p.qs.map(q=>`<label><input type="checkbox" data-k="q:${p.pid}:${q}">${q.replace(/^A\d |^A-I+ /,'')}</label>`).join('')+'</div>'})}
  h+=`<p><button class="reset" id="reset">Clear ticks for ${s.abbr}</button></p></article>`+prevNext();
  view.innerHTML=h;view.querySelectorAll('input[data-k]').forEach(c=>c.checked=store.get(c.dataset.k));
  $('reset').onclick=e=>{const b=e.currentTarget;if(b.dataset.c){[...tkeys(s),...qkeys(s)].forEach(k=>store.set(k,false));route()}else{b.dataset.c='1';b.textContent='Click again to clear all '+s.abbr+' ticks'}};
}
function paper(s,p){
  crumb.textContent=`${SEM.name} › ${s.name} › ${p.label}`;setDl('pdf/'+p.pdf,p.pdf,'Download '+s.abbr+' '+p.label+' (PDF)');
  view.innerHTML=`<article class="doc">${D.papers[p.pid]}</article>`+prevNext();setPg(pkeys(p),'questions');
  view.querySelectorAll('.doc h3[data-q]').forEach(h=>{const k='q:'+p.pid+':'+h.dataset.q;const c=document.createElement('input');c.type='checkbox';c.dataset.k=k;c.setAttribute('aria-label','Mark answered');c.checked=store.get(k);h.prepend(c)});
  wrapTables();
}
function route(keep){
  const h=location.hash.slice(1)||'home';cur=h;msg.textContent='';side.classList.remove('open');menu.setAttribute('aria-expanded','false');
  if(h==='electives'){setPg(null);crumb.textContent=SEM.name+' › Electives';setDl(null);view.innerHTML=`<article class="doc"><h2>Electives</h2><p>No elective courses are in the syllabus file that was provided (it lists the 6 core theory courses and 2 labs of Semester I).</p><p>When you get your elective list or syllabus, share it and each elective will be added here like the other subjects: unit notes, checklist, CAT and assignment answers, and PDFs.</p></article>`}
  else if(h==='home')home();
  else{const m=h.match(/^([a-z]+)-(syllabus|checklist)$/);
    if(m&&subj(m[1])){m[2]==='syllabus'?syllabus(subj(m[1])):checklist(subj(m[1]))}
    else{let f=null;for(const s of SEM.subjects)for(const p of s.papers)if(p.pid===h)f=[s,p];if(f)paper(...f);else{cur='home';home()}}}
  if(FLOW.some(f=>f.h===cur))LS.set('last',cur);
  drawNav();
  if(keep)return;
  if(pendingGo){const el=document.getElementById(pendingGo);pendingGo=null;if(el){el.scrollIntoView();return}}
  window.scrollTo(0,0);
}
menu.addEventListener('click',()=>{const o=side.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
document.addEventListener('click',e=>{const a=e.target.closest('a[data-go]');if(a){pendingGo=a.dataset.go;if(location.hash==='#'+a.getAttribute('href').slice(1)){e.preventDefault();route()}}});
document.addEventListener('change',e=>{const c=e.target;if(c.matches('input[type=checkbox][data-k]')){store.set(c.dataset.k,c.checked);const t=c.closest('.topic');if(t)t.classList.toggle('done',c.checked);
  if(view.querySelector('.cl')){const y=scrollY;route(true);scrollTo(0,y)}else{drawNav();setPg(pgK,pgN)}}});
async function save(a,name,e){if(!downloads)return;e.preventDefault();msg.textContent='Preparing '+name+'…';
  try{const r=await fetch(a.getAttribute('href'));const b=await r.blob();await downloads.save({filename:name,data:b});msg.textContent='Saved '+name+'.'}
  catch(err){msg.textContent=err&&err.code==='declined'?'Download cancelled.':'Could not save here; opening the file instead.';if(!err||err.code!=='declined')window.open(a.href,'_blank')}}
dl.addEventListener('click',e=>save(dl,dl.dataset.f,e));
$('dlall').addEventListener('click',e=>save($('dlall'),'ME_CSE_Sem1_All.pdf',e));
window.addEventListener('hashchange',()=>route());route();
/* ---------- search ---------- */
const IDX=[];
SEM.subjects.forEach(s=>{let i=0;s.units.forEach((u,ui)=>u.names.forEach(n=>{IDX.push({t:n,sub:s.abbr+' · '+(s.kind==='lab'?'Lab':'Unit '+(ui+1))+' · notes',h:s.sid+'-syllabus',go:'tp-'+(i++)})}))});
{const dp=new DOMParser();for(const s of SEM.subjects)for(const p of s.papers){const d=dp.parseFromString(D.papers[p.pid],'text/html');d.querySelectorAll('h3[data-q]').forEach(h=>IDX.push({t:h.textContent.replace(/\s+/g,' ').trim(),sub:s.abbr+' · '+p.label,h:p.pid,go:h.id}))}}
const qi=$('q');let qt=null;
const esc=x=>x.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function search(q){const w=q.toLowerCase().split(/\s+/).filter(Boolean);const r=IDX.filter(x=>{const t=(x.t+' '+x.sub).toLowerCase();return w.every(k=>t.includes(k))}).slice(0,60);
  setPg(null);setDl(null);crumb.textContent=`Search: “${q}” — ${r.length}${r.length===60?'+':''} results`;
  const hl=t=>{let o='',i=0;const lt=t.toLowerCase();while(i<t.length){let hit=null;for(const k of w)if(lt.startsWith(k,i)&&(!hit||k.length>hit.length))hit=k;if(hit){o+='<mark>'+esc(t.substr(i,hit.length))+'</mark>';i+=hit.length}else{o+=esc(t[i]);i++}}return o};
  view.innerHTML=r.length?`<div class="res">${r.map(x=>`<a href="#${x.h}" data-go="${x.go}"><small>${esc(x.sub)}</small>${hl(x.t)}</a>`).join('')}</div>`:'<p>No matches. Try fewer or different words.</p>'}
qi.addEventListener('input',()=>{clearTimeout(qt);qt=setTimeout(()=>{const q=qi.value.trim();if(q.length>=2)search(q);else route(true)},180)});
document.addEventListener('click',e=>{if(e.target.closest('.res a')){qi.value=''}},true);

/* ---------- PWA: install, offline, updates (works when served from GitHub Pages) ---------- */
if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')&&!/claude|claudeusercontent/.test(location.hostname)){
  try{navigator.serviceWorker.register('sw.js').then(reg=>{
    const ask=w=>{const t=document.createElement('div');t.className='toast';t.innerHTML='A new version is available <button>Reload</button>';t.querySelector('button').onclick=()=>{w.postMessage('skip');};document.body.appendChild(t)};
    if(reg.waiting&&navigator.serviceWorker.controller)ask(reg.waiting);
    reg.addEventListener('updatefound',()=>{const w=reg.installing;w&&w.addEventListener('statechange',()=>{if(w.state==='installed'&&navigator.serviceWorker.controller)ask(w)})});
  }).catch(()=>{});
  let reloaded=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(!reloaded){reloaded=true;location.reload()}});}catch(e){}
}
cloud.init();

}
</script>
</body></html>'''
page = page.replace('</style>\n<script type="application/json"', '</style>\n<style>' + css + '</style>\n<script type="application/json"', 1)
OUTFILE=W + '/site/index.html'
open(OUTFILE, 'w').write(page)
print(len(page))
import time, json as _j
man={"name":"M.E. CSE study portal — VMKVEC","short_name":"ME CSE","description":"Syllabus notes, checklist, CAT and assignment answers with PDFs for M.E. CSE at VMKVEC.","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#eef2f6","theme_color":"#0b3d6e",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
OUTD=os.path.dirname(OUTFILE)
open(os.path.join(OUTD,'manifest.webmanifest'),'w').write(_j.dumps(man,indent=1))
VER=time.strftime('%Y%m%d%H%M%S')
open(os.path.join(OUTD,'sw.js'),'w').write("""// Service worker for the M.E. CSE study portal. Version changes on every build.
const V='mecse-shell-%s';
const SHELL=['./','index.html','manifest.webmanifest','config.js','vendor/supabase-2.119.2.js','icons/icon-192.png','icons/icon-512.png','icons/maskable-512.png','icons/apple-touch-icon.png','icons/favicon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('mecse-shell-')&&k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('message',e=>{if(e.data==='skip')self.skipWaiting()});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(u.pathname.endsWith('.pdf')){e.respondWith(caches.open('mecse-pdf').then(async c=>{const hit=await c.match(e.request,{ignoreSearch:true});if(hit)return hit;const r=await fetch(e.request);if(r.ok)c.put(e.request,r.clone());return r}));return}
  if(u.pathname.endsWith('config.js')){e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(V).then(c=>c.put('config.js',cp));return r}).catch(()=>caches.match('config.js')));return}
  if(e.request.mode==='navigate'){e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(V).then(c=>c.put('index.html',cp));return r}).catch(()=>caches.match('index.html')));return}
  e.respondWith(caches.match(e.request).then(h=>h||fetch(e.request)));
});
""" % VER)
print('pwa files written', VER)
import shutil
os.makedirs(os.path.join(OUTD,'vendor'),exist_ok=True)
VEND=os.path.join(W,'vendor','supabase-2.119.2.js') if os.path.exists(os.path.join(W,'vendor','supabase-2.119.2.js')) else '/tmp/sb/package/dist/umd/supabase.js'
shutil.copy(VEND,os.path.join(OUTD,'vendor','supabase-2.119.2.js'))
cfgp=os.path.join(OUTD,'config.js')
if not os.path.exists(cfgp):
    open(cfgp,'w').write("""// Supabase settings for cloud sync. Fill these in from Supabase: Project Settings > API.
// The anon (public) key is safe to publish: row-level security keeps each user's data private.
window.MECSE_CONFIG = {
  supabaseUrl: '',      // e.g. 'https://abcd1234.supabase.co'
  supabaseAnonKey: ''   // the 'anon public' key
};
""")
