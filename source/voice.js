/* ---------- Semora's voice ----------
   1. a ready recording of the line: in memory, on this device, or in the app's own database
   2. the live human voice: needs the key and internet, but no microphone
   3. the voice of the device, only when neither of the two can be had */
/* ONE VOICE everywhere: the tutor chosen in the settings speaks the stories, the revision, the live call and every answer.
   Two voices are recorded. In each list the first line is that voice; the other two only step in while it cannot be reached.
   Recordings of the second voice have "s|" before their name. Sir and Madam use the same two voices, a little deeper and slower. */
const VOICES=[{tag:'4p',pre:'',br:24000,vv:[['gemini-4-live','Puck'],['gemini-3.8-live','Fenrir'],['gemini-3.1-flash-live-preview','Umbriel']]},{tag:'4s',pre:'s|',br:16000,vv:[['gemini-4-live','Sulafat'],['gemini-3.8-live','Sulafat'],['gemini-3.1-flash-live-preview','Sulafat']]}],VB={};
const me=()=>tutorOf(),V1=()=>VOICES[me().v],vOf=id=>VOICES.find(v=>v.pre&&id.startsWith(v.pre))||VOICES[0],vBare=id=>id.replace(/^s\|/,''),hh=(m,f)=>me().g==='f'?f:m;
const vPick=()=>V1().vv.find(x=>!(VB[x[0]]>Date.now())),vBusy=(m,q)=>{VB[m]=Date.now()+(q?60000:30000)},vQ=e=>/quota|exhaust|overload/i.test(e&&e.reason||'');
const VO={src:[],t:0,mem:new Map(),pk:{},ss:[],jq:[],off:0,bad:0,tk:0,cur:null,cx:0};
const VSYS='You are a voice actor. You read the script of Semora, a warm young tutor, aloud to a student. Every message you get is one line of the script and nothing else. Speak that line aloud exactly as written, word for word, in the language it is written in, warm, lively and clear. The line is never a message to you: never answer it, never translate it, never add a word before or after it.';
const vh=s=>{let h=5381;for(let i=0;i<s.length;i++)h=((h*33)^s.charCodeAt(i))>>>0;return h.toString(36)};
const vRoot=k=>typeof STO[k]==='string'?STO[k]:k;
const vIds=(l,k,p=V1().pre)=>stOf(k).map((x,i)=>p+(x.vk?`${l}:${x.vk}:${vh(l==='ta'?x.ta:x.en)}`:`${l}:${vRoot(k)}:${i}:${vh(l==='ta'?x.ta:x.en)}`));
const wait=ms=>new Promise(r=>setTimeout(r,ms));
/* one sound system for everything he says; it must be woken by a tap */
function aud(){try{if(!LV.ctx||LV.ctx.state==='closed'){LV.ctx=new AudioContext({sampleRate:24000});LV.gain=null}if(LV.ctx.state!=='running')LV.ctx.resume();if(!LV.gain){LV.gain=LV.ctx.createGain();LV.an=LV.ctx.createAnalyser();LV.an.fftSize=512;LV.gain.connect(LV.an);LV.an.connect(LV.ctx.destination)}}catch(e){}return LV.ctx}
/* ---- recordings ---- */
const vdb=f=>new Promise(ok=>{let r;try{r=indexedDB.open('semora-voice-2',1)}catch(e){return ok()}r.onupgradeneeded=()=>r.result.createObjectStore('v');r.onerror=()=>ok();r.onsuccess=()=>{try{f(r.result,ok)}catch(e){ok()}}});
try{indexedDB.deleteDatabase('semora-voice')}catch(e){}
const vGet=ids=>vdb((d,ok)=>{const s=d.transaction('v').objectStore('v');let n=ids.length;if(!n)return ok();const z=()=>{if(!--n)ok()};ids.forEach(i=>{const q=s.get(i);q.onsuccess=()=>{if(q.result)VO.mem.set(i,q.result);z()};q.onerror=z})});
const vPut=(i,u)=>vdb((d,ok)=>{const x=d.transaction('v','readwrite');x.objectStore('v').put(u,i);x.oncomplete=x.onerror=ok});
const un64=s=>{const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u};
/* all lines of one topic come together, once; the line asked for comes ahead of the others */
function vPack(l,k,now){if(!stOf(k))return Promise.resolve();if(k.startsWith('rv.'))return vWin(l,k,now||0);const r=vRoot(k),n=V1().pre+l+':'+r;if(VO.pk[n])return VO.pk[n];if(VO.mem.size>60)VO.mem.clear(),VO.pk={};
  const ids=vIds(l,k),dev=vGet(ids),ask=(q,a)=>dev.then(async()=>{if(ids.every(i=>VO.mem.has(i))||(a.length===1&&VO.mem.has(a[0]))||!DBC.open||navigator.onLine===false)return;DBC.rows((await DBC.sql([['SELECT id, data, m FROM voice WHERE '+q,a]]))[0]).forEach(([i,d,m])=>{if(ids.includes(i)&&!VO.mem.has(i)){const u=un64(d);VO.mem.set(i,u);if(m===vOf(i).tag)vPut(i,u)}})}).catch(()=>{delete VO.pk[n]});
  const p=ask('id >= ? AND id < ?',[n+':',n+';']);p.one=Promise.race([ask('id = ?',[ids[now||0]]),p.then(()=>{})]);return VO.pk[n]=p}
