'use strict';
// What the sandbox itself does for the code of a run: reports what happens, and stands in for what is not allowed.
globalThis.PC = globalThis.PC || {};
(() => {
  // Runs inside the sandbox before any pasted code. It is sent as text: keep it self-contained.
  PC.inside = function (page, saved, asks, turn) { // turn: see boot in runner.js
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

    up.postMessage({ type: 'boot', text: '', line: turn }, '*');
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

    const asking = asks(send, fmt, later);
    const open = window.open.bind(window);
    window.open = (...a) => {
      const w = open(...a); // the sandbox does the blocking; this only records it
      if (!w) send('blocked', 'window.open ' + (a[0] || ''));
      return w;
    };

    // A download does nothing in a sandbox: hand the file to PocketCode, which asks the user.
    const blobs = new Map();
    const address = URL.createObjectURL.bind(URL);
    const revoke = URL.revokeObjectURL.bind(URL);
    URL.createObjectURL = (b) => { const at = address(b); if (b instanceof Blob) blobs.set(at, b); return at; };
    URL.revokeObjectURL = (at) => { blobs.delete(at); revoke(at); };
    const take = (a) => {
      if (!a.hasAttribute('download')) return false;
      let blob = blobs.get(a.href);
      const data = /^data:([^,]*?)(;base64)?,([^]*)$/i.exec(a.href);
      try {
        if (data) blob = new Blob([data[2] ? Uint8Array.from(atob(decodeURIComponent(data[3])), (c) => c.charCodeAt(0)) : decodeURIComponent(data[3])], { type: data[1].split(';')[0] });
      } catch { /* not a real data: address */ }
      if (!blob) return false;
      if (blob.size > 5e6) send('note', 'The file ' + a.download + ' is too big to save from here: up to 5 MB.');
      else blob.arrayBuffer().then((value) => up.postMessage({ type: 'file', text: a.download, kind: blob.type, value, line: turn }, '*'));
      return true;
    };
    addEventListener('click', (e) => {
      const a = e.target.closest && e.target.closest('a[download]');
      if (a && !e.defaultPrevented && take(a)) e.preventDefault();
    });
    // Most code clicks a link that is not on the page, so no event reaches the window.
    const link = HTMLAnchorElement.prototype;
    const { click, dispatchEvent } = link;
    link.click = function () { if (this.isConnected || !take(this)) click.call(this); };
    link.dispatchEvent = function (e) { return !this.isConnected && e.type === 'click' && take(this) ? true : dispatchEvent.call(this, e); };

    // A sandbox may not use the clipboard, but after a tap the old way still works.
    const writeText = async (text) => {
      const back = document.activeElement;
      const box = Object.assign(document.createElement('textarea'), { value: String(text), readOnly: true });
      box.style.cssText = 'position:fixed;top:0;opacity:0;font-size:16px';
      document.documentElement.append(box);
      box.select();
      const ok = document.execCommand('copy');
      box.remove();
      if (back && back.focus) back.focus({ preventScroll: true });
      if (!ok) throw new DOMException('Copying needs a tap.', 'NotAllowedError');
    };
    if (navigator.clipboard) navigator.clipboard.writeText = writeText;
    else Object.defineProperty(navigator, 'clipboard', { value: { writeText }, configurable: true });

    // The CSP does not cover WebRTC, which could send data out. A frame made by the code still has its own.
    for (const k of ['RTCPeerConnection', 'webkitRTCPeerConnection']) delete window[k];

    // The real storage throws in a sandbox. Stand-ins: the app keeps what is in localStorage with the project (runner.js).
    const ROOM = 500000; // characters
    let noted = false;
    for (const name of ['localStorage', 'sessionStorage']) {
      const kept = name === 'localStorage';
      const m = new Map(kept ? Object.entries(saved) : []);
      let size = [...m].reduce((n, [k, v]) => n + k.length + v.length, 0);
      // Each change at once: a page that reloads itself or is closed gets no chance to say it later.
      const tell = (k, v) => { if (kept) up.postMessage({ type: 'keep', text: k, value: v, line: turn }, '*'); };
      const drop = (k) => {
        if (!m.has(k)) return;
        size -= k.length + m.get(k).length;
        m.delete(k);
        tell(k, null);
      };
      const put = (k, v) => {
        const next = size + v.length + (m.has(k) ? -m.get(k).length : k.length);
        if (next > ROOM) throw new DOMException('PocketCode keeps up to 500,000 characters for each project.', 'QuotaExceededError');
        size = next;
        m.set(k, v);
        tell(k, v);
      };
      const store = new Proxy(Object.assign(Object.create(Storage.prototype), {
        getItem: (k) => (m.has(String(k)) ? m.get(String(k)) : null),
        setItem: (k, v) => put(String(k), String(v)),
        removeItem: (k) => drop(String(k)),
        clear: () => { for (const k of [...m.keys()]) drop(k); },
        key: (i) => [...m.keys()][i] ?? null,
      }), {
        get: (t, k) => (k === 'length' ? m.size : Object.hasOwn(t, k) ? t[k] : m.has(k) ? m.get(k) : k in Storage.prototype ? Reflect.get(t, k) : undefined),
        has: (t, k) => m.has(k) || k in t,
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
      const at = address(new Blob([code], { type: 'text/javascript' }));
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
      if (e.error ? e.error.pcLoop : asking()) return e.preventDefault(); // Safari hides which error it was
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
