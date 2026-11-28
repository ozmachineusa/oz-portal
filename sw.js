/* Minimal service worker: makes the portal installable. Always uses the network (no offline cache of data). */
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',()=>{});
