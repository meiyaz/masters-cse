/* ---------- quick revision: one unit, or all units of a subject ----------
   Semora goes topic by topic: the key points on the screen, two or three sentences by voice, then short questions.
   It uses the same player as the stories, so pause, next, back and "just talk" work the same way.
   Every line is ready-made (revise.json), in English and Tamil; a topic without one is taken from its notes. */
const REV=/*REVISE*/;
let RVB={};
/* the lines live in the app's database: each device takes them once in the background and then works without internet */
let rvGot=null;const rvUse=o=>{Object.assign(REV,o);RVB={};const b=panel&&panel.querySelector('.trv .trb'),q=panel&&panel.querySelector('.trv select');if(b&&q)b.innerHTML=rvBtns(subjOf(q.value))};
const rvLoad=()=>rvGot||(rvGot=(async()=>{const m=await idb((d,ok)=>{const g=d.transaction('l').objectStore('l').get('rev');g.onerror=()=>ok();g.onsuccess=()=>ok(g.result)}),n=m?Object.keys(m).length:0;if(n)rvUse(m);if(!DBC.ok()||!DBC.user||navigator.onLine===false)return;
  if(location.hostname==='localhost'&&n>99)return cloudPut('rev',m);const j=await cloudNew('rev',n>0);if(j){rvUse(j);await idbPut('rev',Object.assign({},m,j))}})().catch(()=>{rvGot=null}));
setTimeout(rvLoad,2500);
/* what is said and shown for one topic */
function rvTopic(s,ui,ti){const k=s.sid+':'+ui+':'+ti;if(RVB[k])return RVB[k];const r=REV[k],o={k:'rev',key:k,vk:'rv.'+k,cap:s.units[ui].names[ti].replace(/^\d+[a-z]?\. /,''),ui,ti,asked:((s.units[ui].links||[])[ti]||[]).length};
  if(r)Object.assign(o,{pts:r.p,f:r.f||'',en:r.en,ta:r.ta||r.en,q:r.q,a:r.a,qt:r.qt||r.q,at:r.at||r.a});
  else{const e=notesEl(s,ui,ti);let p=[],t='';if(e){const c=e.cloneNode(true);c.querySelectorAll('h4,.diag,pre,table,.ab,input,.prac').forEach(x=>x.remove());p=[...c.querySelectorAll('strong')].map(x=>x.textContent.replace(/[.:]\s*$/,'').trim()).filter((x,i,a)=>x.length>2&&x.length<64&&!/^(exam tip|example|aim|program|viva|note|how to run|sample output|algorithm|concept)/i.test(x)&&a.indexOf(x)===i).slice(0,4);
      t=[...c.querySelectorAll('p')].map(x=>x.textContent.replace(/\s+/g,' ').trim()).filter(x=>x.length>40&&!/^exam tip/i.test(x)).slice(0,2).join(' ');t=((t.match(/[^.!?]+[.!?]+(?=\s|$)/g)||[t]).slice(0,3).join('')).trim().slice(0,340)}
    Object.assign(o,{pts:p,f:'',en:t||o.cap+'.',ta:t||o.cap+'.'})}
  return RVB[k]=o}
