const CACHE = "ai-akidah-v1";
const FILES = ["/", "/index.html", "/guru.html", "/manifest.json"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)));
  self.skipWaiting();
});

self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.map((k) => { if(k !== CACHE) return caches.delete(k); }))));
  self.clients.claim();
});

self.addEventListener("fetch", (e) => {
  // Jangan cache Google Sheet, Bapak. Biar nilai selalu baru, Bapak.
  if (e.request.url.includes("script.google.com")) return;
  e.respondWith(
    caches.match(e.request).then((res) => res || fetch(e.request).then((r) => {
      let copy = r.clone();
      caches.open(CACHE).then((c) => c.put(e.request, copy));
      return r;
    }).catch(() => caches.match("/index.html")))
  );
});
