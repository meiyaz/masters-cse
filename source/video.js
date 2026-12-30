/* the tutor below has its own function named cloud, so the database gets a second name */
var DBC=cloud;
/* ---------- videos: worked examples, animations and demos, played inside the page ----------
   VID.v: topic -> videos, VID.q: subject -> question number in the bank -> videos, VID.m: video -> language, minutes, short */
var VID=/*VIDEOS*/;
function vids(k){const [s,i]=k.split('#');return ((i===undefined?VID.v[k]:(VID.q[s]||{})[i])||'').split(' ').filter(Boolean)}
function vMeta(id){const [l,m,s]=(VID.m[id]||'e').split(',');return {l:l==='t'?'Tamil':'English',m:+m||0,s:!!s}}
function vLang(id){return vMeta(id).l}
function vCap(id){const v=vMeta(id);return v.l+(v.s?' short':v.m?' · '+v.m+' min':'')}
var PLAY='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M8 5v14l11-7z"/></svg>';
/* the real title and channel, asked from YouTube once and kept; a video that was removed is hidden */
async function vInfo(id){const K='mecse.vt',c=(()=>{try{return JSON.parse(localStorage.getItem(K)||'{}')}catch(e){return {}}})();if(c[id])return c[id];
  try{const r=await fetch('https://www.youtube.com/oembed?format=json&url='+encodeURIComponent('https://www.youtube.com/watch?v='+id));if(!r.ok)return /^(401|403|404)$/.test(r.status)?{gone:1}:null;const j=await r.json(),v={t:String(j.title||'').replace(/#[^\s,]+,?/g,'').replace(/[\u2013\u2014]/g,'-').replace(/,\s*(?=[-|,]|$)/g,' ').replace(/\p{Extended_Pictographic}|\uFE0F/gu,'').replace(/\|+/g,'|').replace(/[\s|,.-]+$/,'').replace(/\s+/g,' ').trim(),a:j.author_name||''};try{c[id]=v;localStorage.setItem(K,JSON.stringify(c))}catch(e){}return v}catch(e){return null}}
function addVideos(root){if(!VID||!PLAY)return;root.querySelectorAll('.topic').forEach(t=>{const c=t.querySelector('input.tk'),h=t.querySelector('h4');if(!c||!h||t.querySelector('.vb'))return;const b=vBtn(c.dataset.k.replace(/^t:/,''));if(b)h.after(b)});
  /* questions: in the lists they are inside the answer, in a paper they are under the question */
  root.querySelectorAll('.qa').forEach(q=>{const i=q.querySelector('input[data-ks]'),a=q.querySelector('.ans');if(!i||!a||q.querySelector('.vb'))return;const b=vBtn(vKey(i.dataset.ks.split('|')[0]));if(b)a.before(b)});
  root.querySelectorAll('.doc h3[data-q]').forEach(h=>{if(h.nextElementSibling&&h.nextElementSibling.matches('.vb'))return;const c=h.querySelector('input[data-k]'),b=c&&vBtn(vKey(c.dataset.k));if(b)h.after(b)})}
/* the question in the bank that an entry of the checklist belongs to */
function vKey(k){const b=/^b:([a-z]+):(\d+)$/.exec(k);if(b){const B=D.bank[b[1]]||[];let n=-1;const i=B.findIndex(x=>x.x&&++n===+b[2]);return i<0?'':b[1]+'#'+i}
  const m=/^q:([a-z]+)-/.exec(k),s=m&&subj(m[1]),x=s&&kit(s)[k];return x?m[1]+'#'+D.bank[m[1]].indexOf(x.it):''}
function vBtn(k){const L=k?vids(k):[];if(!L.length)return null;const b=document.createElement('div');b.className='vb';b.dataset.v=k;b.innerHTML=`<button type="button" class="vgo" aria-expanded="false">${PLAY}<span>${vWatch(L)}</span></button>`;return b}
function vWatch(L){return 'Watch <small>'+vCap(L[0])+(L.length>1?' +'+(L.length-1)+' more':'')+'</small>'}
function stopVideo(){document.querySelectorAll('.vb.on').forEach(b=>{b.classList.remove('on');const p=b.querySelector('.vp');if(p)p.remove();const g=b.querySelector('.vgo');g.setAttribute('aria-expanded','false');g.querySelector('span').innerHTML=vWatch(vids(b.dataset.v))})}
function openVideo(b){stopVideo();if(window.semoraQuiet)semoraQuiet();const L=vids(b.dataset.v);b.classList.add('on');const g=b.querySelector('.vgo');g.setAttribute('aria-expanded','true');g.querySelector('span').textContent='Close video';
  const p=document.createElement('div');p.className='vp';const name=vCap;
  p.innerHTML=`<div class="vf"></div><p class="vt"></p>${L.length>1?`<div class="vl" role="group" aria-label="More videos">${L.map(id=>`<button type="button" data-id="${id}">${name(id)}</button>`).join('')}</div>`:''}`;b.append(p);playVid(b,L[0]);
  L.forEach(id=>vInfo(id).then(v=>{if(v&&v.gone&&p.isConnected){const x=p.querySelector(`[data-id="${id}"]`);if(x)x.remove();if(b.dataset.id===id){const nx=p.querySelector('[data-id]');if(nx)playVid(b,nx.dataset.id);else{p.querySelector('.vf').innerHTML='<p class="vno">This video is no longer on YouTube.</p>'}}}}))}
function playVid(b,id){b.dataset.id=id;const f=b.querySelector('.vf'),t=b.querySelector('.vt');f.classList.toggle('sh',vMeta(id).s);b.querySelectorAll('.vl button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.id===id));const w='https://www.youtube.com/watch?v='+id;
  if(navigator.onLine===false){f.innerHTML='<p class="vno">Videos need internet. The notes and the lessons of Semora work without it.</p>';t.textContent='';return}
  if(window.claude){f.innerHTML=`<p class="vno">Videos play inside the page on the Semora site. Here, <a href="${w}" target="_blank" rel="noopener">open it on YouTube</a>.</p>`;t.textContent='';return}
  f.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&playsinline=1&rel=0" title="Video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>`;t.textContent=vLang(id);
  vInfo(id).then(v=>{if(v&&v.t&&b.dataset.id===id&&t.isConnected){t.innerHTML=`${esc(v.t)} <small>${esc(v.a)}</small>`;const i=f.querySelector('iframe');if(i)i.title=v.t}})}
document.addEventListener('click',e=>{const g=e.target.closest('.vgo');if(g){const b=g.closest('.vb');b.classList.contains('on')?stopVideo():openVideo(b);return}const x=e.target.closest('.vl button');if(x)playVid(x.closest('.vb'),x.dataset.id)});
/* closing an answer stops its video */
document.addEventListener('toggle',e=>{const d=e.target;if(d.matches&&d.matches('.qa details')&&!d.open&&d.querySelector('.vb.on'))stopVideo()},true);
/* open the video of one topic from anywhere, for example from the tutor */
function goVideo(k){const [sid,u,i]=k.split(':'),s=SEM.subjects.find(x=>x.sid===sid),h=s.kind==='lab'?sid+'-notes':sid+'-u'+(+u+1);pendingGo=`n-${u}-${i}`;if(location.hash==='#'+h)route();else location.hash=h;let n=0;const w=setInterval(()=>{const b=document.querySelector(`.vb[data-v="${k}"]`);if(b||++n>30){clearInterval(w);if(b){openVideo(b);b.closest('.topic').scrollIntoView({block:'start'})}}},100)}
addVideos(view);/* the first page is drawn before this line runs */
