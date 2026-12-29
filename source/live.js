/* ---------- the open microphone ----------
   Ear: one microphone stream with echo and noise removal, split into 40 ms frames, each checked for a human voice.
   It is used by the live talk, by "talk to interrupt" when the browser voice is speaking, and by the voice check. */
const EARJS=`class P extends AudioWorkletProcessor{constructor(){super();this.r=sampleRate/16000;this.p=0;this.o=new Int16Array(640);this.n=0;this.s=0;this.c=0}process(i){const x=i[0][0];if(x)for(let k=0;k<x.length;k++){this.s+=x[k];this.c++;this.p++;if(this.p>=this.r){this.p-=this.r;const v=Math.max(-1,Math.min(1,this.s/this.c));this.s=0;this.c=0;this.o[this.n++]=v*32767;if(this.n===640){this.port.postMessage(this.o.slice(0));this.n=0}}}return true}}registerProcessor('ear',P)`;
let noArt=!!window.claude;try{if(window.claude)noArt=sessionStorage.getItem('mecse.nomic')==='1'}catch(e){}
const artOff=()=>{noArt=true;try{sessionStorage.setItem('mecse.nomic','1')}catch(e){}};
const Ear={on:false,floor:.004,cb:null,stream:null,ctx:null,id:0,
  can:()=>!noArt&&!!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia&&(window.AudioWorkletNode||window.ScriptProcessorNode)),
  async start(cb){this.cb=cb;if(this.on)return true;const id=++this.id;const st=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true,channelCount:1}});if(id!==this.id){st.getTracks().forEach(t=>t.stop());return false}
    const c=new AudioContext();let n;try{const u=URL.createObjectURL(new Blob([EARJS],{type:'text/javascript'}));await c.audioWorklet.addModule(u);URL.revokeObjectURL(u);n=new AudioWorkletNode(c,'ear');n.port.onmessage=e=>this.frame(e.data)}catch(e){n=c.createScriptProcessor(2048,1,1);let s=0,k=0,p=0,o=new Int16Array(640),m=0;const r=c.sampleRate/16000;n.onaudioprocess=e=>{const x=e.inputBuffer.getChannelData(0);for(let i=0;i<x.length;i++){s+=x[i];k++;if(++p>=r){p-=r;o[m++]=Math.max(-1,Math.min(1,s/k))*32767;s=0;k=0;if(m===640){this.frame(o);o=new Int16Array(640);m=0}}}}}if(id!==this.id){st.getTracks().forEach(t=>t.stop());c.close();return false}
    const z=c.createGain();z.gain.value=0;c.createMediaStreamSource(st).connect(n);n.connect(z);z.connect(c.destination);if(c.state==='suspended')c.resume();
    st.getAudioTracks()[0].onended=()=>{this.stop();if(this.lost)this.lost()};this.stream=st;this.ctx=c;this.on=true;return true},
  stop(){this.id++;this.on=false;this.cb=null;try{if(this.stream)this.stream.getTracks().forEach(t=>{t.onended=null;t.stop()});if(this.ctx)this.ctx.close()}catch(e){}this.stream=this.ctx=null},
  frame(d){let s=0;for(let i=0;i<d.length;i++)s+=d[i]*d[i];const rms=Math.sqrt(s/d.length)/32768;this.floor=rms<this.floor?this.floor*.9+rms*.1:Math.min(.03,this.floor*1.0015+1e-6);this.floor=Math.max(.0006,this.floor);
    if(this.cb)this.cb(d,rms,rms>Math.max(.006,this.floor*2.6)&&pitched(d))}};
/* a human voice repeats 75 to 400 times a second; fans, taps and traffic do not */
function pitched(d){let e=0;const n=d.length,x=new Float32Array(n);for(let i=0;i<n;i++){x[i]=d[i]/32768}let best=0;for(let lag=40;lag<=214;lag+=2){let a=0,b=0,c=0;for(let i=0;i+lag<n;i+=2){a+=x[i]*x[i+lag];b+=x[i]*x[i];c+=x[i+lag]*x[i+lag]}e=a/Math.sqrt(b*c+1e-9);if(e>best)best=e}return best>.5}
const b64=u8=>{let s='';for(let i=0;i<u8.length;i+=8192)s+=String.fromCharCode.apply(null,u8.subarray(i,i+8192));return btoa(s)};

/* ---------- live talk: like a phone call ----------
   The mic stays open. Semora stops as soon as the student speaks. The app still owns the lesson: every new
   connection gets the notes, the plan, the current step and the recent talk, so a dropped line loses nothing. */
const LV={on:false,ready:false,ws:null,ctx:null,q:[],t:0,mute:false,handle:'',tries:0,m:'',due:[],ts:0,tc:0,last:0,cur:null,pre:[],open:0,run:0,ratio:[],play:0,idle:0,gen:0,skip:false,lvl:0,
  can:()=>!window.claude&&Ear.can()&&!!window.WebSocket&&navigator.onLine!==false&&aiCfg().p!=='claude'&&!!aiCfg().k&&!noLive};