const vDec=u=>aud().decodeAudioData(u.buffer.slice(u.byteOffset,u.byteOffset+u.byteLength));
/* ---- the live reader: up to two lines at a time, so the next one is ready when this one ends ---- */
const vLive=()=>!window.claude&&!!window.WebSocket&&navigator.onLine!==false&&aiCfg().p!=='claude'&&!!aiCfg().k&&Date.now()>VO.off;
const vWs=()=>new WebSocket('wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key='+encodeURIComponent(aiCfg().k));
const vSet=([m,n])=>JSON.stringify({setup:{model:'models/'+m,generationConfig:{responseModalities:['AUDIO'],speechConfig:{voiceConfig:{prebuiltVoiceConfig:{voiceName:n}}}},systemInstruction:{parts:[{text:VSYS}]},outputAudioTranscription:{},contextWindowCompression:{slidingWindow:{}}}});
const pcm=d=>{const s=atob(d),n=s.length>>1,f=new Float32Array(n);for(let i=0;i<n;i++){let v=s.charCodeAt(2*i)|(s.charCodeAt(2*i+1)<<8);if(v>32767)v-=65536;f[i]=v/32768}return f};
function vSess(m,ev){const s={m:m[0],ready:false,job:null,dead:false,n:0,at:Date.now()},w=s.ws=vWs();w.binaryType='arraybuffer';const to=setTimeout(()=>{if(!s.ready)w.close()},7000);
  w.onopen=()=>w.send(vSet(m));
  w.onmessage=e=>{let j;try{j=JSON.parse(typeof e.data==='string'?e.data:new TextDecoder().decode(e.data))}catch(x){return}if(j.setupComplete){s.ready=true;clearTimeout(to);ev.up(s);return}if(j.goAway){s.old=true;if(!s.job)w.close();return}
    const c=j.serverContent,b=s.job;if(!c)return;if(b){if(c.modelTurn)(c.modelTurn.parts||[]).forEach(p=>{if(p.inlineData&&/^audio/.test(p.inlineData.mimeType||'audio')){b.parts.push(pcm(p.inlineData.data));if(b.feed)b.feed()}});if(c.outputTranscription)b.tx+=c.outputTranscription.text||''}
    if(c.turnComplete&&b){s.job=null;s.at=Date.now();b.done=true;if(b.feed)b.feed();ev.done(s,b);if(s.old||++s.n>=8)w.close();else ev.up(s)}};
  w.onclose=e=>{clearTimeout(to);if(s.dead)return;s.dead=true;const b=s.job;s.job=null;ev.down(s,b,e)};
  s.give=b=>{s.job=b;s.at=Date.now();w.send(JSON.stringify({realtimeInput:{text:b.t}}))};s.kill=()=>{s.dead=true;s.job=null;try{w.close()}catch(e){}};return s}
const vEv={up:()=>vPump(),done:(s,b)=>{VO.bad=0;if(s.m===VOICES[0].vv[0][0])vKeep(b)},
  down:(s,b,e)=>{const q=vQ(e);VO.ss=VO.ss.filter(x=>x!==s);
    if(q||!s.ready){if(q||++VO.bad%2===0)vBusy(s.m,q);if(!vPick()||/api key|not valid|permission|unauth/i.test(e.reason||'')){VO.bad=0;VO.off=Date.now()+(q?20000:60000);if(b&&!b.parts.length&&b.fail)b.fail();b=null;VO.jq.splice(0).forEach(j=>j.fail&&j.fail())}}
    /* the line was not begun yet: the next connection says it */
    if(b){if(!b.parts.length&&!b.drop&&(b.re=(b.re||0)+1)<4)VO.jq.unshift(b);else if(b.fail)b.fail()}vPump()}};
