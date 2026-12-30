// Service worker for the M.E. CSE study portal. Version changes on every build.
const V='mecse-shell-20261230080024';
const SHELL=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/maskable-512.png','icons/apple-touch-icon.png','icons/favicon.png'];
const MORE=['vendor/semora-avatar.js?v=0f6ccc36'];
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
