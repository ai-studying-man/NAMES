const assets = [
  "./",
  "index.html",
  "192.png",
  "512.png",
  "manifest.webmanifest",
  "worker.min.js",
  "tesseract.min.js",
  "kor.traineddata",
  "eng.traineddata",
  "tesseract-core-lstm.wasm.js",
].map((x) => new URL(x, self.registration.scope).href);
const cacheName = "names-v6-install";
self.oninstall = (e) =>
  e.waitUntil(
    (async () => {
      const cache = await caches.open(cacheName);
      await cache.addAll(
        assets.map((url) => new Request(url, { cache: "reload" })),
      );
      await self.skipWaiting();
    })(),
  );
self.onactivate = (e) =>
  e.waitUntil(
    (async () => {
      for (const key of ["names-v1", "names-v2-ocr", "names-v3-batch","names-v4-display","names-v5-welcome"]) {
        const old = await caches.open(key);
        await Promise.all(assets.map((url) => old.delete(url)));
      }
      await self.clients.claim();
    })(),
  );
self.onfetch = (e) => {
  if (e.request.method === "GET" && assets.includes(e.request.url)) {
    e.respondWith(
      caches
        .open(cacheName)
        .then(async (c) => (await c.match(e.request)) || fetch(e.request)),
    );
  }
};