/* all scenes of one unit, or of the whole subject */
function rvList(s,ui){const lab=s.kind==='lab',us=ui===null?s.units.map((_,i)=>i):[ui],l=[],nq=ui===null&&!lab?2:3;
  us.forEach(u=>{const U=s.units[u],n=U.names.length;if(!lab)l.push({k:'runit',vk:`rv.${s.sid}:${u}`,ui:u,cap:'Unit '+(u+1)+': '+U.title,n,names:U.names,abbr:s.abbr,
      en:`Unit ${u+1}, ${U.title}. It has ${n} topics. Let us revise them one by one.`,ta:`Unit ${u+1}, ${U.title}. இதுல ${n} topics இருக்கு. ஒண்ணு ஒண்ணா revise பண்ணலாம்.`});
    const T=U.names.map((_,i)=>rvTopic(s,u,i));T.forEach((t,i)=>l.push(Object.assign({},t,{no:i+1,of:n,lab})));
    /* questions from the topics asked most in the papers, but in the order of the unit */
    T.filter(t=>t.q&&t.a).map(t=>t).sort((a,b)=>b.asked-a.asked||(vh(a.key)<vh(b.key)?-1:1)).slice(0,nq).sort((a,b)=>a.ti-b.ti).forEach((t,i)=>{const c={key:t.key,ui:u,ti:t.ti,no:i+1};
      l.push(Object.assign({k:'rask',vk:'rv.'+t.key+':q',cap:'Quick question '+(i+1),en:t.q,ta:t.qt,ans:t,hold:5200},c),Object.assign({k:'rans',vk:'rv.'+t.key+':a',cap:t.cap,en:t.a,ta:t.at,ask:t},c))})});
  return l}
Object.assign(DR,{
 runit(s,o){o.innerHTML=`<div class="s-rv"><em>${esc(s.abbr)}</em><h4>${esc(s.cap)}</h4><ol>${s.names.map(n=>`<li>${esc(n)}</li>`).join('')}</ol></div>`;return[]},
 rev(s,o){o.innerHTML=`<div class="s-rv"><em>${s.lab?'Experiment':'Unit '+(s.ui+1)+' ·'} ${s.no} of ${s.of}${s.asked?` <b>asked ${s.asked>1?s.asked+' times':'once'}</b>`:''}</em><h4>${esc(s.cap)}</h4>${s.pts.map(p=>`<p class="hid">${esc(p)}</p>`).join('')}${s.f?`<div class="f hid">${esc(s.f)}</div>`:''}</div>`;return[...o.querySelectorAll('.hid')].map(e=>()=>e.classList.add('in'))},
 rask(s,o){o.innerHTML=`<div class="s-rv rq"><em>${tr('Quick question','சின்ன கேள்வி')} ${s.no}</em><h4>${esc(tr(s.en,s.ta))}</h4><p class="th">${tr('Think, or say the answer','யோசிங்க, இல்லனா பதில் சொல்லுங்க')}</p></div>`;return[]},
 rans(s,o){o.innerHTML=`<div class="s-rv rq an"><em>${tr('Answer','பதில்')}</em><p class="q">${esc(tr(s.ask.q,s.ask.qt))}</p><h4>${esc(tr(s.en,s.ta))}</h4></div>`;return[]}});
/* the lesson object of a revision. Its text is always the notes of the topic on the screen, so a doubt gets the right answer. */
function rvLesson(sid,ui){const s=subjOf(sid);if(!s)return null;const l=rvList(s,ui);if(!l.length)return null;const lab=s.kind==='lab';let c='',t=null;
  const n={key:'rv:'+sid+':'+(ui===null?'all':ui),title:s.abbr+' · '+(ui===null?tr(lab?'All experiments':'All units',lab?'எல்லா experiments':'எல்லா units'):'Unit '+(ui+1))+' · '+tr('Revision','Revision'),subject:s.name,figs:[],qs:[],rv:l,sid,ui,
    names:ui===null&&!lab?s.units.map((u,i)=>'Unit '+(i+1)+': '+u.title):s.units[ui||0].names,
    /* scene of a plan entry, and plan entry of a scene */
    at:i=>l.findIndex(x=>ui===null&&!lab?x.ui===i:x.k==='rev'&&x.ti===i),of:i=>{const x=l[i]||l[0];return ui===null&&!lab?x.ui:x.ti||0},
    get now(){let i=Math.min(sto.i,l.length-1);while(i<l.length-1&&!l[i].key)i++;return l[i].key||l[1].key},
    get top(){const k=n.now;if(k!==c){c=k;t=byTopic(...k.split(':'))||{text:'',title:'',where:''}}return t},
    get text(){return n.top.text},get where(){return 'Quick revision. On the screen now: '+n.top.title+' ('+n.top.where+')'}};
  return n}
