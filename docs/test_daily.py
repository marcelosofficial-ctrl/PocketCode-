"""An app made here, used day after day: it keeps its data, fills the screen, and its questions work.
Run: python3 docs/test_daily.py"""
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
APP = '''<h1 id="n"></h1><button id="add" onclick="n(1)">Add</button><button id="del">Delete</button><button id="two">Two</button><p id="out"></p><script>
const show = () => { document.getElementById('n').textContent = localStorage.getItem('n') || 'none'; };
const n = () => { localStorage.n = +(localStorage.getItem('n') || 0) + 1; show(); };
document.getElementById('del').onclick = () => { if (confirm('Delete <b>it</b>?')) { localStorage.removeItem('n'); show(); } };
document.getElementById('two').onclick = () => { const a = prompt('Name?', 'Zoe'); if (a && confirm('Sure?')) document.getElementById('out').textContent = 'hi ' + a; };
show();</script>'''
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_context(viewport={'width': 390, 'height': 700}, service_workers='block').new_page()
    errors = []
    page.expose_function('appError', lambda m: errors.append(m))
    page.add_init_script("if (window === top) for (const t of ['error', 'unhandledrejection']) addEventListener(t, e => appError(String(e.message || e.reason)))")
    page.goto(base)
    status = page.locator('#status')
    inside = page.frame_locator('#preview iframe')
    new = lambda name, text: page.evaluate('([n, t]) => { openProject(PC.store.fresh(n, [{ name: "index.html", text: t }])); save(); }', [name, text])

    def run(want='NO ERRORS OBSERVED'):
        page.evaluate("document.querySelector('#run').click()")
        expect(status).to_have_text(want)

    new('hours', APP)
    run()
    expect(inside.locator('#n')).to_have_text('none')
    inside.locator('#add').click()
    inside.locator('#add').click()
    page.wait_for_timeout(400)
    run()
    expect(inside.locator('#n')).to_have_text('2')
    ok(True, 'what the app keeps is there on the next run')
    page.reload()
    run()
    expect(inside.locator('#n')).to_have_text('2')
    ok(True, 'and after closing PocketCode')

    # questions: Cancel, then OK
    inside.locator('#del').click()
    ok(inside.locator('dialog p').inner_text() == 'Delete <b>it</b>?', 'confirm asks in the page, as plain text')
    inside.locator('dialog button', has_text='Cancel').click()
    expect(inside.locator('dialog')).to_have_count(0)
    ok(inside.locator('#n').inner_text() == '2', 'Cancel cancels')
    inside.locator('#del').click()
    inside.locator('dialog button', has_text='OK').click()
    expect(inside.locator('#n')).to_have_text('none')
    ok(True, 'OK does it')
    inside.locator('#two').click()
    inside.locator('dialog input').fill('Ana')
    inside.locator('dialog button', has_text='OK').click()
    expect(inside.locator('dialog p')).to_have_text('Sure?')
    inside.locator('dialog button', has_text='OK').click()
    expect(inside.locator('#out')).to_have_text('hi Ana')
    ok(True, 'two questions in a row, one with text')

    # full screen, remembered
    inside.locator('#add').click()
    page.click('#full')
    box = page.locator('#preview').bounding_box()
    ok(box['width'] == 390 and box['height'] > 640 and page.locator('#run').is_hidden(), 'full screen')
    ok(inside.locator('#n').inner_text() == '1', 'without starting the app again')
    page.reload()
    run('NO ERRORS OBSERVED')
    ok(page.evaluate("document.body.classList.contains('full')"), 'the project remembers it')
    page.click('#close')
    ok(page.locator('#run').is_visible() and page.locator('#sheet').is_visible(), 'and back')
    page.click('#full')
    page.keyboard.press('Escape')
    ok(page.locator('#run').is_visible(), 'Escape leaves it too')
    page.set_viewport_size({'width': 1200, 'height': 800})
    page.click('#full')
    ok(page.locator('#preview').bounding_box()['width'] == 1200 and page.locator('#close').is_visible(), 'full screen on a computer')
    page.set_viewport_size({'width': 390, 'height': 700})
    ok(page.locator('#preview').bounding_box()['width'] == 390 and page.locator('#run').is_hidden(), 'turning the phone keeps it')
    page.evaluate("project.files[0].text = '<script>nope()</' + 'script>'")
    run('FAIL')
    ok(not page.evaluate("document.body.classList.contains('full')"), 'an app that does not start shows why')

    # one project's data stays in that project, and goes with its zip
    saved = page.evaluate('PC.store.saved(project.id)')
    zipped = page.evaluate('PC.unpack(PC.pack(project, PC.store.saved(project.id))).then((z) => [z.files.map((f) => f.name), z.saved, z.skipped])')
    ok(saved == '{"n":"1"}' and zipped == [['index.html'], saved, []], 'a zip holds the data')
    old = page.evaluate('project.id')
    new('other', APP)
    run()
    ok(inside.locator('#n').inner_text() == 'none', 'another project sees none of it')

    # emptying it, with a way back
    inside.locator('#add').click()
    page.wait_for_timeout(300)
    page.click('#more')
    page.click('#m-empty')
    ok(page.evaluate('PC.store.saved(project.id)') == '', 'emptied')
    page.click('#undo')
    ok(page.evaluate('PC.store.saved(project.id)') == '{"n":"1"}', 'and undone')
    page.evaluate('PC.store.remove(project.id)')
    ok(page.evaluate('PC.store.saved(project.id)') == '' and page.evaluate('(id) => PC.store.saved(id)', old) == saved, 'deleting a project deletes only its data')

    # hostile or huge
    new('bad', '''<p id="r"></p><script>
let r = []; try { localStorage.big = 'x'.repeat(600000); r.push('no') } catch (e) { r.push(e.name) }
localStorage.setItem('__proto__', 'p'); localStorage.setItem('<' + '/script><script>top.x=1//', '\\u2028');
for (const t of ['[1]', '{"a":1}', 'null', '{oops', '"x"']) parent.postMessage({ type: 'keep', text: t }, '*');
r.push(Object.keys(localStorage).length, localStorage.length, 'zz' in localStorage, localStorage.getItem('zz')); document.getElementById('r').textContent = r.join()</''' + 'script>')
    run()
    ok(inside.locator('#r').inner_text() == 'QuotaExceededError,2,2,false,', 'too much is refused as in a browser')
    page.wait_for_timeout(300)
    ok('__proto__' in page.evaluate('PC.store.saved(project.id)'), 'only text entries are kept')
    run()
    ok(inside.locator('#r').inner_text() == 'QuotaExceededError,2,2,false,' and errors == [], 'odd names survive')
    b.close()
print('ALL OK')