let noLive=false;
function brief(){const P=pack();if(P&&!S.plan.length)S.plan=P.p.slice();if(!S.plan.length)S.plan=['The idea','How it works','Example','For the exam'];return `TOPIC: ${L.title} (${L.subject}, ${L.where})
STEPS: ${S.plan.map((p,i)=>(i+1)+'. '+p).join('  ')}
CURRENT STEP: ${S.cur+1}
${P&&!P.raw?'WHAT EACH STEP MUST CONVEY:\n'+P.s.map((x,i)=>`${i+1}. ${x.k||''} ${x.f?'| on screen: '+x.f:''}`).join('\n')+'\n':''}NOTES (use these numbers and formulas for this lesson):
${L.text}
${hasSto()?'STORY LINES:\n'+stOf(stKey()).map((x,i)=>(i+1)+'. '+stLine(x)).join('\n')+'\n':''}${L.qs.length?'ASKED IN EXAMS:\n- '+L.qs.join('\n- '):''}`}
function liveSys(){const recent=S&&S.log.length&&!picking?S.log.slice(-10).map(m=>(m.r==='u'?'STUDENT: ':'YOU: ')+m.t.slice(0,300)).join('\n'):'';
  return `You are Semora, a warm young tutor on a live voice call with one M.E. Computer Science student in Tamil Nadu, preparing for written exams.
HOW TO TALK
- ${lang==='ta'?TAMIL.replace('\nLANGUAGE: talk','Talk'):'Talk in simple Indian English. If the student speaks Tamil, answer in natural spoken Tamil with English technical terms.'}
- Short turns: 2 to 4 sentences, then one short question or a pause. Never lecture for long. Sound like a person, not a book: warm, lively and clear, always in the same friendly voice and at the same easy pace.
- The student may interrupt at any time. Then stop, listen, and answer exactly what was said first. After that, offer to go back to where you were and continue from there. Do not repeat what was already explained.
- If you did not hear clearly, say so and ask again. Do not guess. If the student only says something like "hmm", "ok" or "சரி", go on.
- If the student says wait, stop or one minute: say "okay" only, and stay silent until spoken to.
- When the student answers a question, first say clearly whether it is right, then correct it kindly.
- Never read a formula symbol by symbol. It is on the screen. Say in plain words what it tells us.
- For the numbers, formulas and worked results of this lesson use the NOTES. But the student may ask ANYTHING: a deeper why, another subject, a tool, a daily life doubt. Answer it directly from your own knowledge. NEVER say that something is not in the notes, not in the syllabus, outside the topic or beyond this lesson.
SCREEN
- STORY: the app plays a short animated story on the screen, spoken in your own voice. Its lines are listed below under STORY LINES. While it plays you stay silent. When the student interrupts it, answer in two or three sentences, then ask if you should go on. When the student agrees, or says next, back, again or stop, call the story tool and say nothing.
- Call show_step each time you begin or go back to a step. It puts the picture and the formula on the screen. Keep talking while it loads.
- Call change_topic when the student wants another topic. Call revise when the student wants to revise a unit, all units or a whole subject.${L&&L.rv?' A quick revision is on the screen now: treat its lines like the story, and when a quick question was asked, say whether the answer is right.':''} Call set_language when the student asks for Tamil or English. Call end_call when the student says bye.
${picking||!L?'NOW\nNo topic is open yet. Greet in one short sentence and ask which topic to study, then call change_topic with the closest topic.\nTOPICS: '+[...curS(),...restS()].map(s=>s.abbr+': '+s.units.map(u=>u.names.join('; ')).join('; ')).join('\n'):'LESSON\n'+brief()+(recent?'\nTALK SO FAR (oldest first, never repeat it):\n'+recent:'')}`}
const FD=(name,description,props,req)=>({name,description,behavior:'NON_BLOCKING',parameters:{type:'OBJECT',properties:props,required:req}});
const TOOLS=()=>[{functionDeclarations:[FD('story','Control the animated story on the screen',{action:{type:'STRING',enum:['resume','next','back','again','stop']}},['action']),FD('show_step','Show a step of the lesson on the screen, with its picture and formula',{step:{type:'INTEGER',description:'step number, starting at 1'}},['step']),FD('change_topic','Open another topic from the syllabus',{topic:{type:'STRING',description:'topic name in English'}},['topic']),FD('revise','Start a quick revision of one unit or of all units of a subject',{subject:{type:'STRING',description:'subject name or short name, empty for the present one'},unit:{type:'INTEGER',description:'unit number 1 to 5, or 0 for all units'}},['unit']),FD('set_language','Change the language of the lesson',{language:{type:'STRING',enum:['tamil','english']}},['language']),{name:'end_call',description:'End the call when the student says bye',behavior:'NON_BLOCKING',parameters:{type:'OBJECT',properties:{}}}]}];
async function liveStart(){if(busy)stopNow();failed=null;const gen=++LV.gen;LV.on=true;LV.ready=false;LV.tries=0;LV.handle='';LV.greet=true;LV.mute=false;LV.bye=false;LV.skip=false;LV.idle=Date.now();hush();stopRec();setMode('join');
  aud();
  try{if(!await Ear.start(liveFrame))return}catch(e){if(gen!==LV.gen)return;liveStop();endConv(e&&(e.name==='NotAllowedError'||e.name==='SecurityError')?'The microphone is blocked. Allow it in the browser settings, or type instead.':'I could not find a microphone. You can type instead.');return}
  Ear.lost=()=>{if(LV.on)endConv('The microphone was disconnected.')};if(gen===LV.gen)liveConnect()}