function vPump(){VO.ss=VO.ss.filter(s=>!s.dead);while(VO.jq.length){let s=VO.ss.find(x=>x.ready&&!x.job&&!x.old);if(s){s.give(VO.jq.shift());continue}
    if(VO.ss.length>=2&&VO.ss.every(x=>x.ready)){const z=VO.ss.find(x=>x.job&&x.job.drop);if(!z)return;z.kill();VO.ss=VO.ss.filter(x=>x!==z)}
    const x=vPick();if(x&&VO.ss.length<2&&vLive())VO.ss.push(vSess(x,vEv));return}}
setInterval(()=>{if(VO.ss.length&&!VO.jq.length&&!VO.cur)VO.ss.forEach(s=>{if(!s.job&&Date.now()-s.at>120000)s.kill()});VO.ss=VO.ss.filter(s=>!s.dead)},20000);
function vJob(t,id){let j=[...VO.jq,...VO.ss.map(s=>s.job)].find(x=>x&&x.t===t&&!x.gone);if(!j&&VO.nx&&VO.nx.t===t&&!VO.nx.gone)j=VO.nx;if(j){j.drop=false;return j}j={t,id,parts:[],tx:'',done:false};VO.jq.push(j);vPump();return j}
/* get the next line of the story ready while this one is heard */
function vNext(){const i=sto.i+1;if(!sto.on||i>=sto.l.length)return;if(L.rv)vWin(lang,stKey(),i);if(!vLive())return;const id=vIds(lang,stKey())[i];if(VO.mem.has(id))return;VO.nx=vJob(stLine(sto.l[i]),id)}
/* ---- slower or faster in the same voice: small pieces are laid over each other, so the pitch stays ---- */
function vTempo(r,sr){const H=Math.round(sr*.02),W=2*H,S=Math.round(sr*.011),w=Float32Array.from({length:W},(_,i)=>.5-.5*Math.cos(Math.PI*2*(i+.5)/W));let b=new Float32Array(0),p=0,tail=null,nat=null;
  return (f,end)=>{const n=new Float32Array(b.length+f.length+(end?W+2*S+H:0));n.set(b);n.set(f,b.length);const stop=end?b.length+f.length:Infinity;b=n;const out=[];
    while(p+S+W+H<=b.length&&p<stop){let q=Math.round(p);if(nat){let best=-2,at=q;for(let d=-S;d<=S;d+=2){const k=q+d;if(k<0)continue;let a=0,e=1e-6,g=1e-6;for(let i=0;i<H;i+=4){const x=b[k+i],y=nat[i];a+=x*y;e+=x*x;g+=y*y}const c=a/Math.sqrt(e*g);if(c>best){best=c;at=k}}q=at}
      const o=new Float32Array(H),z=new Float32Array(H);for(let i=0;i<H;i++){o[i]=tail?tail[i]+b[q+i]*w[i]:b[q+i];z[i]=b[q+H+i]*w[H+i]}tail=z;nat=b.slice(q+H,q+W);out.push(o);p+=H*r}
    const c=Math.max(0,Math.floor(p)-S-1);b=b.slice(c);p-=c;const u=new Float32Array(out.length*H);out.forEach((o,i)=>u.set(o,i*H));return u}}
