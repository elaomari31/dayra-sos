/* Keeps the app usable without a network: fresh copy first, saved copy when offline. */
const V='dayra-1',F=['./','index.html','app.js','pwa.js','leaflet.js','leaflet.css','font-arabic.woff2','font-latin.woff2','rabat.json','rabat-streets.json','kenitra.json','kenitra-streets.json','manifest.webmanifest','icon-192.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!=V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin||u.pathname.endsWith('.apk'))return;
  e.respondWith((async()=>{const c=await caches.open(V),a=new AbortController(),t=setTimeout(()=>a.abort(),4000);try{const r=await fetch(e.request,{signal:a.signal});if(r.ok)c.put(e.request,r.clone());return r}catch{return await c.match(e.request,{ignoreSearch:true})||Response.error()}finally{clearTimeout(t)}})())});
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(self.clients.matchAll({type:'window'}).then(l=>l[0]?l[0].focus():self.clients.openWindow('./')))});