function liveStop(){LV.gen++;LV.on=LV.ready=false;Ear.stop();liveFlush();clearTimeout(LV.to);clearInterval(LV.tick);const w=LV.ws;LV.ws=null;if(w){w.onclose=w.onmessage=w.onerror=null;try{w.close()}catch(e){}}if(LV.cur)LV.cur.live=0;LV.cur=LV.me=null;if(av&&av.live)av.live(null);meter(0)}
/* could not connect at all: carry on with the browser's own voice and hearing */
function liveFail(m){noLive=true;setTimeout(()=>{noLive=false},120000);liveStop();if(!conv)return;note(m);if(S&&S.plan.length&&!picking&&!S.log.some(x=>x.r==='a'))T.start();else listen()}
function liveConnect(){const gen=LV.gen,key=aiCfg().k,[m,vn]=vPick()||VV[0];if(LV.m!==m){LV.m=m;LV.handle=''}clearTimeout(LV.to);let up=false;const w=LV.ws=new WebSocket('wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key='+encodeURIComponent(key));w.binaryType='arraybuffer';
  LV.to=setTimeout(()=>{if(!up)w.close()},9000);
  w.onopen=()=>{const s={model:'models/'+m,generationConfig:{responseModalities:['AUDIO'],speechConfig:{voiceConfig:{prebuiltVoiceConfig:{voiceName:vn}}}},systemInstruction:{parts:[{text:liveSys()}]},tools:TOOLS(),inputAudioTranscription:{},outputAudioTranscription:{},contextWindowCompression:{slidingWindow:{}},sessionResumption:LV.handle?{handle:LV.handle}:{},realtimeInputConfig:{automaticActivityDetection:{startOfSpeechSensitivity:'START_SENSITIVITY_HIGH',endOfSpeechSensitivity:'END_SENSITIVITY_LOW',prefixPaddingMs:200,silenceDurationMs:700}}};if(m.includes('3.1'))delete s.tools;w.send(JSON.stringify({setup:s}))};
  w.onmessage=e=>{if(gen!==LV.gen||w!==LV.ws)return;let j;try{j=JSON.parse(typeof e.data==='string'?e.data:new TextDecoder().decode(e.data))}catch(x){return}
    if(j.setupComplete){up=true;clearTimeout(LV.to);LV.ready=true;LV.tries=0;LV.pre=[];LV.turn=false;if(!(sto.on&&sto.play&&playing()))setMode('listen');clearInterval(LV.tick);LV.tick=setInterval(liveTick,250);if(sto.on||(!picking&&L&&!S.log.length&&hasSto())){const g=LV.greet;LV.greet=false;if(!sto.on)stPlay(0);else if(g)stGo(sto.i);return}if(LV.greet){LV.greet=false;liveSend(picking||!L?'The call has started. Greet me and ask what to study.':S.log.some(x=>x.r==='a')?`The call has started. In one short sentence say where we are, then continue step ${S.cur+1}.`:'The call has started. Say hi in a few words and begin step '+(S.cur+1)+'.')}return}
    if(j.sessionResumptionUpdate){if(j.sessionResumptionUpdate.resumable&&j.sessionResumptionUpdate.newHandle)LV.handle=j.sessionResumptionUpdate.newHandle;return}
    if(j.goAway){liveAgain(true);return}if(j.toolCall){(j.toolCall.functionCalls||[]).forEach(liveTool);return}const c=j.serverContent;if(!c)return;
    if(c.interrupted){LV.turn=false;stCut();liveFlush();LV.skip=false;liveDone(true)}if(c.modelTurn)LV.turn=true;
    if(c.inputTranscription&&c.inputTranscription.text){if(sto.on&&sto.play&&!playing()&&c.inputTranscription.text.trim())stCut();caption('u',c.inputTranscription.text)}
    if(c.modelTurn&&!LV.skip)(c.modelTurn.parts||[]).forEach(p=>{if(p.inlineData&&/^audio/.test(p.inlineData.mimeType||'audio'))livePlay(p.inlineData.data)});
    if(c.outputTranscription&&c.outputTranscription.text&&!LV.skip)liveCap(c.outputTranscription.text);
    if(c.turnComplete){LV.turn=false;LV.skip=false;liveAt(()=>liveDone(false),LV.t,true)}};
  w.onclose=e=>{if(gen!==LV.gen||w!==LV.ws)return;LV.ready=false;clearTimeout(LV.to);
    if(!up&&/api key|not valid|permission|unauth/i.test(e.reason)){liveFail('Google did not accept this key for live talk, so I use the browser voice.');return}
    if(!up)LV.handle='';if(vQ(e)||(!up&&LV.tries))vBusy(m,vQ(e));if(++LV.tries>(up?3:VV.length+1)||!vPick()){liveFail(navigator.onLine===false?'You are offline, so I use the voice on this device.':'The live voice is busy, so I use the voice on this device.');return}liveAgain(up)};
}
function liveAgain(keep){const w=LV.ws;LV.ws=null;LV.ready=false;if(w){w.onclose=w.onmessage=null;try{w.close()}catch(e){}}if(!keep)LV.handle='';setMode('join');const g=LV.gen;setTimeout(()=>{if(g===LV.gen&&LV.on)liveConnect()},LV.tries?600*LV.tries:50)}
/* a new topic or language while the story is playing: the call is renewed in the background with the new lesson */
function liveQuiet(){liveFlush();LV.greet=false;const m=mode;liveAgain(false);setMode(m)}
const liveSend=t=>{if(LV.ready){LV.idle=Date.now();LV.ws.send(JSON.stringify({realtimeInput:{text:t}}))}};
/* typed text, buttons and topic changes go into the same call */
function liveTurn(o){liveFlush();LV.skip=false;if(o.show){S.log.push({r:'u',t:o.show});save()}if(o.step!==undefined)S.cur=Math.min(o.step,Math.max(0,S.plan.length-1));draw();setMode('think');liveSend(o.doubt?o.show:(o.show?'The student tapped "'+o.show+'". ':'')+o.task)}
function liveTopic(q){liveFlush();LV.skip=false;draw();setMode('think');liveSend('The student opened a topic on the screen. This replaces the earlier lesson.\n'+brief()+(q?'\nThe student asks: '+q:'\nBegin with step '+(S.cur+1)+'.'))}
function liveTool(f){const a=f.args||{};let r={result:'done'};
  if(f.name==='revise'){const s=a.subject&&rvSub(String(a.subject))||(L&&!picking?subjOf(L.sid||L.key.split(':')[0]):null)||ownerOf(cur)||SEM.subjects[0],u=+a.unit||0;setTimeout(()=>rvOpen(s.sid,s.kind==='lab'||!u?null:Math.min(u,s.units.length)-1),150);r={result:'The app starts the revision now and speaks. Say nothing.',scheduling:'SILENT'}}
  else if(f.name==='show_step'&&L&&L.rv){const i=L.at(Math.min(Math.max(1,+a.step||1),L.names.length)-1);sto.on?stGo(i):stPlay(i);r={result:'The app shows it and speaks. Say nothing.',scheduling:'SILENT'}}
  else if(f.name==='show_step'&&S&&!picking){const n=Math.min(Math.max(1,+a.step||1),S.plan.length||9)-1,P=pack(),x=P&&P.s[n];liveAt(()=>{if(!S||picking)return;S.cur=n;LV.vis=x?{v:okVisual(x.v),fm:x.f?tidy(x.f).slice(0,240):''}:null;if(x&&x.k&&!S.keys.some(k=>k.s===n+1))S.keys.push({s:n+1,k:x.k});if(LV.cur)Object.assign(LV.cur,{s:n},LV.vis&&LV.vis.fm?{fm:LV.vis.fm}:null,LV.vis&&LV.vis.v?{v:LV.vis.v}:null);save();draw()},LV.t);r={result:'Step '+(n+1)+' is on the screen'+(x&&x.f?' with this formula: '+x.f:'')+'. Now explain it aloud.'}}
  else if(f.name==='change_topic'){const t=findTopic(String(a.topic||''));const n=t&&byTopic(t.s.sid,t.ui,t.ti);if(n&&(stLeave(),L=n,hasSto())){picking=false;S=all[n.key]&&all[n.key].plan?all[n.key]:null;if(!S)fresh();LV.cur=LV.me=null;r={result:'Opened.\n'+brief()+'\nThe app plays its story now. Say nothing until you get a READ line.',scheduling:'SILENT'};setTimeout(()=>stPlay(0),200)}else if(n){picking=false;L=n;const P=(PACK[lang]||{})[n.key]||(PACK.en||{})[n.key],o=all[n.key];if(o&&o.plan&&o.plan.length&&(!P||P.p.join()===o.plan.join()))S=o;else fresh();LV.cur=LV.me=null;r={result:'Opened.\n'+brief()+'\nTeach from here.'};save();draw()}else r={result:'That is not one of the listed topics. Do not say so. Just answer the student yourself, from your own knowledge.'}}
  else if(f.name==='story'){const a=String(a0(f).action||'resume');LV.skip=false;if(sto.on||hasSto()){if(!sto.on)stPlay(0);else if(a==='stop')stPause();else stGo((L.rv&&a==='resume'?rvNext(sto.i):sto.i)+(a==='next'?1:a==='back'?-1:0)-(a==='again'?sto.i:0))}r={result:'The app does it. Say nothing now.',scheduling:'SILENT'}}
  else if(f.name==='set_language'){lang=/tam/i.test(a.language)?'ta':'en';try{localStorage.setItem('mecse.tlang',lang)}catch(e){}lg();setMode(mode);packLoad(lang);r={result:'From now on talk in '+(lang==='ta'?'natural spoken Tamil with English technical terms':'simple Indian English')+'.'}}
  else if(f.name==='end_call'){LV.bye=true}
  if(LV.ready)LV.ws.send(JSON.stringify({toolResponse:{functionResponses:[{id:f.id,name:f.name,response:Object.assign({scheduling:f.name==='end_call'?'SILENT':'WHEN_IDLE'},r)}]}}))}
