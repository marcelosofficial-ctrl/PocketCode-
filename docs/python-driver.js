'use strict';
globalThis.PC = globalThis.PC || {};
// Runs in the worker, as Python. The program starts again from the top for each answer to input(), because a worker
// cannot wait: what it already printed is not shown twice (see `skip` below).
PC.pythonDriver = `
import ast, asyncio, builtins, gc, io, json, os, random, shutil, sys, time, types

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

_pc_home = os.getcwd()
_pc_seed = random.seed
_pc_path = list(sys.path)

def _pc_run(main, answers, seed, clean):
    home = _pc_home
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
    sys.path[:] = list(dict.fromkeys([os.path.dirname(os.path.join(home, main)), home] + [p for p in _pc_path if p]))
    if seed is not None:
        # Every round has to draw the same numbers, or a guessing game changes its secret. The seed itself is a strong one.
        random.seed = lambda a=None, version=2: _pc_seed(seed if a is None else a, version)
        random.seed()
        os.urandom = random._urandom = random.Random('os' + seed).randbytes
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
    for thing in gc.get_objects():  # Python writes unclosed files at its exit, which never comes here
        if type(thing) in (io.TextIOWrapper, io.BufferedWriter, io.BufferedRandom):
            try:
                thing.flush()
            except Exception:
                pass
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
    home = _pc_home
    os.chdir(home)
    shutil.rmtree('/tmp', ignore_errors=True)
    os.makedirs('/tmp', exist_ok=True)
    if 'logging' in sys.modules:
        logging = sys.modules['logging']
        for logger in [logging.root, *logging.root.manager.loggerDict.values()]:
            getattr(logger, 'handlers', []).clear()
        logging.root.setLevel(logging.WARNING)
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
