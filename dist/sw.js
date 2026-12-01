// MaldivesScore service worker (Batch 27, ROADMAP 80): network-first pages with an offline copy, cache-first versioned assets
const V='ms-df2ec606',CORE=['/','/offline/','/shortlist/','/assets/style.css?v=df2ec606','/assets/app.js?v=df2ec606','/manifest.webmanifest'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/api/'))return;
  if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res}).catch(()=>caches.match(r).then(m=>m||caches.match('/offline/'))));return}
  if(u.pathname.startsWith('/assets/')){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok&&!u.pathname.endsWith('.json')){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res})))}});