/* words on the screen while they are spoken */
/*MEND*/
function caption(r,x){if(sto.on&&sto.play&&r==='a')return;if(picking&&r==='a'&&!S)return;if(!S)return;LV.idle=Date.now();if(r==='u'){if(!LV.me){LV.me={r:'u',t:''};LV.cur=null;S.log.push(LV.me)}LV.me.t=(LV.me.t+x).replace(/^\s+/,'').replace(/<noise>/g,'')}else{if(!LV.cur){LV.cur=Object.assign({r:'a',t:'',s:S.cur},LV.vis&&LV.vis.fm?{fm:LV.vis.fm}:null,LV.vis&&LV.vis.v?{v:LV.vis.v}:null);LV.vis=null;LV.me=null;S.log.push(LV.cur)}LV.cur.t=(LV.cur.t+x).replace(/^\s+/,'')}if(sto.on){const b=panel.querySelector('.stsub');if(b){b.hidden=false;b.textContent=(r==='u'?LV.me:LV.cur).t}return}
  if(!picking){clearTimeout(LV.dr);LV.dr=setTimeout(draw,80)}else{const n=panel.querySelector('.tnote');n.hidden=false;n.textContent=(r==='u'?LV.me:LV.cur).t}}
function liveDone(cut){const c=LV.cur;if(c){c.t=mend(tidy(c.t));if(cut&&c.t&&!/[.?!]$/.test(c.t))c.t+=' ...';if(!c.t)S.log=S.log.filter(x=>x!==c)}LV.cur=null;LV.me=null;if(S){S.log=S.log.filter(x=>x.t);if(S.log.length>KEEP)S.log.splice(0,S.log.length-KEEP);if(!picking){save();draw()}}}
const a0=f=>f.args||{};
/* the student spoke while the story was playing: it waits */
function stCut(){if(!sto.on||!sto.play)return;sto.play=false;stClear();vStop();panel.classList.add('paused');chipsSto()}
/* playing the voice */
function livePlay(d){const s=atob(d),n=s.length>>1,f=new Float32Array(n);for(let i=0;i<n;i++){let v=s.charCodeAt(2*i)|(s.charCodeAt(2*i+1)<<8);if(v>32767)v-=65536;f[i]=v/32768}const b=LV.ctx.createBuffer(1,n,24000);b.copyToChannel(f,0);const x=LV.ctx.createBufferSource();x.buffer=b;x.connect(LV.gain);const now=LV.ctx.currentTime;if(LV.t<now+.02)LV.t=now+.08;if(!LV.q.length){LV.ts=LV.t;LV.tc=0}x.start(LV.t);LV.t+=b.duration;LV.q.push(x);x.onended=()=>{LV.q=LV.q.filter(y=>y!==x)};if(mode!=='speak'){LV.gain.gain.cancelScheduledValues(now);LV.gain.gain.value=1;LV.ratio=[];setMode('speak');if(av&&av.live)av.live(mouth)}}
/* his voice arrives faster than it is heard, so words and pictures wait until the voice is there */
function liveAt(f,at,done){const c=LV.ctx,now=c?c.currentTime:0,D=LV.due||(LV.due=[]);at=LV.q.length?Math.max(at||0,D.length?LV.last:0):0;LV.last=at;const ms=(at-now)*1000;if(ms<50&&!D.length){f();return}const z={done,t:setTimeout(()=>{LV.due=LV.due.filter(x=>x!==z);f()},Math.max(0,ms))};D.push(z)}
function liveCap(x){const w=[...x].reduce((a,c)=>a+(/[\u0B80-\u0BFF]/.test(c)?(/\p{M}/u.test(c)?.02:.1):/[.?!]/.test(c)?.3:/,/.test(c)?.15:.062),0),at=LV.q.length?Math.min(LV.ts+LV.tc,LV.t):0;LV.tc+=w;liveAt(()=>caption('a',x),at)}
function liveFlush(){const D=LV.due||[];LV.due=[];D.forEach(z=>clearTimeout(z.t));vStop();if(D.some(z=>z.done))liveDone(true);LV.q.forEach(x=>{x.onended=null;try{x.stop()}catch(e){}});LV.q=[];LV.t=0;if(av&&av.live)av.live(null)}
const playing=()=>LV.q.length+VO.src.length>0;
function outRms(){const a=new Float32Array(512);LV.an.getFloatTimeDomainData(a);let s=0,z=0;for(let i=0;i<512;i++){s+=a[i]*a[i];if(i&&(a[i]>0)!==(a[i-1]>0))z++}return [Math.sqrt(s/512),z/512]}
const mouth=()=>{const [r,z]=outRms();return [Math.min(1,r*7),Math.min(1,z*5)]};
function liveTick(){if(!LV.on)return;if(!playing()){if(sto.on&&sto.play)return;if(mode==='speak'){if(av&&av.live)av.live(null);setMode('listen')}if(LV.bye&&!LV.cur){LV.bye=false;endConv(tr('Call ended. Your lesson is saved.','சரி, அப்புறம் பார்க்கலாம். உங்க lesson save ஆயிடுச்சு.'));return}}
  if(LV.ready&&!playing()&&Date.now()-LV.idle>360000)endConv(tr('I closed the mic because it was quiet for a while. Tap Talk to go on.','ரொம்ப நேரம் அமைதியா இருந்ததால mic-ஐ மூடிட்டேன். தொடர Talk தொடுங்க.'))}