/* the same things the prepared lessons give, for the chat after or between the scenes */
function rvPack(){const l=L.rv,P=k=>(PACK[lang]||{})[k]||(PACK.en||{})[k],lk=k=>k.replace(/^(\w+):(\d+):(\d+)$/,'$1:n-$2-$3'),p=P(lk(L.now))||{s:[{}]},T=l.filter(x=>x.k==='rev');
  const cur=l.find(x=>x.k==='rev'&&x.key===L.now)||T[0];
  return {p:L.names,s:L.names.map((_,i)=>{const x=i===S.cur?cur:T.find(y=>L.of(l.indexOf(y))===i)||cur;return {t:stLine(x),f:x.f,k:x.pts.join('; '),m:p.s[0].m,e:(p.s[1]||p.s[0]).e}}),q:T.filter(x=>x.q).map(x=>({q:tr(x.q,x.qt),a:tr(x.a,x.at)})),x:p.x||''}}
function rvOpen(sid,ui,from){rvLoad();const n=rvLesson(sid,ui);if(!n)return false;if(busy){stopNow();setTimeout(()=>rvOpen(sid,ui,from),60);return true}hush();aud();if(!panel)make();stLeave();sto.res=null;picking=false;L=n;failed=null;sto.i=from||0;
  try{if(!tts&&window.speechSynthesis&&loud()){speechSynthesis.getVoices();const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}}catch(e){}
  fresh();S.plan=n.names.slice();show();note('');stopRec();packLoad(lang);packLoad('en');if(LV.on)liveQuiet();LS.set('rvsub',sid);stPlay(Math.min(from||0,n.rv.length-1));return true}
/* the place is kept, so a revision can be continued later */
function rvScene(i){S.cur=L.of(i);S.at=i;S.of=L.rv.length;const x=L.rv[i];S.ask=x.k==='rask'?{q:tr(x.en,x.ta),a:tr(x.ans.a,x.ans.at)}:null;save();rvBar(i)}
function rvBar(i){if(L.ui!==null||L.rv.length<24)return;const b=[...panel.querySelectorAll('.stbar i')];b.forEach((e,u)=>{const a=L.at(u),z=u+1<b.length?L.at(u+1):L.rv.length,p=Math.max(0,Math.min(1,(i-a+1)/(z-a)));e.className='rvp';e.style.setProperty('--w',(i<a?0:p*100)+'%')})}
/* after a doubt or an answer, go on with the next new thing */
const rvNext=i=>{const x=L.rv[i];return Math.min(L.rv.length-1,x&&x.k==='rask'?i+2:i)};
function rvEnd(){const s=subjOf(L.sid),t=L.ui===null?tr(`That was the whole of ${s.name}.`,`${s.name} முழுசும் revise பண்ணிட்டோம்.`):tr(`That was Unit ${L.ui+1}, ${s.units[L.ui].title}.`,`Unit ${L.ui+1} முடிஞ்சுது.`),q=tr(' Shall I ask you some questions now?',' இப்போ சில கேள்வி கேக்கட்டுமா?');
  stLeave();S.fin=1;S.at=0;S.ask=null;S.cur=S.plan.length-1;S.log.push({r:'a',t:t+q,s:S.cur});save();draw();if(LV.on)liveSend('The revision on the screen has ended. In one short sentence ask me whether to have a few questions.');else if(conv)speak(t+q);else setMode('')}
