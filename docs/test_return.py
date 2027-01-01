"""Coming back: small answers add instead of replace, an app opens as an app, exports work, iPhones get the warning.
Run: python3 docs/test_return.py"""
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
CSS = 'body { margin: 0; }\nh1 { color: red; }\nul { padding: 0; }\nli { margin: 4px; }\n'
JS = '\n'.join(f'function f{i}() {{ return {i}; }}' for i in range(6)) + '\nlocalStorage.n = 1;\n'
PAGE = '<!doctype html><html><head><link rel="stylesheet" href="style.css"></head><body><h1>Hi</h1><button id="a">a</button><button id="b">b</button><a id="c" download="c.txt" href="data:text/plain,hi%20you">c</a><script src="script.js"></script><script>const save = (gone) => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["x,y"], { type: "text/csv" })); a.download = "../ho\\u202eurs.csv"; if (!gone) document.body.append(a); a.click(); URL.revokeObjectURL(a.href); }; document.getElementById("a").onclick = () => save(false); document.getElementById("b").onclick = () => save(true);</script></body></html>'
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 700}, service_workers='block')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base)
    ctx.add_init_script("if (top === self) Object.defineProperty(navigator, 'standalone', { value: false, configurable: true })")
    page = ctx.new_page()
    page.goto(base)
    text = lambda name: page.evaluate('n => textOf(n)', name)
    full = lambda: page.evaluate("document.body.classList.contains('full')")
    page.evaluate("([a, b, c]) => openProject(PC.store.fresh('t', [{ name: 'index.html', text: a }, { name: 'style.css', text: b }, { name: 'script.js', text: c }]))", [PAGE, CSS, JS])

    def paste(reply):
        page.click('#paste-open')
        page.fill('#paste-text', reply)
        return page.locator('#paste-list').inner_text()

    ok('Nothing is removed' in paste('Just add:\n```css\nbutton { font-size: 20px; }\n```'), 'a few CSS rules are added')
    page.click('#paste-ok')
    ok(text('style.css') == CSS + '\nbutton { font-size: 20px; }\n', 'and the old rules stay')
    page.click('#undo')
    ok(text('style.css') == CSS, 'undo takes them out')
    paste('```css\n' + CSS.replace('red', 'blue') + '```')
    page.click('#paste-ok')
    ok('blue' in text('style.css') and 'red' not in text('style.css'), 'a complete style file still replaces')
    paste('index.html\n```html\n<!doctype html><html><body>new</body></html>\n```\nstyle.css\n```css\np { color: red; }\n```')
    ok(page.evaluate("found.every(f => !f.added)"), 'a new page brings its own styles')
    page.click('#paste-no')
    for name, part in [('html', '<button>new</button>'), ('js', 'function f1() { return 9; }')]:
        ok('only a part' in paste(f'```{name}\n{part}\n```') and page.inner_text('#paste-ok') == 'Use anyway', name + ': a part is not ticked')
        page.click('#paste-whole')
        expect(page.locator('#paste-info')).to_contain_text('same AI chat')
        sent = page.evaluate('navigator.clipboard.readText()')
        ok('only a part of ' + {'html': 'index.html', 'js': 'script.js'}[name] in sent and text({'html': 'index.html', 'js': 'script.js'}[name]).strip() in sent.replace('\r', ''), name + ': one tap asks for the whole file')
        page.fill('#paste-text', sent)
        ok('your request, not the answer' in page.inner_text('#paste-info'), name + ': that request is not taken for an answer')
        page.click('#paste-no')
    ok(page.evaluate("[...document.querySelectorAll('input, textarea, select')].every(e => e.id || e.name)"), 'every form field has a name')
    page.evaluate("t => openProject(PC.store.fresh('copy', [{ name: 'index.html', text: t }]))", '<button id="k">copy</button><p id="o"></p><script>document.getElementById("k").onclick = async () => { try { await navigator.clipboard.writeText("from the app"); o.textContent = "done"; } catch (e) { o.textContent = e.name; } };</script>')
    page.click('#run')
    page.frame_locator('#preview iframe').locator('#k').click()
    expect(page.frame_locator('#preview iframe').locator('#o')).to_have_text('done')
    ok(page.evaluate('navigator.clipboard.readText()') == 'from the app', 'a Copy button in an app copies')
    page.evaluate("([a, b, c]) => openProject(PC.store.fresh('t', [{ name: 'index.html', text: a }, { name: 'style.css', text: b }, { name: 'script.js', text: c }]))", [PAGE, CSS, JS])

    page.click('#run')
    expect(page.locator('#safe')).to_be_visible()
    ok('Home Screen' in page.inner_text('#safe'), 'an iPhone is told how to keep what the app saved')
    page.wait_for_timeout(2300)
    page.reload()
    expect(page.frame_locator('#preview iframe').locator('h1')).to_have_text('Hi')
    ok(full(), 'an app that ran well opens as an app, full screen')
    for id_ in 'abc':
        page.frame_locator('#preview iframe').locator('#' + id_).click()
        expect(page.locator('#give')).to_be_visible()
        with page.expect_download() as d:
            page.click('#give-ok')
        got = (d.value.suggested_filename, Path(d.value.path()).read_text())
        ok(got == ('c.txt', 'hi you') if id_ == 'c' else got[1] == 'x,y' and got[0].endswith('urs.csv') and '/' not in got[0] and '\u202e' not in got[0], 'a file the app made is saved: ' + id_)
    page.click('#close')
    ok(page.evaluate("+$('tabs').style.getPropertyValue('--n')") > 20, 'the open tab is marked again after full screen')
    page.click('#safe-ok')
    page.wait_for_timeout(2300)
    page.reload()
    ok(not full() and page.locator('#preview iframe').count() == 1 and page.locator('#safe').is_hidden(), 'who left full screen comes back to the running app beside its code')
    page.evaluate("project.asked = true; PC.store.save(project)")
    page.reload()
    ok(page.locator('#preview iframe').count() == 0, 'not while you are fetching an answer')
    page.evaluate("project.asked = false; $('run').click()")
    page.reload()
    page.wait_for_timeout(300)
    ok(page.locator('#preview iframe').count() == 0, 'an app that took the browser down at once opens as code')
    page.evaluate("openProject(PC.store.fresh('flood', [{ name: 'index.html', text: '<script>for (let i = 0; i < 50; i++) parent.postMessage({ type: \"file\", text: \"x\", value: new ArrayBuffer(1), line: 5 }, \"*\")</' + 'script>' }]))")
    page.click('#run')
    page.wait_for_timeout(500)
    ok(page.locator('#give').is_hidden(), 'a message without the number of the turn is no file')
    b.close()
print('ALL OK')
