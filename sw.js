// Opens the app without signal. Uses the newest version whenever online.
const C='moms-recipes-1',F=["./", "manifest.webmanifest", "icon-180.png", "icon-512.png", "banana-bread-1.jpg", "banana-bread-2.jpg", "chuck-roast-1.jpg", "chuck-roast-2.jpg", "cube-steaks-1.jpg", "cube-steaks-2.jpg", "egg-casserole-1.jpg", "egg-casserole-2.jpg", "ham-loaf-1.jpg", "hash-browns-1.jpg", "hash-browns-2.jpg", "pork-chops-1.jpg", "sausage-muffins-1.jpg", "sausage-muffins-2.jpg"];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request.url,{cache:'no-cache'}).then(r=>{if(r.ok){const k=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(e.request,k)))}return r})
    .catch(()=>caches.match(e.request).then(r=>r||caches.match('./'))));
});
