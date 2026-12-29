'use strict';
// A worker of the app itself (not of the pasted code). It gets big files of the app once and keeps them for offline use.
// It is a worker because the page may not use the network at all (connect-src 'none' in index.html).
// It is told { cache, folder, files: { key: name }, total }. cache is 'pocketcode:<kind>-<version>': sw.js leaves it alone,
// and older versions of the same kind are deleted here. total: bytes, for the progress number.
onmessage = async ({ data: { cache, folder, files, total } }) => {
  let got = 0;
  const load = async (store, name) => {
    const url = folder + name;
    const hit = await store?.match(url);
    if (hit) return hit.arrayBuffer();
    const answer = await fetch(url);
    if (!answer.ok) throw new Error('HTTP ' + answer.status);
    const parts = [];
    for (const reader = answer.body.getReader(); ;) {
      const { done, value } = await reader.read();
      if (done) break;
      parts.push(value);
      got += value.length;
      postMessage({ percent: Math.min(99, Math.floor((got / total) * 100)) });
    }
    const all = await new Blob(parts).arrayBuffer();
    await store?.put(url, new Response(all)).catch(() => {}); // no room: it still runs, but needs the internet next time
    return all;
  };
  try {
    const store = await caches.open(cache).catch(() => null);
    const keys = Object.keys(files);
    const out = await Promise.all(keys.map((k) => load(store, files[k])));
    postMessage({ files: Object.fromEntries(keys.map((k, i) => [k, out[i]])) }, out);
    const kind = cache.slice(0, cache.indexOf('-') + 1);
    for (const k of await caches.keys()) if (k.startsWith(kind) && k !== cache) await caches.delete(k);
  } catch (e) { postMessage({ failed: String(e.message || e) }); }
};