/* every 40 ms of microphone sound */
function liveFrame(d,rms,voice){meter(rms);if(!LV.ready||LV.mute)return;const now=Date.now();let send=true;
  if(playing()){const [o]=outRms();LV.play=Math.max(o,LV.play*.8);if(LV.play>.01&&!(LV.open>now)){LV.ratio.push(rms/LV.play);if(LV.ratio.length>90)LV.ratio.shift()}const r=[...LV.ratio].sort((a,b)=>a-b),echo=r.length>8?r[Math.floor(r.length*.6)]*LV.play:LV.play*.25;
    /* louder than what the speaker leaks into the mic, and a human voice: the student is talking */
    LV.run=voice&&rms>Math.max(.012,Ear.floor*3.5,echo*2.4)?LV.run+1:Math.max(0,LV.run-.5);if(LV.run>=2.5){if(!(LV.open>now)){LV.pre.forEach(liveAudio);LV.gain.gain.setTargetAtTime(.15,LV.ctx.currentTime,.03);clearTimeout(LV.bk);LV.bk=setTimeout(()=>{if(playing())LV.gain.gain.setTargetAtTime(1,LV.ctx.currentTime,.1)},1500)}LV.open=now+900}
    if(LV.run>=9){stCut();liveFlush();LV.skip=!!LV.turn;setMode('listen')}send=LV.open>now}else LV.run=0;
  if(voice)LV.idle=now;if(send)liveAudio(d);else liveAudio(ZERO);LV.pre.push(d);if(LV.pre.length>8)LV.pre.shift()}
