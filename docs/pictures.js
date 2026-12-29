'use strict';
// Pictures in projects. The bytes live in IndexedDB; a project's file only holds a short text that points to them,
// 'image/png 800x600 123456 <hash>', so projects and history stay small. Same picture, same hash: stored once.
globalThis.PC = globalThis.PC || {};
(() => {
  const DB = 'pocketcode:pictures'; // prefix: every <user>.github.io project shares one storage
  const SIDE = 1600; // longest side after shrinking, plenty for a phone page
  const KEEP = 1000000; // bytes: a png, gif or webp up to this size goes in untouched
  const DAY = 86400000;
  PC.PICTURE_LIMIT = 5000000; // one picture
  const TYPES = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', webp: 'image/webp' };
  const here = new Map(); // hash -> { bytes, type }

  const parse = (text) => {
    const [type, size, bytes, hash] = String(text).split(' ');
    return Object.values(TYPES).includes(type) && /^[0-9a-f]{64}$/.test(hash || '') ? { type, size, bytes: +bytes, hash } : null;
  };

  let opened;
  const store = (mode, act) => (opened ||= new Promise((done, fail) => {
    const ask = indexedDB.open(DB, 1);
    ask.onupgradeneeded = () => ask.result.createObjectStore('pictures');
    ask.onsuccess = () => done(ask.result);
    ask.onerror = () => fail(ask.error);
  }).catch((e) => { opened = null; throw e; })).then((db) => new Promise((done, fail) => {
    const t = db.transaction('pictures', mode);
    const ask = act(t.objectStore('pictures'));
    t.oncomplete = () => done(ask?.result);
    t.onerror = t.onabort = () => fail(t.error);
  }));

  async function decode(blob) {
    const url = URL.createObjectURL(blob);
    try {
      const img = Object.assign(new Image(), { src: url });
      await img.decode();
      return img;
    } finally { URL.revokeObjectURL(url); }
  }

  // Redrawing makes a camera photo small, and drops what is hidden in it, such as where it was taken.
  async function shrink(img, type) {
    const scale = Math.min(1, SIDE / Math.max(img.naturalWidth, img.naturalHeight));
    const canvas = Object.assign(document.createElement('canvas'), { width: Math.max(1, Math.round(img.naturalWidth * scale)), height: Math.max(1, Math.round(img.naturalHeight * scale)) });
    canvas.getContext('2d').drawImage(img, 0, 0, canvas.width, canvas.height);
    const blob = await new Promise((done) => { canvas.toBlob(done, type, 0.82); });
    if (!blob) throw new Error('This picture is too big for this browser.');
    return { blob, size: canvas.width + 'x' + canvas.height };
  }

  PC.pictures = {
    // Any picture the browser can open, as { name, text }. asIs: from a zip, so keep the file exactly when it fits.
    async add(name, bytes, asIs) {
      const ext = PC.ext(name);
      let blob = new Blob([bytes], { type: TYPES[ext] || '' });
      const img = await decode(blob); // throws when it is no picture
      let type = TYPES[ext];
      let size = img.naturalWidth + 'x' + img.naturalHeight;
      const fits = type && (asIs ? bytes.length <= PC.PICTURE_LIMIT : type !== 'image/jpeg' && bytes.length <= KEEP);
      if (!fits) {
        ({ blob, size } = await shrink(img, type === 'image/png' ? type : 'image/jpeg'));
        type = blob.type;
      }
      const data = new Uint8Array(await blob.arrayBuffer());
      if (data.length > PC.PICTURE_LIMIT) throw new Error('This picture is too big.');
      const hash = [...new Uint8Array(await crypto.subtle.digest('SHA-256', data))].map((b) => b.toString(16).padStart(2, '0')).join('');
      await store('readwrite', (s) => s.put({ bytes: data, type, at: Date.now() }, hash));
      here.set(hash, { bytes: data, type });
      navigator.storage?.persist?.().catch(() => {}); // ask the browser not to clean up on its own
      const right = TYPES[ext] === type ? name : name.replace(/\.[^.]*$/, '') + (type === 'image/png' ? '.png' : '.jpg');
      return { name: right, text: [type, size, data.length, hash].join(' ') };
    },
    // Bring the pictures of these files into memory. One that is gone stays undefined in get().
    load: (files) => Promise.all(files.map(async (f) => {
      const p = PC.isPicture(f.name) && parse(f.text);
      if (!p || here.has(p.hash)) return;
      const got = await store('readonly', (s) => s.get(p.hash)).catch(() => null);
      if (got) here.set(p.hash, got);
    })),
    ready: (files) => files.every((f) => !PC.isPicture(f.name) || here.has(parse(f.text)?.hash)),
    get: (text) => here.get(parse(text)?.hash),
    about(text) {
      const p = parse(text);
      return p ? p.size.replace('x', ' x ') + ', ' + (p.bytes < 1e6 ? Math.max(1, Math.round(p.bytes / 1000)) + ' KB' : (p.bytes / 1e6).toFixed(1) + ' MB') : 'unreadable';
    },
    // As a data: address, or '' when the picture is gone.
    url(text) {
      const p = here.get(parse(text)?.hash);
      if (!p) return '';
      let raw = '';
      for (let i = 0; i < p.bytes.length; i += 32768) raw += String.fromCharCode(...p.bytes.subarray(i, i + 32768));
      return 'data:' + p.type + ';base64,' + btoa(raw);
    },
    // Drop what no project or version points to any more. A day's grace: another tab may be about to save.
    async tidy() {
      const all = Object.keys(localStorage).filter((k) => k.startsWith('pocketcode:')).map((k) => localStorage.getItem(k)).join('\n');
      const old = [];
      await store('readonly', (s) => {
        s.openCursor().onsuccess = ({ target: { result: c } }) => {
          if (!c) return;
          if (!all.includes(c.key) && c.value.at < Date.now() - DAY) old.push(c.key);
          c.continue();
        };
      });
      if (old.length) await store('readwrite', (s) => { old.forEach((k) => s.delete(k)); });
      return old.length;
    },
  };
})();
