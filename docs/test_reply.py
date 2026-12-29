"""AI replies: request, paste, choose, apply. Run: python3 docs/test_reply.py (needs what test_v1.py needs)."""
import functools, http.server, sys, threading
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
    ctx = browser.new_context(viewport={'width': 360, 'height': 740}, service_workers='block')
    page = ctx.new_page()
    errors = []
    page.expose_function('appError', lambda m: errors.append(m))  # the app's own errors only, not those of pasted code
    page.add_init_script("if (window === top) for (const t of ['error', 'unhandledrejection']) addEventListener(t, e => appError(String(e.message || e.reason)))")
    page.on('dialog', lambda d: d.accept())
    base = f'http://127.0.0.1:{server.server_port}/'
    tabs = lambda: page.locator('#tabs button').all_inner_texts()
    tab = lambda name: page.get_by_role('tab', name=name, exact=True)
    area = lambda name: page.locator(f'[data-file="{name}"] textarea')
    shot = lambda name: SHOTS and (page.wait_for_timeout(500), page.screenshot(path=str(SHOTS / (name + '.png'))))

    page.goto(base)
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base.rstrip('/'))

    def read(reply, files=(), open_='index.html'):
        got = page.evaluate('([r, f, o]) => PC.readReply(r, f, o)', [reply, [{'name': n, 'text': t} for n, t in files], open_])
        return [(i['name'], i['text']) for i in got['items']], got['other']

    def names(reply, files=(), open_='index.html'):
        return [n for n, _ in read(reply, files, open_)[0]]

    # finding file names, the ways AIs write them
    for label, reply in {
        'line above': 'Here:\n\n**`js/a.js`**\n\n```js\nx\n```', 'heading': '### 1. js/a.js (new)\n```javascript\nx\n```',
        'info string': '```js js/a.js\nx\n```', 'colon': '```js:js/a.js\nx\n```', 'title': '```js title="js/a.js"\nx\n```',
        'only a path': '```js/a.js\nx\n```', 'dot slash': 'File: ./js/a.js\n```\nx\n```', 'tildes': 'js/a.js\n~~~js\nx\n~~~',
        'Windows lines': 'js/a.js\r\n```js\r\nx\r\n```\r\n', 'in a list': '1. js/a.js\n   ```js\n   x\n   ```'}.items():
        ok(read(reply) == ([('js/a.js', 'x')], 0), 'name: ' + label)
    ok(names('```js\n// js/a.js\nx\n```') == ['js/a.js'] and names('```css\n/* css/m.css */\nx\n```') == ['css/m.css'] and names('```html\n<!-- filename: a.html -->\nx\n```') == ['a.html'], 'name: first comment')
    ok(names('```html\nx\n```\n```css\nx\n```\n```js\nx\n```') == ['index.html', 'style.css', 'script.js'], 'no names: the usual three')
    ok(names('```js\nx\n```', [('app.js', '')]) == ['app.js'], 'no name: the only script')
    ok(names('```js\nx\n```', [('a.js', ''), ('b.js', '')], 'b.js') == ['b.js'], 'no name: the open script')
    ok(names('a.js\n```js\nx\n```', [('js/a.js', '')]) == ['js/a.js'], 'a short name finds the file in its folder')
    page.evaluate('PC.jsxTool()')
    jsx = "import { useState } from 'react';\n\nexport default function App() {\n  const [n] = useState(1);\n\n  return <p>Don't {n}</p>;\n}"
    html = '<!DOCTYPE html>\n<html>\n<body>\n\n<h1>Hi</h1>\n</body>\n</html>'
    game = 'import random\n\nwhile True:\n    g = int(input("Guess: "))\n    break'
    for text, want, why in [(jsx, [('App.jsx', jsx)], 'only the code of a component'), ('Here it is (a counter):\n\njsx\n' + jsx + '\n\nWant more (like colours)?', [('App.jsx', jsx)], 'a component between words'),
                            ('Sure:\n\nhtml\n' + html + '\n\nEnjoy!', [('index.html', html)], 'a page between words'), (game, [('main.py', game)], 'only a Python program'),
                            ('index.html\n<h1>x</h1>\n\n**style.css**\nh1 { color: red }\n\nscript.js\nlet a = 1;\n\na;\n\nThat is all.', [('index.html', '<h1>x</h1>\n'), ('style.css', 'h1 { color: red }\n'), ('script.js', 'let a = 1;\n\na;')], 'three files without fences'),
                            ("I can't do that. Which colours (for example) do you want?", [], 'only words')]:
        ok([(n, t.strip()) for n, t in read(text)[0]] == [(n, t.strip()) for n, t in want], 'copied without fences: ' + why)
    ok(page.evaluate("PC.doubt('a.js', '// Load existing items...\\nlet a = 1; // see https://x.y/...', [], false)") == '', 'ordinary comments are no gap')
    ok(read('Run this:\n```bash\npython a.js\n```\n```python\nx\n```', [('index.html', 'x')]) == ([('', 'x')], 1) and read('```bash\nls\n```') == ([], 1), 'commands are no files, and Python for a web page asks where it goes')
    ok(read('```python\nx\n```') == ([('main.py', 'x')], 0) and read('b.py\n```py\nx\n```', [('index.html', 'x')]) == ([('b.py', 'x')], 0), 'Python for an empty project, or with a name, is a file')
    ok(names('```\nmystery\n```') == [''], 'an unnamed block is left to choose')
    ok(names('../../x.js\n```js\nx\n```') == ['x.js'] and names('a.js and b.js\n```js\nx\n```') == ['script.js'], 'no escape paths, no pick between two names')
    ok(read('n.md\n````md\n```js\nx\n```\n````') == ([('n.md', '```js\nx\n```')], 0), 'longer fence holds a shorter one')
    ok(read('<!doctype html>\n<p>x') == ([('index.html', '<!doctype html>\n<p>x')], 0) and read('just words') == ([], 0), 'bare page, bare words')

    ok(page.evaluate("(() => { const t = performance.now(); PC.readReply('a'.repeat(200000) + '\\n```js\\nx\\n```', [], ''); return performance.now() - t })()") < 300, 'a very long line does not hang it')
    ok(page.evaluate("(() => { const a = document.querySelectorAll('textarea')[1]; a.value = 'a{b:url(data:x,' + 'A'.repeat(29000) + ')}'; const t = performance.now(); PC.paint(a); a.value = ''; PC.paint(a); return performance.now() - t })()") < 300, 'embedded data in a style does not hang the editor')

    # comparing
    diff = lambda a, b: ''.join(op for op, _ in page.evaluate('([a, b]) => PC.diff(a, b)', [a, b]))
    ok(diff('a\nb\nc', 'a\nx\nc') == ' -+ ' and diff('', 'a\nb') == '++' and diff('a', '') == '-' and diff('a\na', 'a') in (' -', '- ') and diff('a\nb\nc\nd', 'b\nq\nd') == '- -+ ', 'line diff')
    ok(page.evaluate("""() => { const r = (n) => Array.from({ length: n }, () => 'abcdef'[Math.random() * 6 | 0]).join('\\n');
      for (let i = 0; i < 300; i++) { const a = r(1 + i % 23), b = r(1 + i % 17), d = PC.diff(a, b), side = (o) => d.filter(([x]) => x !== o).map(([, l]) => l).join('\\n');
        if (side('+') !== a || side('-') !== b) return false } return true }"""), 'line diff rebuilds both sides (300 random pairs)')
    ok(page.evaluate("(() => { const t = performance.now(); PC.diff('a\\n'.repeat(9000) + 'b', 'c\\n'.repeat(9000)); return performance.now() - t })()") < 500, 'a huge diff stays quick')

    # the loop: run, copy the request, paste the answer, run
    tab('index.html').click()
    area('index.html').fill('<h1 id="h">hi</h1>\n<pre>```</pre>\n')
    tab('script.js').click()
    area('script.js').fill('const n = 1;\nh.textContent = m;\n' + '\n'.join(f'// keep {i}' for i in range(12)))
    page.click('#run')
    expect(page.locator('#output')).to_contain_text('m is not defined (script.js line 2)')
    page.click('#fix')
    expect(page.locator('#sent')).to_be_visible()
    shot('sent')
    page.click('#sent-no')
    packet = page.evaluate('navigator.clipboard.readText()').replace('\r', '')
    ok(packet.startswith('My small web app does not work') and 'm is not defined (script.js line 2)' in packet, 'request holds the error')
    had = page.evaluate('project.files.filter((f) => f.text).map((f) => [f.name, f.text])')
    ok(read(packet)[0] == [tuple(f) for f in had], 'the request reads back as the same files')
    shot('request')
    page.click('#close')

    page.click('#paste-open')
    page.wait_for_timeout(250)
    fixed = area('script.js').input_value().replace('= m', '= n')
    page.evaluate('t => navigator.clipboard.writeText(t)', 'The variable was wrong.\n\n**script.js**\n```js\n' + fixed + '\n```\nAnd some style:\n```css\nh1 { color: rgb(9, 9, 9) }\n```\nThen run\n```bash\nls\n```')
    page.click('#paste-clip')
    expect(page.locator('#paste-info')).to_contain_text('Found 2 files')
    ok(page.locator('#paste-ok').inner_text() == 'Use 2 files and run' and 'Skipped 1 block' in page.locator('#paste-info').inner_text(), 'reply read from the clipboard')
    page.locator('#paste-list summary').first.click()
    ok(page.locator('#paste-list pre').first.inner_text().split('\n')[:3] == ['  const n = 1;', '- h.textContent = m;', '+ h.textContent = n;'], 'changes are shown before anything is replaced')
    shot('paste')
    page.click('#paste-ok')
    expect(page.locator('#notice')).to_contain_text('Changed script.js, style.css')
    expect(page.locator('#undo')).to_be_visible()
    expect(page.locator('#status')).to_have_text('NO ERRORS OBSERVED', timeout=8000)
    expect(page.frame_locator('#preview iframe').locator('h1')).to_have_text('1')
    ok(True, 'fixed and running')
    page.click('#fix')
    page.fill('#request-text', 'make it blue')
    page.click('#request-ok')
    ok('What I want: make it blue' in page.evaluate('navigator.clipboard.readText()'), 'without errors the request asks what to change')
    page.click('#sent-no')
    page.click('#close')

    # a key does not leave by accident
    tab('script.js').click()
    keep = area('script.js').input_value()
    area('script.js').fill('const key = "sk-' + 'a1' * 12 + '"\nnope()')
    page.click('#run')
    expect(page.locator('#fix')).to_have_text('Fix it with an AI')
    page.evaluate("window.confirm = (m) => (window.asked = m, false)")
    page.evaluate("navigator.clipboard.writeText('before')")
    page.click('#fix')
    page.wait_for_timeout(100)
    ok('script.js seems to hold a secret key' in page.evaluate('asked') and page.evaluate('navigator.clipboard.readText()') == 'before', 'a secret key: asks first, and No copies nothing')
    page.click('#close')
    area('script.js').fill(keep)

    # handoff notes
    page.click('#more')
    page.click('#m-notes')
    ok(tabs()[-1] == 'NOTES.md' and area('NOTES.md').input_value().startswith('# Notes for the next AI'), 'notes open as a file of the project')
    area('NOTES.md').fill('# Notes\n\n## Next\nadd sound')
    page.click('#more')
    page.click('#m-notes')
    ok(tabs().count('NOTES.md') == 1 and 'add sound' in area('NOTES.md').input_value(), 'opening them again keeps what was written')
    page.click('#run')
    packet = page.evaluate('quick()')
    ok('Read NOTES.md first' in packet and 'add sound' in packet, 'the request carries the notes and asks for an update')
    page.click('#close')

    # doubtful blocks start unticked
    def paste(reply):
        page.click('#paste-open')
        page.wait_for_function('navigator.clipboard.readText().then(() => new Promise((r) => setTimeout(() => r(true), 50)), () => true)')
        page.fill('#paste-text', reply)
        return [t.is_checked() for t in page.locator('#paste-list .tick').all()], page.locator('.doubt').all_inner_texts()

    before = page.evaluate('JSON.stringify(project.files)')
    for reply, why in [('script.js\n```js\nconst n = 2;\n// ... rest of your code\n```', 'left parts out'), ('script.js\n```js\nconst n = 2;\n```', 'Much shorter'),
                       ('script.js\n```js\n' + fixed + '\nif (n) {\n```', 'cut off'), ('script.js\n```js\n' + fixed, 'ends in the middle')]:
        ticks, doubts = paste(reply)
        ok(ticks == [False] and why in doubts[0] and page.locator('#paste-ok').inner_text() == 'Use anyway', 'not ticked: ' + why)
        shot('doubt')
        page.click('#paste-no')
    ticks, _ = paste('script.js\n```js\n' + fixed + '\n// 1\n```\nor\nscript.js\n```js\n' + fixed + '\n// 1\n// 2\n```')
    ok(ticks == [False, True], 'two versions of one file: the longer')
    page.locator('#paste-list .tick').first.click()
    ok([t.is_checked() for t in page.locator('#paste-list .tick').all()] == [True, False], 'only one version can be ticked')
    page.click('#paste-no')
    ok(page.evaluate('JSON.stringify(project.files)') == before, 'cancel changes nothing')
    paste('```\nhello\n```')
    page.locator('#paste-list .row button').click()
    page.fill('#ask-text', 'notes.txt')
    page.click('#ask-ok')
    expect(page.locator('#paste-ok')).to_have_text('Use 1 file and run')
    page.click('#paste-ok')
    ok(tabs()[-1] == 'notes.txt' and area('notes.txt').input_value() == 'hello', 'an unnamed block goes where the user says')
    page.click('#paste-open')
    page.wait_for_function('navigator.clipboard.readText().then(() => new Promise((r) => setTimeout(() => r(true), 50)), () => true)')
    page.fill('#paste-text', '<img src=x onerror=appError("xss")>.js\n```js\n<img src=x onerror=appError("xss")>\n```')
    page.wait_for_timeout(200)
    ok(page.locator('#paste-list img').count() == 0 and page.evaluate('document.documentElement.scrollWidth <= 360'), 'pasted text stays text')
    page.click('#paste-no')
    page.set_viewport_size({'width': 1280, 'height': 800})
    page.click('#paste-open')
    shot('paste-wide')
    page.click('#paste-no')
    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
server.shutdown()
print('ALL OK')
