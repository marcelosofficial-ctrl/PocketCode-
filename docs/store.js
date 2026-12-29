'use strict';
// Projects on this device: { id, name, open, updated, files: [{ name, text }] }, one storage entry each.
globalThis.PC = globalThis.PC || {};
(() => {
  const PREFIX = 'pocketcode:project:'; // prefix matters: every <user>.github.io project shares one storage
  const OPEN = 'pocketcode:open';
  const DRAFT = 'pocketcode:draft'; // up to v3.4. Read once and left in place, so going back loses nothing.
  const NAME = /^[\p{L}\p{N}_@+][\p{L}\p{N}_@+ .-]*(\/[\p{L}\p{N}_@+][\p{L}\p{N}_@+ .-]*)*\.(html?|css|m?js|json|svg|txt|md|csv)$/iu;
  const LANGS = { html: 'html', htm: 'html', svg: 'html', css: 'css', js: 'js', mjs: 'js', json: 'js' };

  PC.ext = (name) => name.slice(name.lastIndexOf('.') + 1).toLowerCase();
  PC.lang = (name) => LANGS[PC.ext(name)] || 'text';
  PC.isPage = (name) => /\.html?$/i.test(name);
  PC.clean = (text) => text.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n'); // as a textarea keeps it

  // Why a file name cannot be used, or ''.
  PC.badName = (name, others = []) => {
    if (name.length > 80 || !NAME.test(name)) return 'Use a name like notes.txt or css/main.css. Endings: html, css, js, mjs, json, svg, txt, md, csv.';
    return others.some((f) => f.name.toLowerCase() === name.toLowerCase()) ? 'This project already has ' + name + '.' : '';
  };

  const valid = (p) => p && typeof p.id === 'string' && typeof p.name === 'string' && Array.isArray(p.files) && p.files.length
    && p.files.every((f) => f && typeof f.name === 'string' && typeof f.text === 'string');
  const read = (key) => {
    try {
      const p = JSON.parse(localStorage.getItem(key));
      return valid(p) ? p : null;
    } catch { return null; }
  };

  PC.store = {
    key: (id) => PREFIX + id,
    load: (id) => read(PREFIX + id),
    list: () => Object.keys(localStorage).filter((k) => k.startsWith(PREFIX)).map(read).filter(Boolean)
      .sort((a, b) => b.updated - a.updated),
    // shortcut: the whole project is rewritten on each keystroke, fine up to PC.LIMIT; move to IndexedDB for bigger ones.
    save(project) {
      try {
        localStorage.setItem(PREFIX + project.id, JSON.stringify(project));
        localStorage.setItem(OPEN, project.id);
        return true;
      } catch { return false; }
    },
    remove(id) { localStorage.removeItem(PREFIX + id); },
    fresh: (name, files) => ({
      id: Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
      name,
      updated: Date.now(),
      files: files || ['index.html', 'style.css', 'script.js'].map((n) => ({ name: n, text: '' })),
    }),
    // The project to show at start: the last open one, else the newest, else the old draft, else an empty one.
    first() {
      let draft = {};
      try {
        const last = read(PREFIX + localStorage.getItem(OPEN)) || this.list()[0];
        if (last) return last;
        draft = JSON.parse(localStorage.getItem(DRAFT)) || {};
      } catch { /* no storage, or an unreadable draft: start empty, never auto-run */ }
      const project = this.fresh('My project');
      ['html', 'css', 'js'].forEach((k, i) => { if (typeof draft[k] === 'string') project.files[i].text = draft[k]; });
      return project;
    },
  };
  PC.LIMIT = 1000000; // characters in one project; a phone browser gives the whole site about 5 million
})();
