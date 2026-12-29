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
self.oninstall = (e) =>
  e.waitUntil(caches.open("names-v1").then((c) => c.addAll(assets)));
self.onfetch = (e) => {
  if (assets.includes(e.request.url))
    e.respondWith(
      caches
        .open("names-v1")
        .then(async (c) => (await c.match(e.request)) || fetch(e.request)),
    );
};
