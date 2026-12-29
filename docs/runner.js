'use strict';
// Builds the sandboxed document, runs it, and collects what it reports.
// SECURITY: the sandbox attribute below must never gain allow-same-origin, popups,
// top-navigation or modals. Everything arriving by message is hostile text.
globalThis.PC = globalThis.PC || {};
(() => {
  const MAX_ITEMS = 200;
  const MAX_TEXT = 2000;

  // Runs inside the sandbox before any pasted code. It is sent as text: keep it self-contained.
  // data: the project's text files that are not page, style or script, for fetch().
  function bootstrap(page, data) {
    const up = window.parent; // captured: pasted code may declare its own `parent`
    const later = window.setTimeout.bind(window);
    const now = Date.now;
    const sent = {};
    // One past the parent's limits, so the parent can tell that something was cut.
    const send = (type, text, line) => {
      sent[type] = (sent[type] || 0) + 1;
      if (sent[type] <= 201) up.postMessage({ type, text: String(text).slice(0, 2001), line: line | 0 }, '*');
    };
    const fmt = (v) => {
      try {
        if (typeof v === 'string') return v;
        if (v instanceof Error) return v.name + ': ' + v.message;
        if (v instanceof Node) return '<' + v.nodeName.toLowerCase() + '>';
        return JSON.stringify(v) ?? String(v);
      } catch { return Object.prototype.toString.call(v); }
    };

    for (const k of ['log', 'info', 'debug', 'table']) console[k] = (...a) => send('log', a.map(fmt).join(' '));
    console.warn = (...a) => send('log', '[warn] ' + a.map(fmt).join(' '));
    console.error = (...a) => send('error', 'console.error: ' + a.map(fmt).join(' '));
    console.assert = (ok, ...a) => { if (!ok) send('error', 'console.assert failed ' + a.map(fmt).join(' ')); };

    window.alert = (m = '') => send('log', 'alert: ' + fmt(m));
    window.confirm = (m = '') => (send('log', 'confirm (answered Cancel): ' + fmt(m)), false);
    window.prompt = (m = '') => (send('log', 'prompt (answered Cancel): ' + fmt(m)), null);
    const open = window.open.bind(window);
    window.open = (...a) => {
      const w = open(...a); // the sandbox does the blocking; this only records it
      if (!w) send('blocked', 'window.open ' + (a[0] || ''));
      return w;
    };

    // fetch('data.json') answers from the project. Anything else goes on to the real fetch, which the CSP blocks.
    const realFetch = window.fetch.bind(window);
    window.fetch = (what, ...rest) => {
      let path = '';
      if (typeof what === 'string' && !/^([a-z][\w+.-]*:|\/\/)/i.test(what)) {
        try { path = decodeURIComponent(new URL(what, 'http://x/' + page).pathname.slice(1)); } catch { /* not a path */ }
      }
      return Object.hasOwn(data, path) ? Promise.resolve(new Response(data[path])) : realFetch(what, ...rest);
    };

    // The real storage throws in a sandbox. In-memory stand-ins, named in the output on first use.
    let noted = false;
    for (const name of ['localStorage', 'sessionStorage']) {
      const m = new Map();
      const store = new Proxy({
        getItem: (k) => (m.has(String(k)) ? m.get(String(k)) : null),
        setItem: (k, v) => { m.set(String(k), String(v)); },
        removeItem: (k) => { m.delete(String(k)); },
        clear: () => m.clear(),
        key: (i) => [...m.keys()][i] ?? null,
      }, {
        get: (t, k) => (k === 'length' ? m.size : Object.hasOwn(t, k) ? t[k] : m.get(k)),
        set: (t, k, v) => (m.set(k, String(v)), true),
        deleteProperty: (t, k) => (m.delete(k), true),
        ownKeys: () => [...m.keys()],
        getOwnPropertyDescriptor: (t, k) => (m.has(k) ? { value: m.get(k), writable: true, enumerable: true, configurable: true } : undefined),
      });
      Object.defineProperty(window, name, {
        configurable: true,
        get() {
          if (!noted) send('note', 'localStorage/sessionStorage are temporary in-memory stand-ins.');
          noted = true;
          return store;
        },
      });
    }

    // Loop guard target (calls are inserted by guard.js). The timer can only fire when the
    // code pauses, so this measures how long the page has been busy without a break.
    let busySince = 0;
    window.__pcg = (line, box, call) => {
      if (!busySince) {
        busySince = now();
        later(() => { busySince = 0; });
      } else if (now() - busySince > 2000) {
        send('loop', (call ? 'runaway calls stopped' : 'loop stopped') + ', line ' + line + ' (' + box + ')');
        throw Object.assign(new Error('loop stopped'), { pcLoop: true });
      }
    };

    addEventListener('error', (e) => {
      if (e.error && e.error.pcLoop) return e.preventDefault();
      if (e.target && e.target !== window) return send('log', '[warn] failed to load <' + e.target.nodeName.toLowerCase() + '>');
      send('error', e.message, e.lineno);
    }, true);
    addEventListener('unhandledrejection', (e) => {
      const r = e.reason;
      if (r && r.pcLoop) return e.preventDefault();
      const at = /about:srcdoc:(\d+)/.exec((r && r.stack) || '');
      send('error', 'Unhandled rejection: ' + fmt(r), at && at[1]);
    });
    document.addEventListener('securitypolicyviolation', (e) => send('blocked', e.effectiveDirective + ' ' + (e.blockedURI || 'inline')));
    // In srcdoc a "#..." link resolves to the app's own address and would blank the preview.
    addEventListener('click', (e) => {
      const a = e.target.closest && e.target.closest('a[href^="#"]');
      if (!a || e.defaultPrevented) return;
      e.preventDefault();
      location.hash = a.getAttribute('href').slice(1);
    });
    addEventListener('load', () => {
      if (!window.__pcEnd) send('error', 'Not every script ran: ' + (page || 'the page') + ' may have an unclosed tag, comment or script.');
      send('loaded', '');
    });
  }

  const lineCount = (s) => s.split('\n').length;

  const attr = (attrs, name) => {
    const m = new RegExp(`(?:^|\\s)${name}(?:\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s"'>]+))|(?=[\\s/]|$))`, 'i').exec(attrs);
    return m && (m[1] ?? m[2] ?? m[3] ?? '');
  };
  const ATTRS = `((?:"[^"]*"|'[^']*'|[^'">])*)`;
  const TAGS = new RegExp(`<!--[\\s\\S]*?(?:-->|$)|<script\\b${ATTRS}>[\\s\\S]*?</script\\s*>|<(link|img)\\b${ATTRS}>`, 'gi');

  // One document out of many files. The page goes in as written; linked styles and scripts are written in place of
  // their tags. If it links none of the project's styles (or scripts), all of them are added at the end instead.
  function build(files, page) {
    const notes = [];
    const segments = []; // which lines of the document came from which file
    const used = new Set();
    const late = [];
    let doc = '';
    let line = 1;
    const emit = (text, name, from = 1) => {
      const count = lineCount(text) - 1;
      if (name) segments.push([line, line + count, name, from]);
      doc += text;
      line += count;
    };

    // Every file starts on a line of its own, so that a line belongs to one file.
    const style = (file, media) => {
      emit(media ? `<style media="${media.replace(/"/g, '&quot;')}">\n` : '<style>\n');
      emit(file.text.replace(/<\/style/gi, '<\\/style'), file.name);
      emit('\n</style>');
    };
    const script = (file, type) => {
      const isModule = /^module$/i.test(type || '');
      let code = file.text;
      if (!type || isModule || /javascript/i.test(type)) {
        const safe = PC.guard(code, file.name, 1, isModule ? 'module' : 'script');
        if (safe === null) notes.push('Loop guard could not read ' + file.name + ', so it ran unguarded.');
        else code = safe;
        const from = isModule && /^\s*(?:import|export)\b[^;'"]*["'](\.[^"']+)/m.exec(file.text);
        if (from) notes.push(file.name + ' imports ' + from[1] + '. Imports between files do not work here yet: use one <script src> per file.');
      }
      emit(type ? `<script type="${type.replace(/"/g, '&quot;')}">\n` : '<script>\n');
      emit(code.replace(/<\/script/gi, '<\\/script'), file.name);
      emit('\n</script>');
    };

    // undefined: not a project path (another site, data:). null: a project path with no such file.
    const find = (ref) => {
      if (!ref || /^(?:[a-z][\w+.-]*:|\/\/|#)/i.test(ref)) return undefined;
      try {
        const path = decodeURIComponent(new URL(ref, 'http://x/' + page.name).pathname.slice(1));
        return files.find((f) => f.name === path) || null;
      } catch { return null; }
    };

    const data = Object.fromEntries(files.filter((f) => !/\.(html?|css|m?js)$/i.test(f.name)).map((f) => [f.name, f.text]));
    emit('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
      + `<script>(${bootstrap})(${[page ? page.name : '', data].map((v) => JSON.stringify(v).replace(/</g, '\\u003c')).join()})</script>\n`);

    if (page) {
      const html = PC.guardHtml(page.text, page.name);
      let at = 0;
      const copy = (to) => { emit(html.slice(at, to), page.name, lineCount(html.slice(0, at))); at = to; };
      for (const m of html.matchAll(TAGS)) {
        const [all, scriptAttrs, tag, otherAttrs] = m;
        const isStyle = /^link$/i.test(tag || '') && /\bstylesheet\b/i.test(attr(otherAttrs, 'rel') || '');
        const ref = scriptAttrs !== undefined ? attr(scriptAttrs, 'src') : tag && attr(otherAttrs, isStyle ? 'href' : 'src');
        const file = find(ref);
        if (file === undefined) continue;
        copy(m.index);
        if (scriptAttrs === undefined && !isStyle) {
          // <img>: only svg files can be in a project
          if (file && /\.svg$/i.test(file.name)) emit(all.replace(ref, () => 'data:image/svg+xml,' + encodeURIComponent(file.text).replace(/'/g, '%27')), page.name, lineCount(html.slice(0, at)));
          else continue;
        } else if (!file) {
          // Dropped, or the browser would load a file of PocketCode itself that has the same name.
          notes.push(page.name + ' asks for ' + ref + ', which is not in this project.');
        } else {
          used.add(file);
          if (isStyle) style(file, attr(otherAttrs, 'media'));
          else {
            const type = attr(scriptAttrs, 'type');
            // An inline script ignores defer and async, so those wait for the end of the page.
            if (attr(scriptAttrs, 'defer') !== null || attr(scriptAttrs, 'async') !== null) late.push(() => script(file, type));
            else script(file, type);
          }
        }
        at = m.index + all.length;
      }
      copy(html.length);
    }

    emit('\n<body>'); // makes document.body exist even when the page is empty
    const rest = (test) => {
      const all = files.filter((f) => test.test(f.name));
      const linked = all.some((f) => used.has(f));
      if (linked) for (const f of all) if (!used.has(f) && f.text) notes.push(f.name + ' is not linked from ' + page.name + ', so it was not used.');
      return linked ? [] : all;
    };
    rest(/\.css$/i).forEach((f) => style(f));
    late.forEach((add) => add());
    rest(/\.m?js$/i).forEach((f) => script(f, /\.mjs$/i.test(f.name) ? 'module' : ''));
    emit('\n<script>window.__pcEnd=1</script>');

    const where = (at) => {
      const s = segments.findLast(([from, to]) => at >= from && at <= to);
      return s ? ` (${s[2]} line ${at - s[0] + s[3]})` : '';
    };
    return { doc, where, notes };
  }

  // files: [{ name, text }]. page: the file to show, or undefined to run the scripts on an empty page.
  PC.run = (files, page, holder, onChange = () => {}) => {
    const built = build(files, page);
    const frame = document.createElement('iframe');
    frame.setAttribute('sandbox', 'allow-scripts allow-forms');
    frame.title = 'Your code, running in a sandbox';
    const run = {
      files: files.map((f) => ({ ...f })), frame, errors: [], logs: [], blocked: [], loops: [], notes: built.notes,
      truncated: false, loaded: false, stopped: false, timedOut: false, start: Date.now(), end: 0,
    };
    let pending = 0;
    const changed = () => { pending = pending || setTimeout(() => { pending = 0; onChange(run); }, 50); };
    const add = (list, text) => {
      if (list.length >= MAX_ITEMS || text.length > MAX_TEXT) run.truncated = true;
      if (list.length < MAX_ITEMS) list.push(text.slice(0, MAX_TEXT));
    };
    const lists = { error: run.errors, log: run.logs, blocked: run.blocked, loop: run.loops, note: run.notes };
    const onMessage = (e) => {
      if (e.source !== frame.contentWindow || e.origin !== 'null') return;
      const d = e.data;
      if (!d || typeof d.type !== 'string' || typeof d.text !== 'string') return;
      if (d.type === 'loaded') run.loaded = true;
      else if (Object.hasOwn(lists, d.type)) add(lists[d.type], d.text + (d.type === 'error' ? built.where(d.line | 0) : ''));
      else return;
      changed();
    };
    // A frame navigation stopped by frame-src is reported on this page, not inside the frame.
    const onViolation = (e) => {
      if (e.effectiveDirective === 'frame-src') { add(run.blocked, 'navigation ' + e.blockedURI); changed(); }
    };
    const timer = setTimeout(() => { if (!run.loaded) { run.timedOut = true; changed(); } }, 5000);
    run.stop = () => {
      if (run.stopped) return;
      run.stopped = true;
      run.end = Date.now();
      clearTimeout(timer);
      removeEventListener('message', onMessage);
      document.removeEventListener('securitypolicyviolation', onViolation);
      frame.remove();
    };
    addEventListener('message', onMessage);
    document.addEventListener('securitypolicyviolation', onViolation);
    frame.srcdoc = built.doc;
    holder.replaceChildren(frame);
    return run;
  };
})();
