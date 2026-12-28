'use strict';
// Builds the sandboxed document, runs it, and collects what it reports.
// SECURITY: the sandbox attribute below must never gain allow-same-origin, popups,
// top-navigation or modals. Everything arriving by message is hostile text.
globalThis.PC = globalThis.PC || {};
(() => {
  const MAX_ITEMS = 200;
  const MAX_TEXT = 2000;

  // Runs inside the sandbox before any pasted code. It is sent as text: keep it self-contained.
  function bootstrap() {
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
        send('loop', (call ? 'runaway calls stopped' : 'loop stopped') + ', line ' + line + ' (' + (box || 'JS') + ' box)');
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
      if (!window.__pcEnd) send('error', 'JS box did not run: the HTML box may have an unclosed tag, comment or script.');
      send('loaded', '');
    });
  }

  const lineCount = (s) => s.split('\n').length;

  // HTML goes in as is (a full document also works: the parser merges it), then CSS, then JS.
  // The <body> before the CSS makes document.body exist even when the HTML box is empty.
  function build(parts) {
    const notes = [];
    let { html, css, js } = parts;
    if (PC.guard) {
      const safeJs = PC.guard(js, 'JS');
      if (safeJs === null) notes.push('Loop guard could not read the JS box, so it ran unguarded.');
      else js = safeJs;
      html = PC.guardHtml(html);
    }
    let doc = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
      + '<script>(' + bootstrap + ')()</script>\n';
    const htmlStart = lineCount(doc);
    doc += html + '\n<body><style>' + css.replace(/<\/style/gi, '<\\/style') + '</style>\n<script>';
    const jsStart = lineCount(doc);
    doc += js.replace(/<\/script/gi, '<\\/script') + '\n</script>\n<script>window.__pcEnd=1</script>';
    const where = (line) => {
      for (const [box, start, text] of [['JS', jsStart, js], ['HTML', htmlStart, html]]) {
        if (line >= start && line < start + lineCount(text)) return ' (' + box + ' line ' + (line - start + 1) + ')';
      }
      return '';
    };
    return { doc, where, notes };
  }

  PC.run = (parts, holder, onChange = () => {}) => {
    const built = build(parts);
    const frame = document.createElement('iframe');
    frame.setAttribute('sandbox', 'allow-scripts allow-forms');
    frame.title = 'Your code, running in a sandbox';
    const run = {
      parts, frame, errors: [], logs: [], blocked: [], loops: [], notes: built.notes,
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
