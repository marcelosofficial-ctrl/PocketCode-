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

  // Runs in the worker, as Python. The program starts again from the top for each answer to input(), because a worker
  // cannot wait: what it already printed is not shown twice (see `skip` below).
  const DRIVER = `
import ast, asyncio, builtins, json, os, random, shutil, sys, time, types

class _Ask(BaseException):
    pass

class _Clock:  # nothing can arrive from outside, so waiting is only sleeping
    def select(self, seconds):
        if seconds is None:
            raise RuntimeError('asyncio waits for something that never comes')
        time.sleep(max(0, seconds))
        return []
    def close(self):
        pass

class _Loop(asyncio.base_events.BaseEventLoop):
    def __init__(self):
        super().__init__()
        self._selector = _Clock()
    def _process_events(self, events):
        pass
    def _write_to_self(self):
        pass

def _pc_async(main, *, debug=None, loop_factory=None):
    with asyncio.Runner(debug=debug, loop_factory=_Loop) as runner:
        return runner.run(main)

asyncio.run = _pc_async
asyncio.new_event_loop = _Loop

def _pc_run(main, answers, seed, clean):
    home = os.getcwd()
    before = set(sys.modules)
    left = list(answers)
    asked = []

    def ask(prompt=''):
        if asked:
            raise _Ask
        sys.stdout.write(str(prompt))
        if left:
            answer = left.pop(0)
            print(answer)
            return answer
        sys.stdout.flush()
        asked.append(str(prompt))
        _pc_mute()
        raise _Ask

    def here(tb):
        out = []
        while tb:
            name = tb.tb_frame.f_code.co_filename
            if name.startswith(home + '/') or name == main:
                out.append((os.path.relpath(name, home), tb.tb_lineno, tb.tb_frame.f_code.co_name))
            tb = tb.tb_next
        return out

    result = {'kind': 'done'}
    builtins.input = ask
    sys.argv = [main]
    sys.path[:] = [home] + [p for p in sys.path if p not in ('', home)]
    if seed is not None:
        random.seed(seed)
    module = types.ModuleType('__main__')
    module.__file__ = main
    old_main = sys.modules['__main__']
    sys.modules['__main__'] = module
    asyncio._set_running_loop(None)
    asyncio.set_event_loop(_Loop())
    try:
        with open(main, encoding='utf-8') as f:
            tree = ast.parse(f.read(), main)
        if seed is not None:  # a bare except would swallow the pause for input()
            for node in ast.walk(tree):
                if isinstance(node, ast.ExceptHandler) and node.type is None:
                    node.type = ast.copy_location(ast.Name('Exception', ast.Load()), node)
        exec(compile(tree, os.path.join(home, main), 'exec'), module.__dict__)
    except _Ask:
        pass
    except SystemExit as e:
        if e.code not in (None, 0):
            result = {'kind': 'error', 'text': 'The program stopped with exit code ' + str(e.code), 'at': [], 'module': ''}
    except BaseException as e:
        at = here(e.__traceback__)
        if isinstance(e, SyntaxError) and e.filename:
            at.append((os.path.relpath(e.filename, home), e.lineno or 1, ''))
        text = e.msg if isinstance(e, SyntaxError) else str(e)
        missing = (e.name or '').split('.')[0] if isinstance(e, ModuleNotFoundError) else ''
        result = {'kind': 'error', 'text': type(e).__name__ + (': ' + text if text else ''), 'at': at, 'module': missing}
    finally:
        try:
            sys.stdout.flush(); sys.stderr.flush()
        except Exception:
            pass
        sys.modules['__main__'] = old_main
    if asked:
        for name in set(sys.modules) - before:  # the project's own modules start fresh too
            if str(getattr(sys.modules[name], '__file__', '') or '').startswith(home):
                del sys.modules[name]
        return json.dumps({'kind': 'ask', 'text': asked[0]})
    made = []
    for folder, folders, names in os.walk(home):
        folders[:] = [d for d in folders if d != '__pycache__']
        for name in names:
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, home)
            with open(path, 'rb') as f:
                data = f.read(1000001)
            if clean.get(rel) != hash(data):
                try:
                    made.append([rel, data.decode() if len(data) <= 1000000 else None])
                except UnicodeDecodeError:
                    made.append([rel, None])
    result['made'] = made[:20]
    return json.dumps(result)

def _pc_files(files):
    home = os.getcwd()
    for name in os.listdir(home):
        path = os.path.join(home, name)
        shutil.rmtree(path) if os.path.isdir(path) else os.remove(path)
    clean = {}
    for name, data in files:
        data = data.encode() if isinstance(data, str) else bytes(data)
        os.makedirs(os.path.dirname(os.path.join(home, name)), exist_ok=True)
        with open(os.path.join(home, name), 'wb') as f:
            f.write(data)
        clean[name] = hash(data)
    return clean
`;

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
      const code = text(data.api) + '\n' + text(data.asm).replaceAll('import.meta.url', '""').replace(/export default _createPyodideModule;\s*$/, '')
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
    const source = `(${work})(${JSON.stringify(DRIVER)});`;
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
    seed: Date.now() % 1000000, // the same surprises again when input() starts the program over
    asks: files.some((f) => PC.isPython(f.name) && /\binput\s*\(/.test(f.text)),
    files: files.map((f) => [f.name, PC.isPicture(f.name) ? PC.pictures.get(f.text)?.bytes : f.text]).filter(([, data]) => data !== undefined),
  });
})();
