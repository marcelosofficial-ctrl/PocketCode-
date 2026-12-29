'use strict';
// A worker of the app itself (not of the pasted code). It gets the Python files once and keeps them for offline use.
// It is a worker because the page may not use the network at all (connect-src 'none' in index.html).
const CACHE = 'pocketcode:python-314.0.8'; // change it together with vendor/pyodide. sw.js leaves this name alone.
const FILES = { api: 'pyodide.js', asm: 'pyodide.asm.mjs', std: 'python_stdlib.zip', wasm: 'pyodide.asm.wasm' };
const TOTAL = 13470000; // bytes of the four files, for the progress number

let got = 0;
async function load(cache, name) {
  const url = 'vendor/pyodide/' + name;
  const hit = await cache?.match(url);
  if (hit) return hit.arrayBuffer();
  const answer = await fetch(url);
  if (!answer.ok) throw new Error('HTTP ' + answer.status);
  const parts = [];
  for (const reader = answer.body.getReader(); ;) {
    const { done, value } = await reader.read();
    if (done) break;
    parts.push(value);
    got += value.length;
    postMessage({ percent: Math.min(99, Math.floor((got / TOTAL) * 100)) });
  }
  const all = await new Blob(parts).arrayBuffer();
  await cache?.put(url, new Response(all)).catch(() => {}); // no room: it still runs, but needs the internet next time
  return all;
}

(async () => {
  try {
    const cache = await caches.open(CACHE).catch(() => null);
    const names = Object.keys(FILES);
    const out = await Promise.all(names.map((k) => load(cache, FILES[k])));
    postMessage({ files: Object.fromEntries(names.map((k, i) => [k, out[i]])) }, out);
    for (const k of await caches.keys()) if (k.startsWith('pocketcode:python-') && k !== CACHE) await caches.delete(k);
  } catch (e) { postMessage({ failed: String(e.message || e) }); }
})();
