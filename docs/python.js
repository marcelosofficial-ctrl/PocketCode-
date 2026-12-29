'use strict';
// Python (vendor/pyodide, CPython 3.14) for the runner. It runs in a worker that belongs to the sandboxed frame, so it
// has the frame's rules (no network, no storage, no app), and an endless loop cannot freeze the phone.
globalThis.PC = globalThis.PC || {};
(() => {
  // progress(percent) while downloading, the first time only. Resolves to { api, asm, std, wasm } as ArrayBuffers.
  PC.loadPython = (progress) => new Promise((done, fail) => {
    const w = new Worker('python-load.js');
    const end = (act, value) => { w.terminate(); act(value); };
    w.onmessage = ({ data }) => {
      if ('percent' in data) progress(data.percent);
      else if (data.files) end(done, data.files);
      else end(fail, new Error(data.failed));
    };
    w.onerror = () => end(fail, new Error('the loader did not start'));
  });

  // The worker. It is sent as text: keep it self-contained.
  function work(DRIVER) {
    const post = self.postMessage.bind(self);
    const now = Date.now;
    let sent = 0;
    const send = (type, text) => { sent += 1; if (sent <= 201 || type !== 'log') post({ type, text: String(text).slice(0, 2001), line: 0 }); };

    // Printed text, sent in blocks of whole lines so that a chatty program stays quick.
    const decoder = new TextDecoder();
    let waiting = '';
    let last = 0;
    let shown = 0; // characters already sent in earlier rounds, and
    let skip = 0; // how many of them are still to be passed over in this one
    let muted = false;
    const flush = (all) => {
      let cut = all ? waiting.length : waiting.lastIndexOf('\n') + 1;
      const out = waiting.slice(0, cut).replace(/\x1b\[[\d;]*m/g, '').replace(/[^\n]*\r(?!\n)/g, ''); // colours; a line that is written over
      waiting = waiting.slice(cut);
      last = now();
      for (let at = 0; at < out.length && sent <= 201; at = cut) {
        cut = Math.min(out.length, at + 1900);
        const line = out.lastIndexOf('\n', cut - 1) + 1;
        if (cut < out.length && line > at) cut = line;
        send('log', out.slice(at, cut).replace(/\n$/, ''));
      }
    };
    const write = (bytes) => {
      let text = decoder.decode(bytes, { stream: true });
      if (muted || sent > 201) return bytes.length;
      const pass = Math.min(skip, text.length);
      skip -= pass;
      text = text.slice(pass);
      shown += text.length;
      waiting += text;
      if (waiting.length > 1900 || now() - last > 100) flush(false);
      if (job.over) setTimeout(flush, 50, true); // printed by a callback after the end
      return bytes.length;
    };

    let py = null;
    let job = null;
    const answers = [];
    async function round() {
      muted = false;
      skip = shown;
      const files = py.toPy(job.files);
      const clean = py.globals.get('_pc_files')(files);
      const result = JSON.parse(py.globals.get('_pc_run')(job.main, py.toPy(answers), job.asks ? job.seed : undefined, clean));
      muted = false;
      if (result.kind === 'ask') {
        flush(true);
        return post({ type: 'ask', text: result.text.slice(0, 500), line: 0 });
      }
      flush(true);
      job.over = true;
      if (result.kind === 'error') {
        const at = result.at.at(-1);
        if (result.at.length > 1) send('log', 'How it got there:\n' + result.at.slice(-8).map(([f, l, fn]) => '  ' + f + ' line ' + l + (fn && fn !== '<module>' ? ', in ' + fn : '')).join('\n'));
        send('error', result.text + (at ? ' (' + at[0] + ' line ' + at[1] + ')' : ''));
        if (result.module) send('note', result.module + ' is not here. Python in PocketCode has its standard library only: no pip, and no windows (tkinter, turtle, pygame).');
        else if (/TLS not supported|urlopen error|Host is unreachable|getaddrinfo/.test(result.text)) send('note', 'Programs have no internet in PocketCode. Add the data as a file and open() it.');
        else if (/can't start new thread/.test(result.text)) send('note', 'Threads do not work in PocketCode. Call the function directly, or use asyncio.');
      }
      if (result.made.length) post({ type: 'made', text: JSON.stringify(result.made), line: 0 });
      post({ type: 'loaded', text: '', line: 0 });
    }

    self.onmessage = async ({ data }) => {
      try {
        if (data.answer !== undefined) {
          answers.push(data.answer);
          return await round();
        }
        job = data.job;
        const real = self.fetch;
        // The runtime asks for its two files by address. The network is closed here, so hand them over.
        self.fetch = async (what) => {
          const wasm = String(what).endsWith('.wasm');
          return new Response(wasm ? data.wasm : data.std, { headers: { 'content-type': wasm ? 'application/wasm' : 'application/zip' } });
        };
        py = await self.loadPyodide({
          createPyodideModule: self.__pcModule,
          indexURL: 'https://python.invalid/',
          env: { HOME: '/home/pyodide', NO_COLOR: '1' },
          lockFileContents: { info: { abi_version: '2026_0', arch: 'wasm32', platform: 'emscripten_5_0_3', python: '3.14.2' }, packages: {} },
        });
        self.fetch = real;
        data.wasm = data.std = null; // give the memory back
        py.setStdout({ write, isatty: true });
        py.setStderr({ write, isatty: true });
        py.globals.set('_pc_mute', () => { muted = true; });
        py.runPython(DRIVER);
        post({ type: 'ready', text: '', line: 0 });
        await round();
      } catch (e) {
        flush(true);
        send('error', 'Python stopped: ' + (e && e.message || e));
        post({ type: 'loaded', text: '', line: 0 });
      }
    };
  }

  // Runs in the sandboxed frame. It only passes things on: files and answers in, messages out.
  function frame(source) {
    const up = window.parent;
    let worker = null;
    addEventListener('message', ({ source: from, data }) => {
      if (from !== up) return;
      if (data.answer !== undefined) return worker?.postMessage(data);
      const text = (b) => new TextDecoder().decode(b);
      // Pyodide refuses to start in a worker where importScripts works, so it must not.
      const code = 'self.importScripts = () => { throw new Error("not here"); };\n' + text(data.api) + '\n' + text(data.asm).replaceAll('import.meta.url', '""').replace(/export default _createPyodideModule;\s*$/, '')
        + '\nself.__pcModule = _createPyodideModule;\n' + source;
      const fail = (why) => {
        up.postMessage({ type: 'error', text: 'Python could not start in this browser' + why + '. It needs iOS 16.4 or a browser from 2023 or later.', line: 0 }, '*');
        up.postMessage({ type: 'loaded', text: '', line: 0 }, '*');
      };
      try {
        worker = new Worker(URL.createObjectURL(new Blob([code], { type: 'text/javascript' })));
        worker.onerror = (e) => fail(e.message ? ' (' + e.message + ')' : '');
        worker.onmessage = (e) => up.postMessage(e.data, '*');
        worker.postMessage({ job: data.job, wasm: data.wasm, std: data.std }, [data.wasm, data.std]);
      } catch (e) { fail(' (' + e.message + ')'); }
    });
    up.postMessage({ type: 'frame', text: '', line: 0 }, '*');
  }

  PC.pythonDoc = () => {
    const source = `(${work})(${JSON.stringify(PC.pythonDriver)});`;
    return '<!doctype html><meta charset="utf-8"><script>(' + frame + ')(' + JSON.stringify(source).replace(/</g, '\\u003c') + ')</script>';
  };

  // Files the program wrote, as [name, text or null]. Comes out of the sandbox, so check everything.
  PC.madeFiles = (json) => {
    try {
      return JSON.parse(json).filter((f) => Array.isArray(f) && typeof f[0] === 'string' && f[0].length <= 80 && (f[1] === null || typeof f[1] === 'string')).slice(0, 20)
        .map(([name, text]) => ({ name, text: text === null ? null : PC.clean(text) }));
    } catch { return []; }
  };

  // What the worker needs to know about one run.
  PC.pythonJob = (files, main) => ({
    main: main.name,
    seed: [...crypto.getRandomValues(new Uint32Array(4))].join('-'), // the same surprises again when input() starts the program over
    asks: files.some((f) => PC.isPython(f.name) && /\binput\s*\(/.test(f.text)),
    files: files.map((f) => [f.name, PC.isPicture(f.name) ? PC.pictures.get(f.text)?.bytes : f.text]).filter(([, data]) => data !== undefined),
  });
})();
