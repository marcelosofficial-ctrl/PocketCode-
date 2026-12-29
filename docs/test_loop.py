"""The round trip with an AI on a phone: ask, copy, paste the answer, run, send the error back.
Run: python3 docs/test_loop.py"""
import functools, http.server, sys, threading
from pathlib import Path
from playwright.sync_api import expect, sync_playwright


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def ok(cond, name):
    print('ok  ' if cond else 'FAIL', name, flush=True)
    if not cond:
        sys.exit(1)


server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(Path(__file__).parent)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'
BAD = 'Sure!\n\nindex.html\n```html\n<h1 id="t">Hi</h1>\n<script>nope.x = 1;</script>\n```'
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 700}, service_workers='block')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base)
    page = ctx.new_page()
    page.goto(base)
    clip = lambda: page.evaluate('navigator.clipboard.readText()').replace('\r', '')
    put = lambda t: page.evaluate('t => navigator.clipboard.writeText(t)', t)
    status = page.locator('#status')

    page.click('#begin')
    ok(page.evaluate("getComputedStyle(document.querySelector('#request .body')).flexBasis") == 'auto', 'the ask window gives its text box a height (Safari)')
    page.fill('#request-text', 'a tip calculator')
    page.click('#request-ok')
    expect(page.locator('#sent')).to_be_visible()
    ok('a tip calculator' in clip(), 'the request is copied')
    links = page.locator('#sent-links a')
    ok(links.count() == 3 and all('noopener' in l.get_attribute('rel') and l.get_attribute('href').startswith('https://') for l in links.all()), 'and offers the AI apps')

    page.click('#sent-ok')
    expect(page.locator('#paste-info')).to_contain_text('This is your request, not the answer')
    ok(page.locator('#paste-ok').is_disabled(), 'pasting the request itself is explained')
    page.click('#paste-no')
    page.reload()
    ok('a tip calculator' in page.locator('#asked').inner_text(), 'after a reload it still waits for the answer')

    put(BAD)
    page.click('#answer-in')
    expect(page.locator('#paste-ok')).to_have_text('Use 1 file and run')
    page.click('#paste-ok')
    expect(page.locator('#fix')).to_have_text('Fix it with an AI')
    ok(page.locator('#notice').is_visible() and 'Undo' in page.locator('#notice').inner_text(), 'the answer runs by itself and can be undone')

    page.click('#fix')
    expect(page.locator('#sent')).to_be_visible()
    ok('nope' in clip() and 'did not help' not in clip(), 'one tap copies the error and the files')
    put(BAD.replace('Hi', 'Hello'))
    page.click('#sent-ok')
    expect(page.locator('#paste-ok')).to_have_text('Use 1 file and run')
    page.click('#paste-ok')
    page.wait_for_timeout(1200)
    page.click('#fix')
    ok('did not help' in clip(), 'the same error again: the AI is told so')
    page.click('#sent-no')

    # without permission to read the clipboard nothing opens or breaks by itself
    ctx.clear_permissions()
    page.evaluate("Object.defineProperty(navigator, 'clipboard', { value: { readText: () => Promise.reject(new Error('no')) } })")
    page.click('#paste-open')
    page.wait_for_timeout(200)
    ok(page.locator('#paste-info').inner_text() == '' and page.locator('#paste-ok').is_disabled(), 'no clipboard: an empty box')
    page.fill('#paste-text', '<h1>only code</h1>\n<p>and more</p>')
    ok(page.locator('#paste-ok').is_enabled(), 'code without a file name can be used')
    b.close()
print('ALL OK')
