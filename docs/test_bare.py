"""Code pasted without ``` fences: is all of it read, and nothing of the words around it?
Run: python3 docs/test_bare.py"""
import functools, http.server, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright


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
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_context(service_workers='block').new_page()
    page.goto(base)
    def read(reply, files=(), open_='index.html'):
        got = page.evaluate('([r, f, o]) => PC.readReply(r, f, o)', [reply, [{'name': n, 'text': t} for n, t in files], open_])
        return [(i['name'], i['text']) for i in got['items']], got['other']
    page.evaluate('PC.jsxTool()')
    jsx = "import { useState } from 'react';\n\nexport default function App() {\n  const [n] = useState(1);\n\n  return <p>Don't {n}</p>;\n}"
    html = '<!DOCTYPE html>\n<html>\n<body>\n\n<h1>Hi</h1>\n</body>\n</html>'
    game = 'import random\n\nwhile True:\n    g = int(input("Guess: "))\n    break'
    for text, want, why in [(jsx, [('App.jsx', jsx)], 'only the code of a component'), ('Here it is (a counter):\n\njsx\n' + jsx + '\n\nWant more (like colours)?', [('App.jsx', jsx)], 'a component between words'),
                            ('Sure:\n\nhtml\n' + html + '\n\nEnjoy!', [('index.html', html)], 'a page between words'), (game, [('main.py', game)], 'only a Python program'),
                            ('index.html\n<h1>x</h1>\n\n**style.css**\nh1 { color: red }\n\nscript.js\nlet a = 1;\n\na;\n\nThat is all.', [('index.html', '<h1>x</h1>\n'), ('style.css', 'h1 { color: red }\n'), ('script.js', 'let a = 1;\n\na;')], 'three files without fences'),
                            ("I can't do that. Which colours (for example) do you want?", [], 'only words')]:
        ok([(n, t.strip()) for n, t in read(text)[0]] == [(n, t.strip()) for n, t in want], 'copied without fences: ' + why)
    js = 'const a = 1;\n\nfunction go() {\n  a();\n}'
    py = 'page = """<html><b>x</b></html>"""\n\nprint(page)'
    for text, want, why in [('Вот код (игра):\n\npython\n' + game + '\n\nУдачи!', [('main.py', game)], 'words in another language'), (js + '\n\nx = () => {\n  add(4', [('script.js', js + '\n\nx = () => {\n  add(4')], 'cut off: nothing is dropped'),
                            (py, [('main.py', py)], 'a page inside a program'), ('Files:\n\nindex.html\nstyle.css\nscript.js\n\nHTML\n' + html + '\n\nCSS\nh1 { color: red }\n\nJavaScript\n' + js, [('index.html', html), ('style.css', 'h1 { color: red }'), ('script.js', js)], 'labels instead of names'),
                            ('// src/Button.jsx\n' + jsx, [('src/Button.jsx', '// src/Button.jsx\n' + jsx)], 'the name in the first line'), ('interface P { a: string }\nconst x: P = { a: "b" };', [('script.ts', 'interface P { a: string }\nconst x: P = { a: "b" };')], 'TypeScript'),
                            ('--- a/x.js\n+++ b/x.js\n@@ -1 +1 @@\n-a();\n+b();', [], 'a patch is no file')]:
        ok(read(text)[0] == [list(w) for w in want] or read(text)[0] == want, 'copied without fences: ' + why)
    ok(page.evaluate("t => PC.doubt('main.py', t, [], PC.readReply(t, [], '').items[0].open)", 'x = 1\n\nThen add this part below it please\n\nprint(x)').startswith('Some words'), 'words in the middle get a doubt')
    ok(page.evaluate("PC.doubt('a.js', '// Load existing items...\\nlet a = 1; // see https://x.y/...', [], false)") == '', 'ordinary comments are no gap')
    b.close()
print('ALL OK')
