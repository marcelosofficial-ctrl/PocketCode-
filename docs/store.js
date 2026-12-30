'use strict';
// Projects on this device: { id, name, open, updated, files: [{ name, text }] }, one storage entry each.
globalThis.PC = globalThis.PC || {};
(() => {
  const PREFIX = 'pocketcode:project:'; // prefix matters: every <user>.github.io project shares one storage
  const SAVED = 'pocketcode:saved:';
  const OPEN = 'pocketcode:open';
  const DRAFT = 'pocketcode:draft'; // up to v3.4. Read once and left in place, so going back loses nothing.
  const NAME = /^[\p{L}\p{N}_@+][\p{L}\p{N}_@+ .-]*(\/[\p{L}\p{N}_@+][\p{L}\p{N}_@+ .-]*)*\.(html?|css|m?js|[jt]sx|ts|py|json|svg|txt|md|csv|png|jpe?g|gif|webp)$/iu;
  const LANGS = { html: 'html', htm: 'html', svg: 'html', css: 'css', js: 'js', mjs: 'js', jsx: 'js', tsx: 'js', ts: 'js', json: 'js', py: 'py' };

  PC.ext = (name) => name.slice(name.lastIndexOf('.') + 1).toLowerCase();
  PC.lang = (name) => LANGS[PC.ext(name)] || 'text';
  PC.short = (name) => (name.length > 22 ? '\u2026' + name.slice(-21) : name); // the end of a path tells files apart
  PC.isPicture = (name) => /\.(?:png|jpe?g|gif|webp)$/i.test(name); // svg is text
  PC.isPython = (name) => /\.py$/i.test(name);
  PC.isPage = (name) => /\.html?$/i.test(name);
  PC.clean = (text) => text.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n'); // as a textarea keeps it

  // Why a file name cannot be used, or ''. picture: the file holds a picture.
  PC.badName = (name, others = [], picture = false) => {
    if (name.length > 80 || !NAME.test(name)) return 'Use a name like notes.txt or css/main.css. Endings: html, css, js, jsx, tsx, ts, py, json, svg, txt, md, csv.';
    if (PC.isPicture(name) !== picture) return picture ? 'Keep the ending of a picture: png, jpg, gif or webp.' : 'For a picture, use Add photos in the menu.';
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

  // Earlier versions of a project, oldest first: [{ at, why, result, files }].
  const HISTORY = 'pocketcode:history:';
  const MAX_VERSIONS = 30;
  const versions = (id) => {
    try {
      const list = JSON.parse(localStorage.getItem(HISTORY + id));
      return Array.isArray(list) ? list.filter((v) => v && valid({ id, name: '', files: v.files })) : [];
    } catch { return []; }
  };
  // Writes what fits: the oldest versions go first.
  const keep = (id, list) => {
    for (let kept = list.slice(-MAX_VERSIONS); kept.length; kept = kept.slice(1)) {
      const json = JSON.stringify(kept);
      if (json.length > PC.LIMIT * 1.5 && kept.length > 1) continue;
      try { return void localStorage.setItem(HISTORY + id, json); } catch { /* full: try with one less */ }
    }
    localStorage.removeItem(HISTORY + id);
  };
  // Your files matter more than old versions: when the storage is full, give up the oldest one of any project.
  function shed() {
    const all = Object.keys(localStorage).filter((k) => k.startsWith(HISTORY)).map((k) => [k.slice(HISTORY.length), versions(k.slice(HISTORY.length))]);
    const [id, list] = all.sort((a, b) => (a[1][0]?.at || 0) - (b[1][0]?.at || 0))[0] || [];
    if (id === undefined) return false;
    keep(id, list.slice(1));
    return true;
  }

  PC.history = {
    list: versions,
    // Keeps the project as it is now. The same files twice in a row are one version. Returns its time.
    add(project, why) {
      if (project.files.every((f) => !f.text)) return 0;
      const list = versions(project.id);
      const files = project.files.map(({ name, text }) => ({ name, text }));
      const last = list.at(-1);
      if (last && JSON.stringify(last.files) === JSON.stringify(files)) return last.at;
      const at = Math.max(Date.now(), (last?.at || 0) + 1);
      keep(project.id, [...list, { at, why, result: '', files }]);
      return at;
    },
    mark(id, at, result) {
      const list = versions(id);
      const v = list.find((x) => x.at === at);
      if (!v || v.result === result) return;
      v.result = result;
      keep(id, list);
    },
  };

  PC.store = {
    key: (id) => PREFIX + id,
    savedKey: (id) => SAVED + id,
    load: (id) => read(PREFIX + id),
    list: () => Object.keys(localStorage).filter((k) => k.startsWith(PREFIX)).map(read).filter(Boolean)
      .sort((a, b) => b.updated - a.updated),
    // shortcut: the whole project is rewritten on each keystroke, fine up to PC.LIMIT; move to IndexedDB for bigger ones.
    save(project) {
      const json = JSON.stringify(project);
      do {
        try {
          localStorage.setItem(PREFIX + project.id, json);
          localStorage.setItem(OPEN, project.id);
          return true;
        } catch { /* full: make room and try again */ }
      } while (json.length < PC.LIMIT * 2 && shed()); // one far too big project must not cost the history of all others
      return false;
    },
    // What the project's own page keeps in localStorage, as JSON.
    saved: (id) => localStorage.getItem(SAVED + id) || '',
    keep(id, json) {
      if (json === '{}') return localStorage.removeItem(SAVED + id), true;
      do try { return localStorage.setItem(SAVED + id, json), true; } catch { /* full: make room and try again */ } while (shed());
      return false;
    },
    remove(id) {
      localStorage.removeItem(SAVED + id);
      localStorage.removeItem(PREFIX + id);
      localStorage.removeItem(HISTORY + id);
    },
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