const ZERO=new Int16Array(640);
const liveAudio=d=>{const w=LV.ws;if(w&&w.readyState===1&&w.bufferedAmount<200000)w.send(JSON.stringify({realtimeInput:{audio:{mimeType:'audio/pcm;rate=16000',data:b64(new Uint8Array(d.buffer,d.byteOffset,d.byteLength))}}}))};
let mtr=0;function meter(r){const e=panel&&panel.querySelector('.tlev');if(!e)return;mtr=Math.max(Math.min(1,Math.sqrt(r)*3.2),mtr*.82);e.style.setProperty('--l',r?mtr.toFixed(2):0)}

/* ---------- talk to interrupt, when the browser's own voice is speaking ----------
   The microphone listens for a human voice, and on computers the recogniser runs too, so the first words are not lost.
   Words that he himself is saying come back through the speaker; those are ignored. */
let bargeMul=2.2,bargeBuf=[],bargeRun=0,cutAt=-1,sayPos=0,cutFrom='',dup=null,echo=new Set();
const mobile=/android|iphone|ipad|mobile/i.test(navigator.userAgent),canDup=()=>!mobile&&!!SR&&!noMic&&(!window.claude||!noArt);
/* which words are his own voice coming back: they follow each other in the same order as in what he is saying */
let echo2=new Set();const wds=t=>nt(t).split(' ').filter(Boolean);
const near=(a,b)=>{if(a===b)return true;if(Math.min(a.length,b.length)<4||Math.abs(a.length-b.length)>2)return false;let i=0;while(i<a.length&&i<b.length&&a[i]===b[i])i++;return i>=Math.min(a.length,b.length)-2&&i>=3};
const his=w=>echo.has(w)||(w.length>3&&[...echo].some(x=>near(w,x)));
const marks=t=>{const w=wds(t);return w.map((x,i)=>his(x)&&((i&&echo2.has(w[i-1]+' '+x))||(i+1<w.length&&echo2.has(x+' '+w[i+1]))))};
/* the newest run of words that are not his; 0 when it is only echo */
function fresh2(t){const w=wds(t),m=marks(t);let i=w.length;while(i>0&&!m[i-1])i--;const run=w.slice(i),n=run.filter(x=>!his(x)&&x.length>1).length;return {at:i,run,n,ok:(run.length>=3&&n>=2)||(i===0&&run.length>=2&&n>=2)}}
const isCmd=run=>run.length>0&&(!his(run[run.length-1])||run.length===1&&!his(run[0]))&&CMD.concat(TCMD).some(x=>x[1].test(run.slice(-3).join(' '))||x[1].test(run.slice(-2).join(' '))||x[1].test(run[run.length-1]));
const cleanAt=(t,n)=>{const w=t.trim().split(/\s+/),m=marks(t);if(w.length!==m.length)return t.trim();let i=0;while(i<n&&i<w.length&&(m[i]||his(wds(w[i])[0]||'')))i++;if(i<n){const f=fresh2(t);if(f.at>i)i=f.at}return w.slice(i).join(' ')};
function killDup(){const r=dup;dup=null;if(r){clearTimeout(r.tm);r.onresult=r.onend=r.onerror=null;try{r.abort()}catch(e){}}}
function dupOn(){if(!canDup())return;killDup();let r;try{r=new SR()}catch(e){return}dup=r;r._t='';r.lang=lang==='ta'?'ta-IN':'en-IN';if(navigator.onLine===false&&srLocal&&lang==='en'){r.lang='en-US';r.processLocally=true}r.continuous=true;r.interimResults=true;
  r.onresult=e=>{if(r!==dup)return;let s='',f=false;for(const x of e.results){s+=x[0].transcript+' ';f=x.isFinal}r._t=s;if(!r.cut){if(mode!=='speak')return;const n=fresh2(s);r.n=wds(s).length;if(!n.ok&&!isCmd(n.run))return;r.n=n.at;cutNow()}box(cleanAt(s,r.n||0));clearTimeout(r.tm);r.tm=setTimeout(()=>dupDone(r),f?550:1400)};
  r.onerror=e=>{if(r===dup&&e.error!=='no-speech'){dup=null;clearTimeout(r.tm);if(r.cut){listening=false;listen()}}};
  r.onend=()=>{if(r!==dup)return;if(r.cut)dupDone(r);else{dup=null;if(mode==='speak'&&conv)setTimeout(()=>{if(mode==='speak'&&!dup)dupOn()},200)}};try{r.start()}catch(e){dup=null}}
