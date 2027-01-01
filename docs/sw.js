'use strict';
// Offline cache. BUMP VERSION whenever any file in FILES changes, or users keep the old one.
const VERSION = 'pocketcode:v5.6';
const FILES = ['./', 'index.html', 'style.css', 'app.js', 'output.js', 'motion.js', 'panels.js', 'changes.js', 'ask.js', 'extras.js', 'store.js', 'pictures.js', 'zip.js', 'modules.js', 'assets.js', 'scripts.js', 'link.js', 'python.js', 'python-driver.js', 'load.js', 'libs.js', 'versions.js', 'inside.js', 'asks.js', 'runner.js', 'guard.js', 'report.js', 'reply.js', 'bare.js', 'editor.js', 'vendor/acorn.js', 'vendor/fflate.js', 'vendor/libs/sucrase.js',
  'manifest.webmanifest', 'icon.svg', 'art.svg', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'tests.html', 'tests.js'];

self.addEventListener('install', (e) => e.waitUntil(caches.open(VERSION)
  .then((c) => c.addAll(FILES.map((f) => new Request(f, { cache: 'reload' }))))
  .then(() => self.skipWaiting())));

// Only delete our own old caches: other projects share this origin on github.io. load.js looks after its own.
self.addEventListener('activate', (e) => e.waitUntil(caches.keys()
  .then((keys) => Promise.all(keys.filter((k) => k.startsWith('pocketcode:v') && k !== VERSION).map((k) => caches.delete(k))))
  .then(() => self.clients.claim())));

self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.open(VERSION)
    .then((c) => c.match(e.request, { ignoreSearch: true }))
    .then((hit) => hit || fetch(e.request)));
});
