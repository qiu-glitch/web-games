// keeps the last version for playing without a connection; always asks the network first
const K='yokai-',C=K+'4495c273a7';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','icon-192.png','app.webmanifest'])))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith(K)&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||!r.url.startsWith(self.registration.scope))return;
  e.respondWith((async()=>{const c=await caches.open(C);try{const n=await Promise.race([fetch(r.url,{cache:'no-cache'}),new Promise((_,no)=>setTimeout(()=>no(0),6000))]);if(n.ok&&!r.url.includes('?'))c.put(r.url.split('#')[0],n.clone());return n}catch(x){return(await c.match(r,{ignoreSearch:true}))||fetch(r)}})())});
