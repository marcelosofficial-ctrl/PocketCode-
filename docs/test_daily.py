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
    page.wait_for_timeout(700)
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

    # what the first review of this found
    new('more', '''<ul id="l"></ul><form id="f"><input id="v"><button id="s">Save</button></form><button id="r">Reset</button><button id="w">Wait</button><button id="t">Loop</button><button id="a">Twice</button><div id="row"><button id="c">X</button></div><p id="o"></p><script>
const $ = (i) => document.getElementById(i); let list = ['a', 'b']; let rows = 0; const out = (x) => { $('o').textContent = x; };
const draw = () => { $('l').innerHTML = list.map((x, i) => '<li>' + x + '<button onclick="del(' + i + ')">Del</button></li>').join(''); };
function del(i) { if (confirm('Delete?')) list.splice(i, 1); draw(); } draw();
$('f').onsubmit = (e) => { if (!confirm('Send?')) { e.preventDefault(); return out('not sent'); } e.preventDefault(); out('sent ' + $('v').value); };
$('r').onclick = () => { localStorage.clear(); location.reload(); };
$('w').onclick = async () => { await null; out(confirm('Go?') ? 'went' : 'stayed'); };
$('t').onclick = () => { let n; do { n = prompt('Number') } while (!(n > 0)); out('n' + n); };
$('a').onclick = () => { alert('one'); alert('two'); };
$('row').onclick = () => { rows += 1; }; $('c').onclick = () => { out((confirm('X?') ? 'x' : 'no') + rows); };
document.addEventListener('click', (e) => { if (e.target.id === 'o' && confirm('Again?')) out('again'); });
if (localStorage.getItem('n')) out('n=' + localStorage.n + ('n' in localStorage) + localStorage.hasOwnProperty('n') + localStorage.hasOwnProperty('z') + (localStorage + '')); localStorage.n = +(localStorage.n || 0) + 1;</''' + 'script>')
    run()
    out = inside.locator('#o')

    def answer(button, text=None):
        if text is not None:
            inside.locator('dialog input').fill(text)
        inside.locator('dialog button', has_text=button).click()

    inside.locator('#l button').first.click()
    answer('OK')
    expect(inside.locator('#l li')).to_have_count(1)
    ok(inside.locator('#l li').inner_text().startswith('b'), 'a list that is drawn again after the question')
    inside.locator('#v').fill('me')
    inside.locator('#s').click()
    answer('Cancel')
    expect(out).to_have_text('not sent')
    inside.locator('#v').press('Enter')
    answer('OK')
    expect(out).to_have_text('sent me')
    ok(True, 'a form that asks before it sends')
    inside.locator('#w').click()
    answer('OK')
    expect(out).to_have_text('went')
    inside.locator('#t').click()
    answer('OK', '0')
    answer('OK', '7')
    expect(out).to_have_text('n7')
    ok(True, 'after an await, and asking until the answer is good')
    inside.locator('#a').click()
    ok(inside.locator('dialog p').inner_text() == 'one', 'two messages: the first')
    answer('OK')
    ok(inside.locator('dialog p').inner_text() == 'two', 'then the second')
    answer('OK')
    inside.locator('#c').click()
    answer('OK')
    expect(out).to_have_text('x0')
    out.click()
    answer('OK')
    expect(out).to_have_text('again')
    ok(inside.locator('dialog').count() == 0, 'a page that listens to every tap')
    expect(status).to_have_text('NO ERRORS OBSERVED')
    page.wait_for_timeout(300)
    inside.locator('body').evaluate('() => location.reload()')
    expect(out).to_have_text('n=1truetruefalse[object Storage]')
    page.wait_for_timeout(300)
    ok('"n":"2"' in page.evaluate('PC.store.saved(project.id)'), 'a page that reloads itself keeps its newest data')
    inside.locator('#r').click()
    page.wait_for_timeout(500)
    ok(out.inner_text() == '' and page.evaluate('PC.store.saved(project.id)') == '{"n":"1"}', 'and a reset is a reset')
    page.evaluate("current.stop(true); PC.store.keep(project.id, '{}')")
    ok(page.evaluate("PC.saved(JSON.stringify({ a: 'x'.repeat(500001) }))") == '', 'more than the limit is not taken from the page')
    size = page.evaluate('''() => { const p = { files: [{ name: 'a.txt', text: 'x'.repeat(900000) }] }; const s = JSON.stringify({ k: '電'.repeat(400000) });
      return PC.unpack(PC.pack(p, s)).then((z) => [z.files.length, z.saved === s]); }''')
    ok(size == [1, True], 'a big project and big data fit in one zip')

    # another tab with newer data
    page.evaluate("([p]) => openProject(PC.store.list().find((x) => x.name === p))", ['hours'])
    run()
    tab = page.context.new_page()
    tab.goto(base)
    tab.evaluate("PC.store.keep(project.id, '{\"n\":\"41\"}')")
    expect(page.locator('#notice')).to_contain_text('another tab')
    ok(page.evaluate('current.stopped && PC.store.saved(project.id)') == '{"n":"41"}', 'a second tab: the newer data stays')
    page.evaluate("PC.store.keep(project.id, '{}')")
    tab.close()
    run()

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
for (const v of [1, {}, undefined, 'x'.repeat(500001)]) parent.postMessage({ type: 'keep', text: 'bad', value: v }, '*');
r.push(Object.keys(localStorage).length, localStorage.length, 'zz' in localStorage, localStorage.getItem('zz')); document.getElementById('r').textContent = r.join()</''' + 'script>')
    run()
    ok(inside.locator('#r').inner_text() == 'QuotaExceededError,2,2,false,', 'too much is refused as in a browser')
    page.wait_for_timeout(300)
    ok('__proto__' in page.evaluate('PC.store.saved(project.id)') and 'bad' not in page.evaluate('PC.store.saved(project.id)'), 'only text entries are kept')
    run()
    ok(inside.locator('#r').inner_text() == 'QuotaExceededError,2,2,false,' and errors == [], 'odd names survive')
    b.close()
print('ALL OK')
