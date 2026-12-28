"""End-to-end check of PocketCode v1 at 360px. Run: python3 docs/test_v1.py
Needs: pip install playwright && playwright install chromium. No network needed."""
import functools, http.server, shutil, sys, tempfile, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

site = Path(tempfile.mkdtemp()) / 'site'
shutil.copytree(Path(__file__).parent, site)  # a copy, so the version-bump check can edit it


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(port=0):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(Quiet, directory=str(site)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def ok(cond, name):
    print('ok  ' if cond else 'FAIL', name)
    if not cond:
        sys.exit(1)


server = serve()
port = server.server_port
base = f'http://127.0.0.1:{port}/'
with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 360, 'height': 740})
    outside = []

    def guard_net(route):
        if route.request.url.startswith(base):
            route.continue_()
        else:
            outside.append(route.request.url)
            route.abort()

    ctx.route('**/*', guard_net)
    page = ctx.new_page()
    page_errors = []  # the app's own errors only; pasted code in the frames is meant to fail
    page.expose_function('appError', lambda m: page_errors.append(m))
    page.add_init_script("if (window === top) for (const t of ['error', 'unhandledrejection']) addEventListener(t, e => appError(String(e.message || e.reason)))")
    page.goto(base)
    status, output = page.locator('#status'), page.locator('#output')

    def run(js='', html='', css='', want=None):
        page.fill('#html', html)
        page.fill('#css', css)
        page.fill('#js', js)
        page.click('#run')
        if want:
            expect(status).to_have_text(want, timeout=8000)

    def report():
        page.click('#copy')
        expect(page.locator('#report')).to_be_visible()
        return page.input_value('#report')

    def no_sideways():
        return page.evaluate('document.documentElement.scrollWidth <= 360')

    ok(no_sideways(), '360px: no sideways scroll (empty)')
    run("b.onclick = () => h.textContent = 'changed'", '<h1 id="h">before</h1><button id="b">go</button>',
        'h1 { color: rgb(255, 0, 0) }', 'NO ERRORS OBSERVED')
    frame = page.frame_locator('#preview iframe')
    frame.locator('#b').click()
    expect(frame.locator('#h')).to_have_text('changed')
    ok(frame.locator('#h').evaluate('e => getComputedStyle(e).color') == 'rgb(255, 0, 0)', 'run: button works, CSS applies')
    ok(page.get_attribute('#preview iframe', 'sandbox') == 'allow-scripts allow-forms', 'sandbox flags')
    page.click('#stop')
    ok(page.locator('#preview iframe').count() == 0, 'stop removes the frame')

    run("addEventListener('hashchange', () => console.log('hash ' + location.hash))", '<a id="a" href="#two">go</a><p id="two">2</p>', want='NO ERRORS OBSERVED')
    page.frame_locator('#preview iframe').locator('#a').click()
    expect(output).to_contain_text('hash #two')
    ok(page.frame_locator('#preview iframe').locator('#two').count() == 1 and 'blocked' not in output.inner_text(), '#link stays in the preview')

    run('console.log(1); alert(2); localStorage.a=1; nope()', want='FAIL')
    expect(output).to_contain_text('nope is not defined (JS line 1)')
    expect(output).to_contain_text('alert: 2')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base.rstrip('/'))
    text = report()
    expect(page.locator('#copied')).to_have_text('Report copied.')
    ok(page.evaluate('navigator.clipboard.readText()').replace('\r', '') == text, 'report reaches the clipboard')
    ok('Verdict: FAIL' in text and '- 1' in text and 'nope()' not in text, 'console/errors captured; FAIL report without code')
    page.check('#include')
    ok('nope()' in report(), 'include my code')
    page.uncheck('#include')

    for name, js in [('while(true){}', 'while(true){}'), ('braceless for(;;);', 'for(;;);'), ('nested', 'for(;;){ for(;;){} }')]:
        started = time.time()
        run(js, want='INCOMPLETE')
        expect(output).to_contain_text('loop stopped, line 1')
        ok(page.evaluate('1+1') == 2 and time.time() - started < 7, f'loop guard: {name}')
    ok('Verdict: INCOMPLETE' in report(), 'INCOMPLETE report')
    run('console.log("x".repeat(5000)); for (let i=0;i<500;i++) console.log("a very long line " + "y".repeat(100))',
        want='NO ERRORS OBSERVED (output truncated)')
    text = report()
    ok('Verdict: NO ERRORS OBSERVED' in text and 'Truncated: yes' in text, 'clean + truncated report')
    ok(no_sideways(), '360px: no sideways scroll (full output and report)')

    page.fill('#js', 'console.log("draft kept")')
    page.reload()
    ok(page.input_value('#js') == 'console.log("draft kept")' and page.locator('#preview iframe').count() == 0,
       'reload restores draft, does not run')

    page.goto(base + 'tests.html')
    expect(page.locator('#summary')).not_to_have_text('Running...', timeout=90000)
    print(page.locator('#output').inner_text())
    ok(page.locator('#summary').get_attribute('data-failed') == '0', 'self-test: ' + page.locator('#summary').inner_text())
    ok(not outside, f'nothing left the machine {outside}')
    ok(not page_errors, f'no errors in the app itself {page_errors}')

    page.goto(base)
    page.evaluate('navigator.serviceWorker.ready')
    page.wait_for_function('navigator.serviceWorker.controller !== null')
    server.shutdown()
    server.server_close()
    ctx.set_offline(True)
    page.reload()
    run('console.log("offline run")', want='NO ERRORS OBSERVED')
    expect(output).to_contain_text('offline run')
    ok(True, 'offline reload (server stopped) opens and runs')

    ctx.set_offline(False)
    server = serve(port)
    for name, old, new in [('sw.js', 'pocketcode:v1', 'pocketcode:v1-test'), ('index.html', '<h1>PocketCode</h1>', '<h1>PocketCode bumped</h1>')]:
        f = site / name
        ok(old in f.read_text(), f'{name} has {old} (update this test when VERSION changes)')
        f.write_text(f.read_text().replace(old, new))
    page.reload()
    for _ in range(100):  # the new worker installs in the background, then drops the old cache
        if page.evaluate('caches.keys()') == ['pocketcode:v1-test']:
            break
        page.wait_for_timeout(100)
    page.reload()
    expect(page.locator('h1')).to_have_text('PocketCode bumped')
    ok(True, 'version bump updates the cached app')
    browser.close()
server.shutdown()
print('ALL OK')