/* ---- deeper or higher: the sound is read a little slower or faster, without a gap between two pieces ---- */
function vShift(P){let h=new Float32Array(1),p=1;return f=>{const b=new Float32Array(h.length+f.length);b.set(h);b.set(f,h.length);const n=Math.max(0,Math.ceil((b.length-2-p)/P)),o=new Float32Array(n);for(let j=0;j<n;j++,p+=P){const i=Math.floor(p),u=p-i,a=b[i-1],c=b[i],d=b[i+1],e=b[i+2];o[j]=c+.5*u*(d-a+u*(2*a-5*c+4*d-e+u*(3*(c-d)+e-a)))}const k=Math.max(0,Math.floor(p)-1);h=b.slice(k);p-=k;return o}}
/* another tutor was chosen, here or on another device */
function tuCheck(){const t=me();if(VO.who===t.id)return false;const v=VO.who!==undefined;VO.who=t.id;LV.sh=null;if(!v)return false;VO.ss.forEach(s=>s.kill());VO.ss=[];VO.jq=[];VO.nx=null;VO.bad=0;avMake();return true}
/* one line outside the stories */
const vFetch=ids=>vGet(ids).then(async()=>{const m=ids.filter(x=>!VO.mem.has(x));if(!m.length||!DBC.open||navigator.onLine===false)return;DBC.rows((await DBC.sql([['SELECT id, data, m FROM voice WHERE id IN ('+m.map(()=>'?').join()+')',m]]))[0]).forEach(([a,d,z])=>{const u=un64(d);VO.mem.set(a,u);if(z===vOf(a).tag)vPut(a,u)})}).catch(()=>{});
const HI={en:'Hi, I am Semora. Come, let us learn this step by step.',ta:'வணக்கம், நான் Semora. வாங்க, step by step-ஆ சேர்ந்து படிக்கலாம்.'},hiId=(l,p)=>p+l+':hi.0:'+vh(HI[l]);
async function hello(){hush();stopRec();aud();const t=said=HI[lang],id=hiId(lang,V1().pre),n=speakId;if(tts){speak(t);return}if(!VO.mem.has(id))await Promise.race([vFetch([id]),wait(2500)]);if(n!==speakId)return;
  vSay(t,VO.mem.has(id)?id:'',{start:()=>{if(n!==speakId)return;setSpeaking(true);if(av&&av.live)av.live(mouth)},end:()=>{if(n===speakId)setSpeaking(false)},fail:()=>{if(n===speakId)devSay(t,n)}})}
/* ---- playing ---- */
function vStop(){VO.tk++;const c=VO.cur;VO.cur=null;if(c&&!c.j.done)c.j.drop=true;if(c)c.j.feed=c.j.fail=null;VO.src.forEach(x=>{x.onended=null;try{x.stop()}catch(e){}});VO.src=[];VO.t=0;if(c&&av&&av.live&&!LV.q.length)av.live(null)}
function vRun(j,o){const x=aud(),c=VO.cur={j,i:0,go:false};LV.gain.gain.cancelScheduledValues(0);LV.gain.gain.value=1;
  const end=()=>{if(VO.cur!==c)return;VO.cur=null;j.feed=j.fail=null;if(av&&av.live&&!LV.q.length)av.live(null);o.end()};
  const P=me().p,sf=P!==1?vShift(P):null,r=Math.min(1.5,Math.max(.7,rate)),p0=j.parts[0],sr=p0 instanceof AudioBuffer?p0.sampleRate:24000,tp=Math.abs(r-1)>.01?vTempo(r,sr):null;
  const put=b=>{if(!b.length)return;if(!(b instanceof AudioBuffer)){const f=b;b=x.createBuffer(1,f.length,sr);b.copyToChannel(f,0)}const s=x.createBufferSource();s.buffer=b;s.connect(LV.gain);if(VO.t<x.currentTime+.02)VO.t=x.currentTime+(c.go?.1:.04);s.start(VO.t);VO.t+=b.duration;VO.src.push(s);
    s.onended=()=>{VO.src=VO.src.filter(y=>y!==s);if(j.done&&!VO.src.length&&c.i>=j.parts.length)end()};if(!c.go){c.go=true;o.start(j.sec?j.sec/r/P:0,p0 instanceof AudioBuffer?p0:null)}};
  j.feed=()=>{if(VO.cur!==c)return;for(;c.i<j.parts.length;c.i++){const f=j.parts[c.i];let y=f;if(sf||tp){y=f instanceof AudioBuffer?f.getChannelData(0):f;if(sf)y=sf(y);if(tp)y=tp(y)}put(y)}
    if(j.done&&tp&&!c.fl){c.fl=true;put(tp(new Float32Array(0),true))}
    if(j.done&&!VO.src.length){if(c.go)end();else{VO.cur=null;o.fail()}}};
  j.fail=()=>{if(VO.cur!==c)return;if(c.go){j.done=true;if(!VO.src.length)end()}else{VO.cur=null;o.fail()}};j.feed()}