function rvChips(){const s=subjOf(L.sid),nu=L.ui!==null&&s.units[L.ui+1];return [...(sto.res&&sto.res.k===L.key&&!S.fin?[['next',tr('Continue revision','Revision-ஐ தொடரு'),1]]:[]),['quiz',tr('Quiz me','Quiz கேளுங்க'),!!S.fin],...(nu&&S.fin?[['rvnu',tr('Revise Unit '+(L.ui+2),'Unit '+(L.ui+2)+' revise')]]:[]),['simple',tr('Simpler','எளிமையா')],['example',tr('Example','உதாரணம்')],['full',tr('Explain this topic fully','இந்த topic முழுசா')],['again',tr('Revise again','திரும்ப revise')]]}
T.full=()=>{const k=L.now||'';if(L.rv)open(byTopic(...k.split(':')))};
T.rvnu=()=>rvOpen(L.sid,L.ui+1);
T.runit=()=>{const m=/^(\w+):n-(\d+)-/.exec(L.key);if(m)rvOpen(m[1],subjOf(m[1]).kind==='lab'?null:+m[2])};
/* "revise unit 2", "revise all units of CNM", "unit 3 revision", typed or spoken, in English or Tamil */
const RVW=/\b(revise|revision|revising|recap|quick review)\b|ரிவைஸ்|ரிவிஷன்|ரிவிசன்|ரிவிஸன்/i,UW={one:1,two:2,three:3,four:4,five:5,first:1,second:2,third:3,fourth:4,fifth:5,last:5,i:1,ii:2,iii:3,iv:4,v:5,ஒண்ணு:1,ஒன்னு:1,ஒன்று:1,ஒன்:1,ரெண்டு:2,இரண்டு:2,டூ:2,மூணு:3,மூன்று:3,த்ரீ:3,நாலு:4,நான்கு:4,ஃபோர்:4,அஞ்சு:5,ஐந்து:5,ஃபைவ்:5};
function rvSub(t){const n=' '+nt(t)+' ';for(const s of SEM.subjects){const a=nt(s.abbr);if(a==='or'?/\bOR\b/.test(t):n.includes(' '+a+' ')&&!(s.kind!=='lab'&&n.includes(' '+a+' lab ')))return s}
  let b=null,h=0;SEM.subjects.forEach(s=>{const w=nt(s.name).split(' ').filter(x=>x.length>2&&x!=='and'&&x!=='the'),k=w.filter(x=>n.includes(' '+x.replace(/s$/,''))).length/w.length*(s.kind==='lab'&&!/ lab/.test(n)?.6:1);if(k>h){h=k;b=s}});return h>=.5?b:null}
function rvCmd(t){if(!RVW.test(t)||t.split(/\s+/).length>12)return null;const n=nt(t);const own=L&&!picking&&subjOf((L.sid||L.key.split(':')[0])),s=rvSub(t)||own||ownerOf(cur)||subjOf(LS.get('rvsub',''));
  let m=/(?:unit|units|யூனிட்|chapter)\s*(?:number |no )?([a-z]+|[\u0B80-\u0BFF]+|\d)(?= |$)/.exec(n),u=m&&(UW[m[1]]||+m[1]);if(!u){m=/(\d|first|second|third|fourth|fifth|last)(?:st|nd|rd|th)? (?:unit|chapter|யூனிட்)/.exec(n);u=m&&(UW[m[1]]||+m[1])}
  if(!s)return {pick:1};if(s.kind==='lab')return {sid:s.sid,ui:null};if(u&&s.units[u-1])return {sid:s.sid,ui:u-1};
  if(/\b(all|whole|full|entire|everything|complete|every)\b|எல்லா|முழு|மொத்த|ஆல்/.test(n)||rvSub(t))return {sid:s.sid,ui:null};
  const k=L&&!picking?(L.rv?L.now:L.key).match(/:(?:n-)?(\d+)[-:]/):(cur.match(/-u(\d)/)?[0,+cur.match(/-u(\d)/)[1]-1]:null);return k&&s===(own||ownerOf(cur))?{sid:s.sid,ui:+k[1]}:{pick:1}}
