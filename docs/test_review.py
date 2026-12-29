"""What the review of v5.0 found: each case stays fixed. Run: python3 docs/test_review.py (needs what test_v1.py needs)."""
import functools, http.server, sys, tempfile, threading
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

    def web(files, wait=900):
        """Run files in the sandbox; the finished run as { errors, logs, blocked, notes }, and the text of the page's body."""
        return page.evaluate("""async ([files, wait]) => {
          const list = Object.entries(files).map(([name, text]) => ({ name, text }));
          const box = document.body.appendChild(document.createElement('div'));
          const r = PC.run(list, list[0], box, () => {});
          await new Promise((done) => setTimeout(done, wait));
          r.stop(); box.remove();
          return { errors: r.errors, logs: r.logs, blocked: r.blocked, notes: r.notes };
        }""", [files, wait])

    def python(text, answers=(), more=()):
        page.evaluate("([text, more]) => { openSheet(false); openProject(PC.store.fresh('py', [{ name: 'main.py', text }, ...more])); }", [text, [{'name': n, 'text': t} for n, t in more]])
        page.click('#run')
        for a in answers:
            page.wait_for_timeout(100)
            expect(page.locator('#answer')).to_be_visible(timeout=20000)
            page.fill('#answer-text', a)
            page.click('#answer button')
            page.wait_for_timeout(400)
        expect(page.locator('#stop')).to_be_disabled(timeout=20000)
        return page.evaluate("({ out: current.logs.join('\\n'), errors: current.errors, made: current.made })")

    # pages with names of their own
    r = web({'index.html': '<script src="a.js"></script><script src="b.js"></script>', 'a.js': 'const URL = "data.json"; class Blob {} class Node {}\nfetch(URL).then((r) => r.text()).then(console.log)', 'b.js': 'console.log("b", new Node())', 'data.json': '{"n":1}'})
    ok(r['errors'] == [] and '{"n":1}' in r['logs'] and any(l.startswith('b') for l in r['logs']) and not r['blocked'], f'a page may have its own URL, Blob and Node {r}')
    r = web({'index.html': '<p id="p">stays</p><template id="t"><b>x</b><script>console.log("copied")</script></template><textarea id="a"><script>hello()</script></textarea><iframe srcdoc="<script>1</script>" title="f"></iframe>\n<script>setTimeout(() => { document.body.append(t.content.cloneNode(true)); console.log(p.textContent, a.value, document.querySelector("iframe").title) }, 200)</script>'})
    ok(r['errors'] == [] and 'copied' in r['logs'] and 'stays <script>hello()</script> f' in r['logs'], f'scripts in a template, a text box and a frame are left alone {r}')
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9"></svg>'
    r = web({'index.html': '<img alt="off.svg" src="off.svg"><img id="two" alt="" src=off.svg>\n<script>const i = document.images[0]; const say = () => console.log(i.src.split("/").pop(), i.getAttribute("src"), i.naturalWidth, i.alt);\nonload = () => { say(); i.onload = say; i.src = i.src.includes("off.svg") ? "on.svg" : "off.svg"; }</script>', 'off.svg': svg, 'on.svg': svg.replace('9', '7')})
    ok(r['errors'] == [] and r['logs'] == ['off.svg off.svg 9 off.svg', 'on.svg on.svg 7 off.svg'], f'img.src reads back as the file name {r}')
    ok(page.evaluate("""PC.cssUrls('a{b:url("my cat.svg")}', (n) => ({ name: n, text: '<svg/>' }), () => {})""").startswith('a{b:url(data:'), 'a file name with a space in url()')

    # Python
    r = python("f = open('data.txt', 'w'); f.write('hello')", more=[('data.txt', 'important')])
    ok(r['made'] == [{'name': 'data.txt', 'text': 'hello'}], f'a file left open is still written {r}')
    page.evaluate("textOf('data.txt') && (project.files[1].text = 'NEWER')")
    page.click('#made')
    expect(notice).to_contain_text('Run again')
    ok(page.evaluate("textOf('data.txt')") == 'NEWER', 'newer typing is not overwritten')
    r = python("""import random, secrets, logging, os, uuid
random.seed()
logging.basicConfig(level=logging.INFO, format='%(message)s')
logging.info('start')
a, b, c = random.randrange(10**9), secrets.randbelow(10**9), uuid.uuid4()
print('S', a, b, c)
os.mkdir('/tmp/zz'); os.mkdir('out'); os.chdir('out')
print(input('one? '))
print('S', a, b, c)
os.chdir('/')
print(input('two? '))
print('E', a, b, c, os.getcwd())""", ['x', 'y'])
    seen = {tuple(l.split()[1:4]) for l in r['out'].split('\n') if l[:2] in ('S ', 'E ')}
    ok(r['errors'] == [] and len(seen) == 1 and r['out'].count('start') == 1, f'answers do not disturb random numbers, folders or logging {r}')
    r = python("from app.util import n\nprint(n)", more=[('app/util.py', 'n = 5')])
    ok('5' in r['out'], 'a module in a folder')
    page.evaluate("openProject(PC.store.fresh('py', [{ name: 'app/main.py', text: 'import util; print(util.n)' }, { name: 'app/util.py', text: 'n = 6' }]))")
    page.click('#run')
    expect(page.locator('#output')).to_contain_text('6', timeout=20000)
    ok(True, 'a module beside the script')

    # what is stored
    page.evaluate("openSheet(false); for (const n of ['a', 'b', 'c']) { const q = PC.store.fresh(n, [{ name: 'x.txt', text: n }]); PC.store.save(q); PC.history.add(q, 'Run'); }")
    count = lambda: page.evaluate("Object.keys(localStorage).filter((k) => k.startsWith('pocketcode:history:')).length")
    before = count()
    r = python("for i in range(8): open(f'{i}.txt', 'w').write('x' * 900000)")
    page.click('#made')
    expect(notice).to_contain_text('too big')
    ok(count() >= before and not page.evaluate("PC.store.save(PC.store.fresh('huge', [{ name: 'x.txt', text: 'x'.repeat(7e6) }]))") and count() >= before, 'huge files do not cost the history of other projects')
    page.evaluate("openProject(PC.store.fresh('pic', [{ name: 'index.html', text: 'x' }, { name: 'gone.png', text: 'image/png 1x1 9 ' + 'a'.repeat(64) }]))")
    page.evaluate("openSheet(false)")
    page.click('#project')
    with page.expect_download():
        page.click('#p-save')
    expect(notice).to_contain_text('gone.png')
    ok(True, 'a zip without a lost picture says so')
    page.evaluate("openProject({ ...PC.store.fresh('tab', [{ name: 'tool.py', text: 'secret()' }, { name: 'NOTES.md', text: 'private' }, { name: 'index.html', text: '<p>hi' }]), open: 'tool.py' })")
    page.click('#project')
    with page.expect_download() as d:
        page.click('#p-page')
    saved = Path(d.value.path()).read_text()
    ok('<p>hi' in saved and 'private' not in saved and 'secret()' not in saved, 'the saved page leaves notes and Python out')
    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
server.shutdown()
print('ALL OK')