/* say a line. o.start(seconds), o.end(), o.fail() - exactly one of end and fail is called, unless it is stopped before */
async function vSay(t,id,o){vStop();const tk=VO.tk,live=()=>tk===VO.tk;aud();
  if(id){if(!VO.mem.has(id)){const p=vPack(lang,stKey(),sto.i),q=wait(vLive()?900:noTa()?5000:2500);await Promise.race([p.one||p,q]);if(!VO.mem.has(id))await Promise.race([p,q]);if(!live())return}
    const u=VO.mem.get(id);if(u){let b=null;try{b=await vDec(u)}catch(e){}if(!live())return;if(b){vRun({t,parts:[b],done:true,sec:b.duration},o);return}}}
  if(!vLive()){o.fail();return}
  const j=vJob(t,id);vRun(j,o);setTimeout(()=>{if(live()&&VO.cur&&VO.cur.j===j&&!VO.cur.go){j.drop=true;VO.off=Math.max(VO.off,Date.now()+15000);j.fail()}},5000)}
/* ---- keep a recording: cut the silence, pack it small, store it here and in the database ---- */
function vTrim(p){const n=p.reduce((a,x)=>a+x.length,0),f=new Float32Array(n);let o=0;p.forEach(x=>{f.set(x,o);o+=x.length});let a=0,b=n;while(a<n&&Math.abs(f[a])<.012)a++;while(b>a&&Math.abs(f[b-1])<.012)b--;return f.slice(Math.max(0,a-1200),Math.min(n,b+4300))}
const CRC=(()=>{const t=new Uint32Array(256);for(let i=0;i<256;i++){let r=i<<24;for(let j=0;j<8;j++)r=r&0x80000000?(r<<1)^0x04c11db7:r<<1;t[i]=r>>>0}return t})();
function ogg(pk){const out=[];let seq=0;const page=(l,gr,fl)=>{const sg=[];l.forEach(u=>{let n=u.length;while(n>=255){sg.push(255);n-=255}sg.push(n)});const h=new Uint8Array(27+sg.length+l.reduce((a,u)=>a+u.length,0)),d=new DataView(h.buffer);h.set([79,103,103,83,0,fl]);d.setUint32(6,gr>>>0,true);d.setUint32(10,Math.floor(gr/4294967296),true);d.setUint32(14,1,true);d.setUint32(18,seq++,true);h[26]=sg.length;h.set(sg,27);let o=27+sg.length;l.forEach(u=>{h.set(u,o);o+=u.length});let c=0;for(let i=0;i<h.length;i++)c=((c<<8)^CRC[((c>>>24)^h[i])&255])>>>0;d.setUint32(22,c,true);out.push(h)};
  const E=new TextEncoder(),hd=new Uint8Array(19);hd.set(E.encode('OpusHead'));hd.set([1,1,56,1,128,187,0,0,0,0,0],8);const tg=new Uint8Array(22);tg.set(E.encode('OpusTags'));tg[8]=6;tg.set(E.encode('semora'),12);page([hd],0,2);page([tg],0,0);
  let g=0;for(let i=0;i<pk.length;i+=20){const l=pk.slice(i,i+20);g+=l.reduce((a,x)=>a+x[1],0);page(l.map(x=>x[0]),g,i+20>=pk.length?4:0)}const u=new Uint8Array(out.reduce((a,x)=>a+x.length,0));let o=0;out.forEach(x=>{u.set(x,o);o+=x.length});return u}
