'use strict';
// What the sandbox itself does for the code of a run: reports what happens, and stands in for what is not allowed.
globalThis.PC = globalThis.PC || {};
(() => {
  // Runs inside the sandbox before any pasted code. It is sent as text: keep it self-contained.
  PC.inside = function (page, saved = {}) {
    const up = window.parent; // captured: pasted code may declare its own `parent`
    const later = window.setTimeout.bind(window);
    const now = Date.now;
    const { URL, Blob, Node } = window; // a game may have its own class Blob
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
    // Where an error came from: the first place in the code itself, as numbers from 1e9 on are libraries (link.js).
    const bases = {};
    const from = (e, file, line) => {
      const places = [...String((e && e.stack) || '').matchAll(/(about:srcdoc|blob:[\w:/.-]+?):(\d+)/g)].map((m) => [m[1], +m[2]]);
      const [at, n] = places.find(([f]) => !(bases[f] >= 1e9)) || (file ? [file, line] : places[0]) || [];
      return bases[at] ? bases[at] + n - 1 : n;
    };
    let told; // React logs an error and then throws it again: once is enough
    console.error = (...a) => {
      told = a.find((x) => x instanceof Error);
      send('error', 'console.error: ' + a.map(fmt).join(' '), told && from(told));
    };
    console.assert = (ok, ...a) => { if (!ok) send('error', 'console.assert failed ' + a.map(fmt).join(' ')); };

    // The sandbox shows no browser windows, and nothing here can wait for an answer. So the question appears in the page, the
    // code is told Cancel, and after OK the same click is done again with the answer ready.
    let clicked = null;
    let again = null; // the answers so far, while a click is repeated
    addEventListener('click', (e) => { clicked = e.composedPath()[0]; later(() => { clicked = null; }); }, true);
    let box = null;
    const panel = (text, value, done) => { // value: undefined without a text field. done: undefined for a message
      box?.remove();
      box = document.createElement('div');
      const root = box.attachShadow({ mode: 'open' }); // out of reach of the page's own styles
      const el = (name, to, props) => to.appendChild(Object.assign(document.createElement(name), props));
      el('style', root, { textContent: 'dialog{box-sizing:border-box;width:min(320px,100vw - 32px);max-height:80vh;overflow:auto;padding:18px;border:0;border-radius:14px;background:#1b2023;color:#f2efe9;font:16px/1.45 system-ui,sans-serif}dialog::backdrop{background:rgba(0,0,0,.5)}p{margin:0 0 14px;white-space:pre-wrap;overflow-wrap:anywhere}input{box-sizing:border-box;width:100%;margin:0 0 14px;padding:10px;border:1px solid #59636a;border-radius:8px;background:#0a0c0d;color:inherit;font:inherit}form{margin:0}div{display:flex;justify-content:flex-end;gap:8px}button{min-width:76px;min-height:44px;border:1px solid #59636a;border-radius:8px;background:none;color:inherit;font:inherit}button:last-child{background:#f2efe9;color:#0a0c0d}' });
      const win = el('dialog', root, {});
      const form = el('form', win, {});
      el('p', form, { textContent: text.slice(0, 1000) });
      const input = value !== undefined && el('input', form, { value });
      input?.setAttribute?.('aria-label', text.slice(0, 200));
      const row = el('div', form, {});
      if (done) el('button', row, { type: 'button', textContent: 'Cancel', onclick: () => win.close() });
      el('button', row, { textContent: 'OK' });
      const mine = box;
      win.onclose = () => mine.remove();
      form.onsubmit = (e) => { e.preventDefault(); win.close(); mine.remove(); done?.(input ? input.value : true); };
      document.documentElement.append(box);
      win.showModal();
    };
    const question = (kind, m, no, value) => {
      if (again?.length) return again.shift();
      const el = clicked;
      send('log', kind + (el ? ': ' : ' (answered Cancel): ') + fmt(m));
      if (!el) return no;
      const before = asked;
      panel(fmt(m), kind === 'prompt' ? String(value ?? '') : undefined, (answer) => {
        if (!el.isConnected) return;
        asked = [...before, answer];
        again = [...asked];
        el.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true, composed: true }));
        again = null;
        asked = [];
      });
      return no;
    };
    let asked = []; // answers given before, when one click asks several questions
    window.alert = (m = '') => {
      send('log', 'alert: ' + fmt(m));
      if (document.documentElement) panel(fmt(m));
    };
    window.confirm = (m = '') => question('confirm', m, false);
    window.prompt = (m = '', text = '') => question('prompt', m, null, text);
    const open = window.open.bind(window);
    window.open = (...a) => {
      const w = open(...a); // the sandbox does the blocking; this only records it
      if (!w) send('blocked', 'window.open ' + (a[0] || ''));
      return w;
    };

    // The CSP does not cover WebRTC, which could send data out. A frame made by the code still has its own.
    for (const k of ['RTCPeerConnection', 'webkitRTCPeerConnection']) delete window[k];

    // The real storage throws in a sandbox. Stand-ins: the app keeps what is in localStorage with the project (runner.js).
    const ROOM = 500000; // characters
    let noted = false;
    let telling = false;
    for (const name of ['localStorage', 'sessionStorage']) {
      const kept = name === 'localStorage';
      const m = new Map(kept ? Object.entries(saved) : []);
      let size = [...m].reduce((n, [k, v]) => n + k.length + v.length, 0);
      const tell = () => {
        if (!kept || telling) return;
        telling = true;
        later(() => { telling = false; up.postMessage({ type: 'keep', text: JSON.stringify(Object.fromEntries(m)) }, '*'); });
      };
      const drop = (k) => {
        if (!m.has(k)) return;
        size -= k.length + m.get(k).length;
        m.delete(k);
        tell();
      };
      const put = (k, v) => {
        const next = size + v.length + (m.has(k) ? -m.get(k).length : k.length);
        if (next > ROOM) throw new DOMException('PocketCode keeps up to 500,000 characters for each project.', 'QuotaExceededError');
        size = next;
        m.set(k, v);
        tell();
      };
      const store = new Proxy({
        getItem: (k) => (m.has(String(k)) ? m.get(String(k)) : null),
        setItem: (k, v) => put(String(k), String(v)),
        removeItem: (k) => drop(String(k)),
        clear: () => { for (const k of [...m.keys()]) drop(k); },
        key: (i) => [...m.keys()][i] ?? null,
      }, {
        get: (t, k) => (k === 'length' ? m.size : Object.hasOwn(t, k) ? t[k] : m.get(k)),
        set: (t, k, v) => (put(k, String(v)), true),
        deleteProperty: (t, k) => (drop(k), true),
        ownKeys: () => [...m.keys()],
        getOwnPropertyDescriptor: (t, k) => (m.has(k) ? { value: m.get(k), writable: true, enumerable: true, configurable: true } : undefined),
      });
      Object.defineProperty(window, name, {
        configurable: true,
        get() {
          if (!kept && !noted) send('note', 'sessionStorage starts empty on every run. localStorage is kept.');
          noted = noted || !kept;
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

    // A script with an address of its own, right here in the page (see put in link.js). base: the number of its first line.
    window.__pcs = (code, base, attrs) => {
      const at = URL.createObjectURL(new Blob([code], { type: 'text/javascript' }));
      bases[at] = base;
      if (document.readyState !== 'loading') { // code put this script in later: document.write would wipe the page
        const s = document.createElement('script');
        s.src = at;
        s.async = false;
        if (/type="module"/i.test(attrs)) s.type = 'module';
        return void (document.currentScript || document.body.lastChild).after(s);
      }
      document.write('<script ' + attrs + ' src="' + at + '"><\/script>');
    };
    // Errors in on...="" attributes: guard.js catches them, for the same reason.
    window.__pce = (e, where) => { if (!e || !e.pcLoop) send('error', 'Uncaught ' + fmt(e) + where); };

    addEventListener('error', (e) => {
      if (e.error && e.error.pcLoop) return e.preventDefault();
      if (e.target && e.target !== window) return send('log', '[warn] failed to load <' + e.target.nodeName.toLowerCase() + '>');
      if (e.error && e.error === told) return;
      // A SyntaxError has no stack of its own.
      send('error', e.message, bases[e.filename] >= 1e9 ? from(e.error, e.filename, e.lineno) : bases[e.filename] ? bases[e.filename] + e.lineno - 1 : e.lineno);
    }, true);
    addEventListener('unhandledrejection', (e) => {
      const r = e.reason;
      if (r && r.pcLoop) return e.preventDefault();
      send('error', 'Unhandled rejection: ' + fmt(r), from(r));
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
  };
})();
