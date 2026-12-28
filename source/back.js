/* ---------- the phone's Back button ----------
   Back first closes what is open on top (menu, then Semora), and only then leaves the page.
   Moving between tabs of one page is not counted as a new page, and Back returns to the same place in the page. */
(()=>{const H=history,K='mecse.pos',st=()=>{try{return H.state||{}}catch(e){return {}}},lv=()=>st().ov||0;
let pos={},key='',busy=0,later='';try{pos=JSON.parse(sessionStorage.getItem(K)||'{}');H.scrollRestoration='manual'}catch(e){}
const tut=()=>document.querySelector('.tut'),phone=()=>innerWidth<=860;
/* how many layers are open: menu 1; Semora's topic list 1, a topic or the voice check 2 */
function open(){if(!phone())return 0;const t=tut();if(t&&!t.hidden)return t.querySelector('.tback').hidden?1:2;return side.classList.contains('open')?1:0}
function closeTop(){const t=tut();if(t&&!t.hidden){const b=t.querySelector('.tback');(b.hidden?t.querySelector('.tx'):b).click()}else closeSide()}
function tag(){if(!st().k){const k=Date.now().toString(36)+Math.random().toString(36).slice(2,5);try{H.replaceState({k},'')}catch(e){}}key=st().k||''}
function go(n){busy=setTimeout(()=>{busy=0},700);H.go(n)}
function sync(){if(busy)return;const w=open(),h=lv();try{if(w>h)for(let i=h+1;i<=w;i++)H.pushState({k:key,ov:i},'');else if(w<h)go(w-h)}catch(e){}}
const place=()=>{const y=pos[key]||0;scrollTo(0,y);requestAnimationFrame(()=>{if(Math.abs(scrollY-y)>2)scrollTo(0,y)})};
addEventListener('popstate',()=>{if(busy){clearTimeout(busy);busy=0;if(later){const h=later;later='';location.hash=h;return}sync();return}
  const h=lv();if(!st().k)return;for(let i=0;i<3&&open()>h;i++)closeTop();if(open()<h)go(open()-h)});
addEventListener('hashchange',()=>{if(key)pos[key]=Math.round(scrollY);const back=!!st().k&&st().k!==key;if(back){route(true);key=st().k;place()}else{route();tag()}sync()});
/* a link used from the menu, or a tab, takes the place of the current entry */
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a||e.defaultPrevented||e.ctrlKey||e.metaKey||e.shiftKey)return;const h=a.getAttribute('href');if(h.length<2)return;
  if(busy){e.preventDefault();later=h;return}
  if(h===location.hash){if(side.contains(a)&&side.classList.contains('open')){e.preventDefault();closeSide();scrollTo(0,0)}return}
  if(lv()===1||(!lv()&&a.closest('.tabs,.uv'))){e.preventDefault();location.replace(h)}});
let tm=0;addEventListener('scroll',()=>{if(tm)return;tm=setTimeout(()=>{tm=0;if(key)pos[key]=Math.round(scrollY)},120)},{passive:true});
addEventListener('pagehide',()=>{try{const k=Object.keys(pos).slice(-60);sessionStorage.setItem(K,JSON.stringify(Object.fromEntries(k.map(x=>[x,pos[x]]))))}catch(e){}});
/* watch the menu and the tutor, whoever opens or closes them */
const mo=new MutationObserver(()=>{const t=tut();if(t&&!t.dataset.bk){t.dataset.bk=1;mo.observe(t,{attributes:true,attributeFilter:['hidden']});mo.observe(t.querySelector('.tback'),{attributes:true,attributeFilter:['hidden']})}sync()});
mo.observe(side,{attributes:true,attributeFilter:['class']});mo.observe(document.documentElement,{attributes:true,attributeFilter:['class']});
addEventListener('resize',()=>sync());
/* first page: after a reload go back to the same place; the installed app always has Home below it */
const old=st().k;tag();if(old&&pos[old])place();if(lv())go(-lv());
else if(!old&&matchMedia('(display-mode: standalone)').matches&&!/^#?(home)?$/.test(location.hash)){const h=location.hash;try{H.replaceState({k:'home'},'','#home');H.pushState({k:key},'',h)}catch(e){}}
})();