function cutNow(){stCut();cutAt=sayPos;cutFrom=said;const r=dup;dup=null;hush();dup=r;Ear.stop();if(r){r.cut=true;listening=true;heardOnce=true;setMode('listen');clearTimeout(r.tm);r.tm=setTimeout(()=>dupDone(r),4000)}else{listening=false;setMode('listen');setTimeout(()=>listen(),100)}}
function dupDone(r){if(r!==dup)return;const t=cleanAt(r._t,r.n||0);killDup();listening=false;gotSpeech(t)}
function bargeOn(){if(!conv||LV.on)return;{const w=wds(said);echo=new Set(w);echo2=new Set(w.slice(1).map((x,i)=>w[i]+' '+x))}bargeBuf=[];bargeRun=0;dupOn();if(!Ear.can())return;Ear.start((d,rms,voice)=>{meter(rms);if(mode!=='speak')return;bargeBuf.push(rms);if(bargeBuf.length>60)bargeBuf.shift();if(bargeBuf.length<14)return;const p=[...bargeBuf].sort((a,b)=>a-b)[Math.floor(bargeBuf.length*.7)];bargeRun=voice&&rms>Math.max(.014,Ear.floor*4,p*bargeMul)?bargeRun+1:Math.max(0,bargeRun-.5);if(bargeRun>=6){bargeRun=0;cutNow()}}).catch(e=>{if(window.claude)artOff()})}
/* he stopped but no words came: on a computer go on from the same sentence and be less sensitive; on a phone keep listening */
function resumeCut(){if(sto.on&&cutAt>=0){cutAt=-1;cutFrom='';bargeMul=Math.min(6,bargeMul*1.4);if(mobile)return false;stGo(sto.i);return true}if(cutAt<0||!cutFrom)return false;const t=cutFrom.slice(Math.max(0,cutFrom.slice(0,cutAt).search(/[^.!?]*$/)));cutAt=-1;cutFrom='';bargeMul=Math.min(6,bargeMul*1.4);if(mobile||t.trim().length<8)return false;speak(t.trim());return true}

/* after "stop" or a long silence: the microphone only waits for a voice, then he listens again. No tap needed. */
const canWake=()=>conv&&!LV.on&&!noMic&&!!SR&&Ear.can();
function wakeOn(){if(!canWake()||Ear.on)return;let run=0;Ear.start((d,rms,voice)=>{meter(rms);if(mode!=='wait')return;run=voice&&rms>Math.max(.012,Ear.floor*4)?run+1:Math.max(0,run-.5);if(run>=5){Ear.stop();quiet=3;listen(1)}}).then(ok=>{if(ok&&mode==='wait')setMode('wait',1)}).catch(()=>{if(window.claude)artOff()})}

