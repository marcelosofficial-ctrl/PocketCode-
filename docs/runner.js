'use strict';
// Runs the document that link.js builds in a sandbox, and collects what it reports.
// SECURITY: the sandbox attribute below must never gain allow-same-origin, popups,
// top-navigation or modals. Everything arriving by message is hostile text.
globalThis.PC = globalThis.PC || {};
(() => {
  const MAX_ITEMS = 200;
  const MAX_TEXT = 2000;
  const ROOM = 500000; // characters, as in inside.js

  // What a page keeps in localStorage, as JSON, or '' when it is not that. Hostile text like everything else.
  PC.saved = (text) => {
    if (text.length > 3100000) return ''; // each character can take six in JSON
    try {
      const d = JSON.parse(text);
      return d && typeof d === 'object' && !Array.isArray(d) && Object.values(d).every((v) => typeof v === 'string')
        && Object.entries(d).reduce((n, [k, v]) => n + k.length + v.length, 0) <= ROOM ? JSON.stringify(d) : '';
    } catch { return ''; }
  };

  // box: { saved, keep(json), give(name, type, bytes) }: what this project's page kept last time, where to put it now, and a file it made.
  // files: [{ name, text }]. page: the file to show, a .py file, or undefined to run the scripts on an empty page.
  PC.run = (files, page, holder, onChange = () => {}, box = {}) => {
    const kept = new Map(Object.entries(JSON.parse(PC.saved(box.saved || '{}') || '{}')));
    let size = [...kept].reduce((n, [k, v]) => n + k.length + v.length, 0);
    const json = () => JSON.stringify(Object.fromEntries(kept));
    // A page that reloads itself starts from this same text, with the data of the start of the run. So its boot is counted: a second
    // one in the same turn gets the text again with the newest data, and what it says in between does not count.
    let turn = crypto.getRandomValues(new Uint32Array(1))[0];
    let booted = false;
    const start = () => `(JSON.parse(${JSON.stringify(json()).replace(/</g, '\\u003c')}), ${turn})`; // text: a literal would lose a key named __proto__
    const inside = `(page) => ((saved, turn) => (${PC.inside})(page, saved, ${PC.asks}, turn))${start()}`;
    const boot = () => {
      if (!booted) return void (booted = true);
      if (start() === starts) return; // nothing new
      const old = starts;
      turn += 1;
      booted = false;
      starts = start();
      frame.srcdoc = built.doc = built.doc.replace(old, () => starts);
    };
    let starts = start();
    const python = !!page && PC.isPython(page.name);
    let built = python ? { doc: PC.pythonDoc(), where: () => '', notes: [], errors: [], wants: [] } : PC.link(files, page, inside);
    const frame = document.createElement('iframe');
    frame.setAttribute('sandbox', 'allow-scripts allow-forms');
    frame.title = python ? 'Python, running in a sandbox' : 'Your code, running in a sandbox';
    const run = {
      files: files.map((f) => ({ ...f })), frame, errors: built.errors, logs: [], blocked: [], loops: [], notes: built.notes,
      truncated: false, loaded: false, stopped: false, timedOut: false, start: Date.now(), end: 0,
      python, step: python ? 'Getting Python ready...' : built.wants.length ? 'Getting the libraries ready...' : '', ask: null, askedAt: 0, waited: 0, made: [], // Python: what it is doing, the question of input(), files it wrote
    };
    let pending = 0;
    let begun = false; // pasted code can send any message, so only start once
    const changed = () => { if (run.stopped) return; pending = pending || setTimeout(() => { pending = 0; onChange(run); }, 50); };
    const add = (list, text) => {
      if (list.length >= MAX_ITEMS || text.length > MAX_TEXT) run.truncated = true;
      if (list.length < MAX_ITEMS) list.push(text.slice(0, MAX_TEXT));
    };
    // One change of what the page keeps. value: null removes it. Saved at once, then at most five times a second.
    let writing = 0;
    let gifts = 0;
    let news = false;
    const write = () => {
      clearTimeout(writing);
      writing = 0;
      if (!news) return;
      news = false;
      box.keep(json());
      if (!run.stopped) writing = setTimeout(write, 200);
    };
    const keep = (key, value) => {
      const next = size - (kept.has(key) ? key.length + kept.get(key).length : 0) + (value === null ? 0 : key.length + value.length);
      if (next > ROOM) return; // inside.js has refused it already, unless the code speaks for itself
      size = next;
      if (value === null) kept.delete(key);
      else kept.set(key, value);
      news = true;
      if (!writing) write();
    };
    const lists = { error: run.errors, log: run.logs, blocked: run.blocked, loop: run.loops, note: run.notes };
    const onMessage = (e) => {
      const d = e.data;
      // The last words of a page that reloads itself arrive without a sender: then the number of the turn, a random one, tells.
      const last = e.source === null && d && d.type === 'keep' && d.line === turn;
      if ((e.source !== frame.contentWindow && !last) || e.origin !== 'null') return;
      if (!d || typeof d.type !== 'string' || typeof d.text !== 'string') return;
      if (d.type === 'boot' && !python) return void (d.line === turn && boot());
      if (d.type === 'keep' && box.keep && !python) {
        if (d.line !== turn || !booted) return;
        if (typeof d.value === 'string' || d.value === null) keep(d.text, d.value);
        return;
      }
      if (d.type === 'file') { // at most 20 a run: each one opens a window
        if (box.give && !python && d.line === turn && d.value instanceof ArrayBuffer && d.value.byteLength <= 5e6 && (gifts += 1) <= 20) box.give(d.text.slice(0, 200), String(d.kind).slice(0, 100), d.value);
        return;
      }
      if (d.type === 'loaded') run.loaded = true;
      else if (python && d.type === 'frame') return void started.then((send) => { if (!run.stopped && !begun) { begun = true; send(); } });
      else if (python && d.type === 'ready') { run.step = ''; run.start = Date.now(); }
      else if (python && d.type === 'ask') { run.ask = d.text.slice(0, 500); run.askedAt = Date.now(); }
      else if (python && d.type === 'made') run.made = PC.madeFiles(d.text);
      else if (Object.hasOwn(lists, d.type)) add(lists[d.type], d.text + (d.type === 'error' ? PC.explain(d.text) + built.where(d.line | 0) : ''));
      else return;
      changed();
    };
    // A frame navigation stopped by frame-src is reported on this page, not inside the frame.
    const onViolation = (e) => {
      if (e.effectiveDirective === 'frame-src') { add(run.blocked, 'navigation ' + e.blockedURI); changed(); }
    };
    // Python has a Stop button that always works, so it may take its time.
    let timer = 0;
    const started = python && PC.loadPython((percent) => { run.step = 'Downloading Python, only this once: ' + percent + '%'; changed(); }).then(({ api, asm, std, wasm }) => () => {
      run.step = 'Getting Python ready...';
      frame.contentWindow.postMessage({ job: PC.pythonJob(run.files, page), api, asm, std, wasm }, '*', [api, asm, std, wasm]);
      changed();
    }, (e) => () => {
      run.errors.push('Python could not be loaded: ' + e.message + '. The first time needs the internet.');
      run.loaded = true;
      changed();
    });
    run.answer = (text) => {
      run.ask = null;
      run.waited += Date.now() - run.askedAt;
      frame.contentWindow.postMessage({ answer: text }, '*');
      changed();
    };
    run.stop = (forget) => { // forget: what the page kept is gone or newer elsewhere, so write nothing more
      if (run.stopped) return;
      if (forget) news = false;
      run.stopped = true;
      run.end = Date.now();
      clearTimeout(pending); // or this run shows up in a project opened next
      clearTimeout(timer);
      clearTimeout(writing);
      write();
      removeEventListener('message', onMessage);
      document.removeEventListener('securitypolicyviolation', onViolation);
      frame.remove();
    };
    addEventListener('message', onMessage);
    document.addEventListener('securitypolicyviolation', onViolation);
    const begin = () => {
      timer = python ? 0 : setTimeout(() => { if (!run.loaded) { run.timedOut = true; changed(); } }, 5000);
      frame.srcdoc = built.doc;
      holder.replaceChildren(frame);
    };
    if (!built.wants.length) begin();
    else PC.linkAll(run.files, page, inside, (percent) => { run.step = 'Downloading libraries, only this once: ' + percent + '%'; changed(); }).then((all) => {
      if (run.stopped) return;
      built = all;
      Object.assign(run, { step: '', took: undefined, start: Date.now(), notes: all.notes, errors: all.errors });
      Object.assign(lists, { note: run.notes, error: run.errors });
      begin();
      changed();
    }, (e) => {
      run.step = '';
      run.errors.push('The libraries could not be loaded: ' + e.message + '. The first time needs the internet.');
      run.loaded = true;
      changed();
    });
    return run;
  };
})();