function rvGo(r){if(r.pick){pick();const e=panel.querySelector('.trv');if(e)e.scrollIntoView({block:'nearest'});note(tr('Choose a unit to revise.','எந்த unit revise பண்ணலாம்? Choose பண்ணுங்க.'));return}rvOpen(r.sid,r.ui)}
/* the box in the topic list */
function rvBox(){const own=ownerOf(cur),L0=[...curS(),...restS()],s=subjOf((own||{}).sid)||subjOf(LS.get('rvsub',''))||L0[0];
  const ck=Object.keys(all).filter(k=>/^rv:/.test(k)&&all[k].at>0&&!all[k].fin&&subjOf(k.split(':')[1])).sort((a,b)=>all[b].ts-all[a].ts)[0];
  return `<div class="trv"><h3>${tr('Quick revision','Quick revision')}</h3><select aria-label="Subject to revise">${L0.map(x=>`<option value="${x.sid}"${x===s?' selected':''}>${esc(x.abbr)} - ${esc(x.name)}</option>`).join('')}</select><div class="trb">${rvBtns(s)}</div>${ck?`<button type="button" class="trow" data-t="rvc" data-k="${ck}">${tr('Continue','தொடரு')}: ${esc(all[ck].title)} <small>${Math.round(100*all[ck].at/all[ck].of)}%</small></button>`:''}</div>`}
const rvMin=l=>Math.max(1,Math.round(l.reduce((a,x)=>a+Math.max(3200,(x.en.split(/\s+/).length*385+900))+(x.hold||250),0)/60000));
function rvBtns(s){const lab=s.kind==='lab',b=(u,t)=>`<button type="button" data-t="rv" data-s="${s.sid}" data-u="${u}"><b>${t}</b><small>${rvMin(rvList(s,u===''?null:u))} min</small></button>`;return b('',lab?tr('All experiments','எல்லா experiments'):tr('All units','எல்லா units'))+(lab?'':s.units.map((u,i)=>b(i,'Unit '+(i+1))).join(''))}
document.addEventListener('change',e=>{const q=e.target.closest&&e.target.closest('.trv select');if(q)q.parentNode.querySelector('.trb').innerHTML=rvBtns(subjOf(q.value))});
/* recordings of the revision lines: a few lines ahead are fetched together */
function vWin(l,k,i){const ids=vIds(l,k).slice(i,i+6),need=ids.filter(x=>!VO.mem.has(x));if(!need.length)return Promise.resolve();const n='w'+need[0]+need.length;if(VO.pk[n])return VO.pk[n];if(VO.mem.size>90){const keep=ids.map(x=>[x,VO.mem.get(x)]).filter(x=>x[1]);VO.mem.clear();VO.pk={};keep.forEach(([a,b])=>VO.mem.set(a,b))}
  const dev=vGet(need),ask=q=>dev.then(async()=>{const m=q.filter(x=>!VO.mem.has(x));if(!m.length||!DBC.ok()||navigator.onLine===false)return;DBC.rows((await DBC.sql([['SELECT id, data FROM voice WHERE id IN ('+m.map(()=>'?').join()+')',m]]))[0]).forEach(([a,d])=>{if(!VO.mem.has(a)){const u=un64(d);VO.mem.set(a,u);vPut(a,u)}})}).catch(()=>{delete VO.pk[n]});
  const p=need.length>1?ask(need):ask(need.slice(0,1));p.one=Promise.race([ask(need.slice(0,1)),p]);return VO.pk[n]=p}
/* every line there is, for the recorder on the local site */
function rvAll(langs){const o=[],seen=new Set();SEM.subjects.forEach(s=>{const l=rvList(s,null);s.units.forEach((_,u)=>{if(s.kind!=='lab')l.push(...rvList(s,u).filter(x=>x.k!=='rev'))});(langs||['ta','en']).forEach(g=>l.forEach(x=>{if(x.k!=='runit'&&!REV[x.key])return;const t=g==='ta'?x.ta:x.en,id=`${g}:${x.vk}:${vh(t)}`;if(t&&!seen.has(id)){seen.add(id);o.push([id,t])}}))});return o}