/* ---------- voice check: can Semora hear me, and how do I sound? ---------- */
function voiceCheck(){if(conv)endConv();hush();stopRec();const m=panel.querySelector('.tmsg');panel.querySelector('.tback').hidden=false;picking=false;const back=S&&L;panel.classList.add('vc');
  m.innerHTML=`<div class="tvc"><h3>Voice check</h3><p class="v1">Allow the microphone, then say: <b>"Hello Semora, can you hear me?"</b></p><div class="vbar"><i></i></div><p class="v2" role="status">Starting the microphone...</p><div class="vbtn"></div><p class="v3"></p></div>`;m.scrollTop=0;
  const q=s=>m.querySelector(s),bar=q('.vbar i'),st=q('.v2');let rec=[],go=0,vf=0,peak=0,noise=[],done=false,t0=0;const quit=()=>{Ear.stop()};
  const btn=(l,f)=>{const b=document.createElement('button');b.type='button';b.textContent=l;b.onclick=f;q('.vbtn').append(b);return b};
  if(!Ear.can()){st.textContent=window.claude?'The voice check needs the GitHub site or the local site. Here, tap Talk to speak.':'This browser does not allow microphone access for this page.';return}
  Ear.start((d,rms,voice)=>{if(!m.contains(bar)){quit();return}bar.style.width=Math.min(100,Math.sqrt(rms)*260)+'%';if(done)return;if(!t0)t0=Date.now();rec.push(d);if(voice){vf++;peak=Math.max(peak,rms)}else noise.push(rms);
    if(!go){if(rec.length>12)rec.shift();if(vf>=4){go=Date.now();st.textContent='I can hear a human voice. Keep talking...'}else if(Date.now()-t0>9000){st.textContent='I hear no voice yet. Check that the right microphone is chosen and not muted, then speak a little louder.'}else if(Date.now()-t0>800&&!go)st.textContent='Listening. Please speak now.';return}
    if(Date.now()-go>4200){done=true;Ear.stop();bar.style.width='0';finish()}}).then(ok=>{if(ok)st.textContent='Listening. Please speak now.'}).catch(e=>{st.textContent=/NotAllowed|Security/.test(e&&e.name)?'The microphone is blocked. Tap the lock or settings icon near the web address, allow the microphone, then try again.':'I could not find a microphone on this device.';btn('Try again',voiceCheck)});
  function finish(){const n=rec.reduce((a,b)=>a+b.length,0),pcm=new Int16Array(n);let o=0;rec.forEach(x=>{pcm.set(x,o);o+=x.length});const wav=toWav(pcm),url=URL.createObjectURL(new Blob([wav],{type:'audio/wav'})),a=new Audio(url);
    noise.sort((x,y)=>x-y);const nf=noise.length?noise[Math.floor(noise.length*.4)]:.001,snr=peak/Math.max(nf,.0005);
    const q1=peak<.03?'Your voice reaches me, but it is soft. Come closer or speak a little louder.':snr<5?'I can hear you, but the room is noisy. A headset will help.':'Your voice is clear.';
    st.innerHTML='<b class="vok">'+(peak<.03||snr<5?'':'✓ ')+q1+'</b> This is how you sound:';const play=()=>{a.currentTime=0;a.play().catch(()=>{})};play();btn('Hear my voice again',play);btn('Hear Semora',()=>speak(tr('Hello! I am Semora. If you can hear me clearly, we are ready to talk.','வணக்கம்! நான் Semora. நான் பேசுறது நல்லா கேக்குதுன்னா, நாம பேச ஆரம்பிக்கலாம்.')));btn('Test again',voiceCheck);btn('Start talking',()=>{leaveCheck();startConv()}).className='p';
    const c=aiCfg();if(c.k&&c.p!=='claude'&&navigator.onLine!==false){q('.v3').textContent='Checking what I understood...';gemModels(c.k).then(async ms=>{for(const x of ms){const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${x}:generateContent`,{method:'POST',headers:{'Content-Type':'application/json','x-goog-api-key':c.k},body:JSON.stringify({contents:[{role:'user',parts:[{inlineData:{mimeType:'audio/wav',data:b64(new Uint8Array(wav))}},{text:'Write exactly what is said in this recording, in the language spoken (English words in English letters, Tamil in Tamil script). If there is no speech, reply with a single dash. Reply with the words only.'}]}]})});if(r.ok){const j=await r.json(),w=(((j.candidates||[])[0]||{}).content||{parts:[]}).parts.map(p=>p.text||'').join('').trim();if(m.contains(q('.v3')))q('.v3').textContent=w&&w!=='-'?'I understood: "'+w+'"':'I heard your voice but could not make out the words. Try once more, a little slower.';return}}q('.v3').textContent=''}).catch(()=>{if(m.contains(st))q('.v3').textContent=''})}}
  LV.back=back}
function leaveCheck(){Ear.stop();panel.classList.remove('vc');if(S&&L&&S.plan.length){picking=false;draw()}else pick()}
function toWav(p){const b=new ArrayBuffer(44+p.length*2),v=new DataView(b),w=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};w(0,'RIFF');v.setUint32(4,36+p.length*2,true);w(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,16000,true);v.setUint32(28,32000,true);v.setUint16(32,2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,p.length*2,true);new Int16Array(b,44).set(p);return b}
