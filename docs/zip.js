'use strict';
// Projects in and out as .zip (vendor/fflate.js) or as single text files.
globalThis.PC = globalThis.PC || {};
(() => {
  const MAX_FILES = 100;
  const JUNK = /(^|\/)(\.|__MACOSX\/|node_modules\/)/;

  PC.pack = (project) => fflate.zipSync(Object.fromEntries(project.files.map((f) => [f.name, fflate.strToU8(f.text)])));

  // entries: [name, bytes]. Returns the usable text files and the names left out. Everything here is untrusted.
  function sort(entries) {
    const files = [];
    const skipped = [];
    let size = 0;
    for (const [name, bytes] of entries) {
      let text = null;
      if (files.length < MAX_FILES && size + bytes.length <= PC.LIMIT && !PC.badName(name, files)) {
        try { text = PC.clean(new TextDecoder('utf-8', { fatal: true }).decode(bytes)); } catch { /* not text */ }
      }
      if (text === null) { skipped.push(name); continue; }
      size += bytes.length;
      files.push({ name, text });
    }
    return { files, skipped };
  }

  PC.unpack = (bytes) => {
    const skipped = [];
    const found = Object.entries(fflate.unzipSync(bytes, {
      filter: (f) => {
        if (f.name.endsWith('/') || JUNK.test(f.name)) return false;
        const good = f.originalSize <= PC.LIMIT && !PC.badName(f.name.split('/').pop()); // before unpacking: a zip can claim to be huge
        if (!good) skipped.push(f.name);
        return good;
      },
    }));
    const root = found.length ? found[0][0].split('/')[0] + '/' : ''; // most zips wrap everything in one folder
    const cut = found.every(([name]) => name.startsWith(root)) ? root.length : 0;
    const out = sort(found.map(([name, data]) => [name.slice(cut), data]));
    return { files: out.files, skipped: [...skipped, ...out.skipped] };
  };

  PC.readFiles = async (list) => sort(await Promise.all(list.map(async (f) => [f.name, f.size > PC.LIMIT ? new Uint8Array(PC.LIMIT + 1) : new Uint8Array(await f.arrayBuffer())])));
})();