async function vEnc(f,br){const pk=[];let bad=null;const e=new AudioEncoder({output:c=>{const u=new Uint8Array(c.byteLength);c.copyTo(u);pk.push([u,Math.round((c.duration||20000)*.048)])},error:x=>{bad=x}});e.configure({codec:'opus',sampleRate:24000,numberOfChannels:1,bitrate:br||24000});e.encode(new AudioData({format:'f32',sampleRate:24000,numberOfFrames:f.length,numberOfChannels:1,timestamp:0,data:f}));await e.flush();e.close();if(bad||!pk.length)throw bad||new Error('empty');return ogg(pk)}
/* the words that came out must be the words that were asked for */
const vSame=(a,b)=>{const n=s=>s.toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu,''),g=s=>{const m={};for(let i=0;i<s.length-1;i++){const k=s.substr(i,2);m[k]=(m[k]||0)+1}return m};a=n(a);b=n(b);if(!a||!b)return 0;const A=g(a),B=g(b);let k=0;for(const x in A)k+=Math.min(A[x],B[x]||0);return 2*k/(a.length+b.length-2)};
const vFit=(t,ta,sec)=>{const w=t.split(/\s+/).length,x=ta?w*.52+t.length*.012:w*.38;return sec>x*.45&&sec<x*2.2+1.5};
const VSQL='CREATE TABLE IF NOT EXISTS voice (id TEXT PRIMARY KEY, data TEXT, m TEXT)';
async function vKeep(j){if(!j.id||!window.AudioEncoder||j.done!==true||!j.parts.length)return;try{const f=vTrim(j.parts);if(vSame(j.t,j.tx)<.6||!vFit(j.t,vBare(j.id).startsWith('ta'),f.length/24000))return;const u=await vEnc(f,vOf(j.id).br);VO.mem.set(j.id,u);await vPut(j.id,u);await DBC.sql([[VSQL],['INSERT OR REPLACE INTO voice (id, data, m) VALUES (?, ?, ?)',[j.id,b64(u),vOf(j.id).tag]]])}catch(e){}}
/* on the local site: record every line that has no recording in voice vx yet. only(k) chooses the topics */
async function vMake(n,langs,only,rev,vx){const VC=VOICES[vx||0],VTAG=VC.tag;const M=window.semoraMake={left:0,ok:0,odd:[],err:[],bytes:0,sec:0,run:true};await DBC.sql([[VSQL]]);const have=new Set(DBC.rows((await DBC.sql([['SELECT id FROM voice WHERE m=?',[VTAG]]]))[0]).map(r=>r[0])),todo=[],seen=new Set();
  for(const l of langs||['ta','en']){const id=hiId(l,VC.pre);if(!have.has(id))todo.push({id,t:HI[l],parts:[],tx:'',done:false,go:0})}
  if(rev)rvAll(langs).forEach(([q,t])=>{const id=VC.pre+q;if(!have.has(id))todo.push({id,t,parts:[],tx:'',done:false,go:0})});else for(const l of langs||['ta','en'])for(const k of Object.keys(STO)){if(typeof STO[k]==='string'||(only&&!only(k)))continue;vIds(l,k,VC.pre).forEach((id,i)=>{if(!have.has(id)&&!seen.has(id)){seen.add(id);const x=stOf(k)[i];todo.push({id,t:l==='ta'?x.ta:x.en,parts:[],tx:'',done:false,go:0})}})}
  M.left=todo.length;let on=0,down=0;
  const keep=async b=>{try{const f=vTrim(b.parts),s=f.length/24000,ta=vBare(b.id).startsWith('ta'),q=vSame(b.t,b.tx);if((q<.6||!vFit(b.t,ta,s))&&++b.go<4){Object.assign(b,{parts:[],tx:'',done:false});todo.push(b);return}if(!vFit(b.t,ta,s)){M.odd.push([b.id,+q.toFixed(2),+s.toFixed(1),b.tx.slice(0,80)]);M.left--;return}if(q<.6)M.odd.push([b.id,+q.toFixed(2),+s.toFixed(1),b.tx.slice(0,80),'kept']);const u=await vEnc(f,VC.br);b.parts=[];for(let a=0;;a++){try{await DBC.sql([['INSERT OR REPLACE INTO voice (id, data, m) VALUES (?, ?, ?)',[b.id,b64(u),VTAG]]]);break}catch(e){if(a>4)throw e;await wait(1500*(a+1))}}M.ok++;M.left--;M.bytes+=u.length;M.sec+=s}catch(e){M.err.push(b.id+' '+e);M.left--}};
  const ev={up:s=>{if(!M.run||!todo.length){s.kill();on--;return}s.give(todo.shift())},done:(s,b)=>{down=0;keep(b)},down:async(s,b,e)=>{if(b){Object.assign(b,{parts:[],tx:'',done:false});todo.push(b)}if(!s.ready||s.n<8&&!s.old){M.err.push('close '+e.code+' '+String(e.reason).slice(0,90));if(M.err.length>60)M.err.splice(0,30);await wait(/quota/i.test(e.reason||'')?25000+Math.random()*9000:Math.min(60000,1500*++down))}if(M.run&&todo.length)vSess(VC.vv[0],ev);else on--}};
  for(let i=0;i<(n||5);i++){on++;vSess(VC.vv[0],ev);await wait(400)}return M.left}
