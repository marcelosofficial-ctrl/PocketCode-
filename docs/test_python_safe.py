"""Python: endless loops, safety, offline. Run: python3 docs/test_python_safe.py (needs what test_v1.py needs)."""
import functools, http.server, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None  # optional folder for screenshots

hits = []  # what really reached the server


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        hits.append(self.path)


def ok(cond, name):
    print('ok  ' if cond else 'FAIL', name)
    if not cond:
        sys.exit(1)


server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(Path(__file__).parent)))
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 360, 'height': 740}, permissions=['clipboard-read', 'clipboard-write'])
    page = ctx.new_page()
    page.set_default_timeout(8000)
    errors = []
    asked = []
    ctx.on('request', lambda r: asked.append(r.url))
    page.expose_function('appError', lambda m: errors.append(m))
    page.add_init_script("if (window === top) for (const t of ['error', 'unhandledrejection']) addEventListener(t, e => appError(String(e.message || e.reason)))")
    base = f'http://127.0.0.1:{server.server_port}/'
    status = page.locator('#status')
    out = page.locator('#output')
    shot = lambda name: SHOTS and (page.wait_for_timeout(400), page.screenshot(path=str(SHOTS / (name + '.png'))))

    def project(**files):
        page.evaluate("(files) => openProject(PC.store.fresh('py', files))", [{'name': n.replace('__', '/').replace('_dot_', '.'), 'text': t} for n, t in files.items()])

    def run(until='NO ERRORS OBSERVED'):
        page.click('#run')
        expect(status).to_contain_text(until, timeout=30000)

    page.goto(base)
    page.evaluate("navigator.serviceWorker.ready.then(() => 0)")

    # an endless program
    project(main_dot_py='while True: pass')
    run('Running...')
    page.wait_for_timeout(300)
    page.click('#close')
    ok(page.evaluate('1 + 1') == 2, 'an endless loop leaves the app alive')
    page.click('#show')
    page.click('#stop')
    expect(status).to_contain_text('INCOMPLETE')
    project(main_dot_py='while True: print("x" * 50)')
    run('Running...')
    expect(status).to_contain_text('Running')
    page.wait_for_timeout(1500)
    page.click('#stop')
    expect(status).to_contain_text('output truncated')
    ok(page.locator('#output li').count() <= 200, 'a flood of output is cut')

    # safety: no way out from Python
    project(main_dot_py='''import js
from pyodide.ffi import create_proxy
def tried(name, f):
    try:
        f(); print('LEAK', name)
    except BaseException as e:
        print('BLOCKED', name, type(e).__name__)
tried('storage', lambda: js.localStorage.getItem('x'))
tried('page', lambda: js.document.body)
tried('database', lambda: js.indexedDB.open('x'))
tried('urllib', lambda: __import__('urllib.request').request.urlopen('https://example.com/', timeout=2))
tried('import script', lambda: js.importScripts('https://example.com/a.js'))
def get(u):
    x = js.XMLHttpRequest.new()
    x.open('GET', u, False)
    x.send()
for u in ('https://example.com/', 'BASE', 'BASEleak'): tried('request', lambda: get(u))
def socket():
    w = js.WebSocket.new('BASEleak'.replace('http', 'ws'))
    w.onopen = create_proxy(lambda e: print('LEAK socket'))
    w.onerror = create_proxy(lambda e: print('BLOCKED socket event'))
    raise OSError
tried('socket', socket)
'''.replace('BASE', base))
    page.click('#run')
    expect(out).to_contain_text('import script', timeout=30000)
    page.wait_for_timeout(1500)
    text = out.inner_text()
    ok('LEAK' not in text and text.count('BLOCKED') >= 9, 'no storage, page, database, script or network from Python')
    ok(hits and not any('leak' in h for h in hits), 'no request reached a server')

    # offline, after a restart
    ok(page.evaluate("caches.keys()").count('pocketcode:python-314.0.8') == 1, 'Python is kept')
    n = len([u for u in asked if 'pyodide' in u])
    ok(n == 4, 'and was downloaded once')
    project(main_dot_py='print("offline " + str(6 * 7))')
    page.evaluate('save()')
    server.shutdown()
    server.server_close()
    page.reload()
    run()
    ok('offline 42' in out.inner_text(), 'Python runs offline')
    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
print('ALL OK')
