'use strict';
// Projects in and out as .zip (vendor/fflate.js) or as single files.
globalThis.PC = globalThis.PC || {};
(() => {
  const MAX_FILES = 100;
  const ALL_PICTURES = 50000000; // bytes, all pictures of one zip together
  const JUNK = /(^|\/)(\.|__MACOSX\/|node_modules\/|__pycache__\/)/;

  // Pictures that are gone from this browser cannot be packed: PC.pictures.load first.
  // saved: what the project's page keeps in localStorage, as JSON or ''.
  const SAVED = 'pocketcode-saved.json';
  PC.pack = (project, saved = '') => fflate.zipSync(Object.fromEntries([...project.files, ...(saved ? [{ name: SAVED, text: saved }] : [])].map((f) => {
    if (!PC.isPicture(f.name)) return [f.name, fflate.strToU8(f.text)];
    const p = PC.pictures.get(f.text);
    return p && [f.name, [p.bytes, { level: 0 }]]; // already compressed
  }).filter(Boolean)));

  // What a zip of this project would lose, as a sentence, or ''.
  PC.packLoss = (project) => {
    const pictures = project.files.filter((f) => PC.isPicture(f.name));
    const gone = pictures.filter((f) => !PC.pictures.get(f.text)).map((f) => f.name);
    if (gone.length) return 'Not in the zip, because this browser no longer has them: ' + gone.slice(0, 5).join(', ') + (gone.length > 5 ? ' and ' + (gone.length - 5) + ' more.' : '.');
    if (project.files.length > MAX_FILES || pictures.reduce((n, f) => n + PC.pictures.get(f.text).bytes.length, 0) > ALL_PICTURES) return 'It is too big for PocketCode to open again in one piece (100 files, 50 MB of pictures).';
    return '';
  };

  // entries: [name, bytes]. Returns the usable files and the names left out. Everything here is untrusted.
  async function sort(entries, asIs) {
    const files = [];
    const skipped = [];
    let size = 0;
    for (const [name, bytes] of entries) {
      let file = null;
      try {
        if (files.length >= MAX_FILES) { /* full */ }
        else if (PC.isPicture(name) || /\.hei[cf]$/i.test(name)) {
          const got = await PC.pictures.add(name, bytes, asIs);
          if (!PC.badName(got.name, files, true)) file = got;
        } else if (size + bytes.length <= PC.LIMIT && !PC.badName(name, files)) {
          file = { name, text: PC.clean(new TextDecoder('utf-8', { fatal: true }).decode(bytes)) };
          size += bytes.length;
        }
      } catch { /* not text, not a picture, or no room */ }
      if (file) files.push(file);
      else skipped.push(name);
    }
    return { files, skipped };
  }

  PC.unpack = async (bytes) => {
    const skipped = [];
    let count = 0;
    let size = 0;
    let pictures = 0;
    const found = Object.entries(fflate.unzipSync(bytes, {
      filter: (f) => {
        const name = f.name.replace(/\\/g, '/');
        if (name.endsWith('/') || JUNK.test(name)) return false;
        if (name.split('/').pop() === SAVED && f.originalSize < 3100000) return true; // has its own limit: PC.saved
        // Before unpacking, and in total: a small zip can hold thousands of huge files.
        const picture = PC.isPicture(name);
        const good = count < MAX_FILES && !PC.badName(name.split('/').pop(), [], picture)
          && (picture ? pictures + f.originalSize <= ALL_PICTURES : size + f.originalSize <= PC.LIMIT);
        if (!good) { skipped.push(name); return false; }
        count += 1;
        if (picture) pictures += f.originalSize; else size += f.originalSize;
        return true;
      },
    })).map(([name, data]) => [name.replace(/\\/g, '/'), data]);
    const root = found.length ? found[0][0].split('/')[0] + '/' : ''; // most zips wrap everything in one folder
    const cut = found.every(([name]) => name.startsWith(root)) ? root.length : 0;
    const kept = found.find(([name]) => name.slice(cut) === SAVED);
    const out = await sort(found.filter((f) => f !== kept).map(([name, data]) => [name.slice(cut), data]), true);
    return { files: out.files, skipped: [...skipped, ...out.skipped], saved: kept ? PC.saved(new TextDecoder().decode(kept[1])) : '' };
  };

  const PHOTO = 60000000; // bytes: a camera photo is big before it is shrunk
  // A photo's own name can hold spaces, or be the same for each one (image.jpg on an iPhone): make it fit a web page.
  const tidyName = (name, taken) => {
    const dot = name.lastIndexOf('.');
    const base = name.slice(0, dot).normalize('NFC').replace(/[^\p{L}\p{N}_@-]+/gu, '-').replace(/^-+|-+$/g, '').slice(0, 50) || 'photo';
    for (let n = 1; ; n += 1) {
      const next = base + (n > 1 ? '-' + n : '');
      if (!taken.has(next.toLowerCase())) { taken.add(next.toLowerCase()); return next + name.slice(dot).toLowerCase(); }
    }
  };
  // files: the project's own, so that a new photo never replaces an old one.
  PC.readFiles = async (list, files = []) => {
    const taken = new Set(files.filter((f) => PC.isPicture(f.name)).map((f) => f.name.replace(/\.[^.]*$/, '').toLowerCase()));
    const out = { files: [], skipped: [] };
    for (const f of list) { // one at a time: ten camera photos at once are too much for a phone
      const photo = PC.isPicture(f.name) || /\.hei[cf]$/i.test(f.name);
      const fits = f.size <= (photo ? PHOTO : PC.LIMIT) && out.files.length < MAX_FILES;
      const got = fits ? await sort([[photo ? tidyName(f.name, taken) : f.name, new Uint8Array(await f.arrayBuffer())]]) : { files: [], skipped: [f.name] };
      if (got.files.length && !out.files.some((o) => o.name === got.files[0].name)) out.files.push(...got.files);
      else out.skipped.push(f.name);
    }
    return out;
  };
})();
