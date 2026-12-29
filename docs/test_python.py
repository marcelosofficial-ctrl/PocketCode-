"""Python in a project. Run: python3 docs/test_python.py (needs what test_v1.py needs)."""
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
    ok(not any('pyodide' in u for u in asked), 'nothing of Python is downloaded before it is needed')

    # the editor
    page.click('#project')
    page.click('#p-python')
    page.fill('#ask-text', 'Snake facts')
    page.click('#ask-ok')
    area = page.locator('[data-file="main.py"] textarea')
    area.focus()
    page.keyboard.type('def hi(name):\nreturn f"hi {name}"')
    ok(area.input_value() == 'def hi(name):\n    return f"hi {name}"', 'Enter after a colon goes four deeper; quotes pair')
    ok(page.locator('.hl .key').all_inner_texts() == ['def', 'return'], 'Python is coloured')

    # a real program: standard library, project files, several modules
    project(main_dot_py='''import json, sys, datetime, dataclasses, collections, statistics, re, csv, asyncio
from tools.maths import double
from pathlib import Path

@dataclasses.dataclass
class P:
    x: int = 1

async def later():
    await asyncio.sleep(0)
    return 'async'

print(sys.version.split()[0], P(2), double(21), json.load(open('data.json'))['n'])
for row in csv.reader(open('t.csv')): print(row)
print(__name__, __file__, type(sys.modules['__main__'].P).__name__)
Path('out.txt').write_text('made by python')
print('no newline', end='')
''', tools__maths_dot_py='def double(n):\n    return n * 2\n', data_dot_json='{"n": 7}', t_dot_csv='a,b\n')
    run()
    text = out.inner_text()
    ok('3.14.2 P(x=2) 42 7' in text and "['a', 'b']" in text and '__main__ main.py type' in text and 'no newline' in text, 'standard library, project files and modules work')
    ok(page.locator('#preview').bounding_box()['height'] == 0, 'no empty page above the output')
    shot('python')
    page.click('#made')
    ok(page.evaluate("textOf('out.txt')") == 'made by python' and page.locator('#undo').is_visible(), 'a file the program wrote can be kept')

    # errors
    project(main_dot_py='from util import f\n\nprint("before")\nf(0)', util_dot_py='def f(n):\n    return 1 / n')
    run('FAIL')
    expect(out).to_contain_text('ZeroDivisionError: division by zero (util.py line 2)')
    ok('main.py line 4' in out.inner_text() and 'before' in out.inner_text(), 'an error names its file and line, and the way there')
    page.locator('#output .error button').click()
    ok(page.evaluate('file.name') == 'util.py', 'tap a Python error: opens the file')
    run('FAIL')
    ok('before' in out.inner_text(), 'main.py runs, also from the file it uses')
    page.click('#fix')
    page.click('#sent-no')
    packet = page.evaluate('navigator.clipboard.readText()')
    ok(packet.startswith('My small Python program does not work') and 'standard library only' in packet and 'util.py\n```py\n' in packet and 'Web pages' not in packet, 'the request explains Python to the AI')
    ok(page.evaluate("(t) => PC.readReply(t, project.files, 'util.py').items.map((i) => i.name)", packet) == ['main.py', 'util.py'], 'and reads back as the same files')
    project(main_dot_py='x = 1\nif x\n  pass')
    run('FAIL')
    expect(out).to_contain_text("SyntaxError: expected ':' (main.py line 2)")
    project(main_dot_py='import numpy')
    run('FAIL')
    expect(out).to_contain_text('numpy is not here')
    project(main_dot_py='import sys\nprint("bye")\nsys.exit()')
    run()
    ok(True, 'syntax errors, missing packages and exit() are explained')

    project(main_dot_py='import asyncio, sqlite3\nasync def one(n):\n    await asyncio.sleep(0.1)\n    return n\nasync def main():\n    print(await asyncio.gather(one(1), one(2)))\nasyncio.run(main())\nasyncio.run(main())\nprint(sqlite3.connect(":memory:").execute("select 6 * 7").fetchone())\nprint("10%\\r20%\\r\\x1b[31mred\\x1b[0m")')
    run()
    ok(out.inner_text().split('\n') == ['[1, 2]', '[1, 2]', '(42,)', 'red'], 'asyncio, sqlite and progress lines work')

    # input()
    project(main_dot_py='''import random
print('secret', random.randint(1, 10**9))
name = input('Your name? ')
def ages():
    while True:
        try:
            return int(input('Age? '))
        except:
            print('a number please')
print(name, ages() + 1)
''')
    run('Waiting for your answer')
    ok(page.locator('#answer label').inner_text() == 'Your name? ', 'input() asks')
    first = out.inner_text().split('\n')[0]
    shot('input')
    for answer in ('Zoë <b>', 'ten', '41'):
        page.fill('#answer-text', answer)
        page.click('#answer button')
        page.wait_for_timeout(300)
    expect(status).to_contain_text('NO ERRORS')
    text = out.inner_text()
    ok('Zoë <b> 42' in text and text.count('secret') == 1 and first in text and text.count('a number please') == 1 and page.locator('#answer').is_hidden(), 'answers go in, nothing is printed twice, random stays the same')

    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
server.shutdown()
print('ALL OK')
