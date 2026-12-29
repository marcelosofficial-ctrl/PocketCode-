"""Ask an AI, find in files, save as one page. Run: python3 docs/test_extras.py (needs what test_v1.py needs)."""
import functools, http.server, re, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None  # optional folder for screenshots


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def ok(cond, name):
    print('ok  ' if cond else 'FAIL', name)
    if not cond:
        sys.exit(1)


server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(Path(__file__).parent)))
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 360, 'height': 740}, service_workers='block', permissions=['clipboard-read', 'clipboard-write'])
    page = ctx.new_page()
    page.set_default_timeout(8000)
    errors, asked = [], []
    page.expose_function('appError', lambda m: errors.append(m))
    page.add_init_script("if (window === top) for (const t of ['error', 'unhandledrejection']) addEventListener(t, e => appError(String(e.message || e.reason)))")
    page.on('dialog', lambda d: (asked.append(d.message), d.dismiss()))
    notice = page.locator('#notice')
    clip = lambda: page.evaluate('navigator.clipboard.readText()')
    shot = lambda name: SHOTS and (page.wait_for_timeout(400), page.screenshot(path=str(SHOTS / (name + '.png'))))
    page.goto(f'http://127.0.0.1:{server.server_port}/')

    # ask an AI, from nothing
    page.click('#ask-ai')
    ok(page.locator('#request-ok').is_disabled() and page.locator('#ideas').is_hidden(), 'an empty project: say what you want first')
    page.fill('#request-text', 'a tip calculator with big buttons')
    shot('request')
    page.click('#request-ok')
    expect(page.locator('#sent')).to_be_visible()
    page.click('#sent-no')
    ok('a tip calculator' in page.locator('#asked').inner_text() and page.locator('#answer-in').is_visible(), 'your words stay in sight, with the next step')
    text = clip()
    ok(text.startswith('Please build this for me as a small web app: a tip calculator with big buttons') and 'index.html, style.css, script.js' in text and 'FILES' not in text and 'REPORT' not in text, 'a request from nothing holds the wish and the rules')

    # with files, and with a run
    page.evaluate('loadExample()')
    page.click('#ask-ai')
    ok(page.locator('#request-text').input_value() == 'a tip calculator with big buttons', 'the wish is still there')
    page.locator('#ideas button', has_text='better').click()
    page.click('#request-ok')
    page.click('#sent-no')
    text = clip()
    ok('What I want: Make it look much better.' in text and 'script.js\n```js' in text and 'REPORT' not in text, 'with files: they go along')
    page.click('#run')
    expect(page.locator('#output')).to_contain_text('ready')
    expect(page.locator('#facts dd').nth(0)).to_have_text(re.compile(r'^\d+\.\d s$'))
    ok(page.locator('#facts dd').all_inner_texts()[1:] == ['0', '1 line'] and not page.evaluate("document.body.classList.contains('running')"), 'the numbers of a run')
    page.evaluate("openProject(PC.store.fresh('busy', [{ name: 'a.js', text: 'setInterval(() => console.log(1), 5); for (let i = 0; i < 300; i++) console.error(i)' }]))")
    page.click('#run', force=True)
    expect(page.locator('#facts dd').nth(1)).to_have_text('200+')
    left = page.evaluate("""async () => { let n = 0; for (let i = 0; i < 5; i++) {
      openProject(PC.store.fresh('next', [{ name: 'a.js', text: 'setInterval(() => console.log(1), 5)' }])); $('run').click(); await new Promise((r) => setTimeout(r, 330 + i * 10));
      openProject(PC.store.fresh('quiet')); await new Promise((r) => setTimeout(r, 120)); n += $('output').childElementCount + !$('facts').hidden; } return n; }""")
    ok(left == 0, 'a run does not show up in the next project')
    page.evaluate("openSheet(false); openProject(PC.store.list().find((p) => p.name === 'My project'))")
    page.click('#run')
    expect(page.locator('#output')).to_contain_text('ready')
    page.click('#close')
    page.click('#ask-ai')
    expect(page.locator('#request-info')).to_contain_text('last run')
    page.click('#request-ok')
    page.click('#sent-no')
    ok('Verdict: NO ERRORS OBSERVED' in clip(), 'after a run: its result goes along')
    page.locator('[data-file="script.js"] textarea').fill('const key = "sk-' + 'a' * 24 + '"')
    page.click('#ask-ai')
    ok('last run' not in page.locator('#request-info').inner_text(), 'changed since: the old result stays out')
    page.evaluate("navigator.clipboard.writeText('old')")
    page.click('#request-ok')
    ok(len(asked) == 1 and 'secret key' in asked[0] and clip() == 'old', 'a secret key: asks first')
    page.click('#request-no')

    # find
    page.evaluate("openProject(PC.store.fresh('My Page', [{ name: 'index.html', text: '<h1>Hi</h1>\\n<p id=\"p\"></p><img src=\"dot.svg\">' }, { name: 'style.css', text: 'h1 { color: rgb(1, 2, 3) }' }, { name: 'a.js', text: \"import { n } from './b.js';\\nfetch('d.json').then((r) => r.json()).then((d) => { p.textContent = n + d.x; localStorage.a = 1; });\\nfor (let i = 0; i < 3; i++) n;\" }, { name: 'b.js', text: '\\n\\nexport const n = 40;' }, { name: 'd.json', text: '{\"x\": 2}' }, { name: 'dot.svg', text: '<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"9\" height=\"9\"></svg>' }]))")
    page.click('#more')
    page.click('#m-find')
    page.fill('#find-text', 'EXPORT')
    ok(page.locator('#find-list button').count() == 1 and 'b.js line 3' in page.locator('#find-list').inner_text(), 'find, in any case')
    shot('find')
    page.locator('#find-list button').click()
    ok(page.evaluate("file.name + document.activeElement.selectionStart") == 'b.js2', 'tap a result: the cursor goes there')

    # one page
    with page.expect_download() as got:
        page.click('#project')
        page.click('#p-page')
    ok(got.value.suggested_filename == 'My-Page.html', 'the page has the name of the project')
    with tempfile.TemporaryDirectory() as folder:
        got.value.save_as(folder + '/My-Page.html')
        out = browser.new_context(offline=True).new_page()
        bad = []
        out.on('pageerror', lambda e: bad.append(str(e)))
        out.goto('file://' + folder + '/My-Page.html')
        expect(out.locator('#p')).to_have_text('42')
        ok(out.evaluate("getComputedStyle(document.querySelector('h1')).color") == 'rgb(1, 2, 3)' and out.evaluate("document.querySelector('img').naturalWidth") == 9 and not bad, 'it works alone: style, modules, data, picture')
        ok('__pcg' not in Path(folder + '/My-Page.html').read_text(), 'without the loop guard')
    page.evaluate("openProject(PC.store.fresh('py', [{ name: 'main.py', text: 'print(1)' }]))")
    page.click('#project')
    page.click('#p-page')
    expect(notice).to_contain_text('no web page')
    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
server.shutdown()
print('ALL OK')
