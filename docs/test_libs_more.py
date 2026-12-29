"""Libraries and JSX: what the review of v5.2 found stays fixed. Run: python3 docs/test_libs_more.py (needs what test_v1.py needs)."""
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

    asked_for = []
    page.on('request', lambda r: asked_for.append(r.url))

    def until(where, test, tenths): # wait_for_function needs eval, which the page forbids
        while tenths and not where.evaluate('!!(' + test + ')'):
            page.wait_for_timeout(100)
            tenths -= 1

    def web(files, look='document.body.innerText', wait='', pause=500):
        """Run files in the sandbox as the app does. Returns { errors, logs, blocked, notes, seen }: seen is what the expression look gives in the page."""
        page.evaluate("""([files]) => {
          const list = Object.entries(files).map(([name, text]) => ({ name, text }));
          window.testBox = document.body.appendChild(document.createElement('div'));
          testBox.style.cssText = 'position:fixed;inset:0;z-index:99;background:#fff'; // on screen, or nothing is drawn
          const r = window.testRun = PC.run(list, list.find((f) => PC.isPage(f.name)), testBox, () => {});
          testBox.classList.add('preview');
          r.frame.style.cssText = 'width:100%;height:100%;border:0';
        }""", [files])
        until(page, 'testRun.loaded || testRun.timedOut', 200)
        frame = page.frames[-1] if len(page.frames) > 1 else None
        if wait:
            until(frame, wait, 40)
        page.wait_for_timeout(pause)
        seen = frame.evaluate(look) if frame and look else None
        r = page.evaluate('({ errors: testRun.errors, logs: testRun.logs, blocked: testRun.blocked, loops: testRun.loops, notes: testRun.notes })')
        page.evaluate('() => { testRun.stop(); testBox.remove(); }')
        return {**r, 'seen': seen}

    def fine(r, name, seen=None):
        good = not r['errors'] and not r['blocked'] and not r['notes'] and (seen is None or seen(r['seen']))
        if not good:
            print(r)
        ok(good, name)

    CLASS = "[document.querySelector('#a').className, getComputedStyle(document.querySelector('#a')).backgroundColor]"
    r = web({'index.html': '<link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css"><div id="a" class="bg-primary bg-opacity-25">x</div><script src="https://ajax.googleapis.com/ajax/libs/jquery/3.7.1/jquery.min.js"></script><script>console.log($("#a").text(), "bg-red bg-opacity-50")</script>'}, CLASS)
    fine(r, 'Bootstrap keeps its opacity classes, and other addresses work', lambda s: s == ['bg-primary bg-opacity-25', 'rgba(13, 110, 253, 0.25)'])
    ok(r['logs'] == ['x bg-red bg-opacity-50'], 'text stays as written')
    r = web({'App.jsx': 'import "./i.css";\nexport default () => <p id="a" className="hover:p-1 bg-opacity-50 bg-black">x</p>;', 'i.css': '@import url("https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap");\n@tailwind base;\n@tailwind utilities;\n#a { @apply p-4 hover:bg-opacity-80 text-brand; }',
             'tailwind.config.js': "import x from 'y';\n/** @type {import('tailwindcss').Config} */\nexport default { content: [], theme: { extend: { colors: { brand: '#010203' } } }, plugins: [require('z')] }"}, "((c) => [c.backgroundColor, c.padding, c.color])(getComputedStyle(document.querySelector('#a')))")
    fine(r, 'Tailwind with a web font, a config file and old opacity', lambda s: s == ['oklab(0 0 0 / 0.5)', '16px', 'rgb(1, 2, 3)'])

    # projects of build tools
    r = web({'index.html': '<div id="root"></div><script type="module" src="/src/main.tsx"></script>', 'src/main.tsx': "import React, { Suspense } from 'react';\nimport { createRoot } from 'react-dom/client';\nimport { Color } from './color';\nimport css from './a.module.css';\nimport debounce from 'lodash/debounce';\nimport { u } from './u.js';\nconst Foo = React.lazy(() => import('./Foo'));\ncreateRoot(document.getElementById('root')!).render(<Suspense fallback=\"w\"><p id=\"a\" className={css.card}>{Color.Red}{typeof debounce(() => 1, 5).cancel}{u}{String(import.meta.env.VITE_X)}{process.env.NODE_ENV}</p><Foo /></Suspense>);",
             'src/color.ts': 'export enum Color { Red = "red" }', 'src/a.module.css': '.card { background: rgb(1, 1, 1) }', 'src/Foo.tsx': 'export default function Foo() { return <b>foo</b>; }', 'src/u.ts': 'export const u = 7;',
             'src/types.ts': 'export interface A { a: 1 }', 'src/vite-env.d.ts': '/// <reference types="vite/client" />', 'src/App.test.js': "test('x', () => {})"}, "[document.body.innerText, getComputedStyle(document.querySelector('#a')).backgroundColor]")
    fine(r, 'lazy parts, enums, style modules, settings, tests and types', lambda s: s[0].split() == ['redfunction7undefineddevelopment', 'foo'] and s[1] == 'rgb(1, 1, 1)')
    r = web({'index.html': '<div id="root"></div><script src="https://unpkg.com/@babel/standalone/babel.min.js"></script><script type="text/babel" data-presets="react,typescript">interface P { a: string }\nconst A = ({ a }: P) => <b>{a}</b>;\nReactDOM.createRoot(document.getElementById("root")!).render(<A a="ts" />);</script>'})
    fine(r, 'TypeScript inside a page', lambda s: s == 'ts')

    # components that nothing shows
    fine(web({'App.jsx': '// no createRoot(x) here\nexport function App() { return <b>named</b>; }'}), 'an App without a default export is shown', lambda s: s == 'named')
    r = web({'Card.jsx': 'export function Card() { return <b>card</b>; }'})
    ok(any('Nothing puts a component' in n for n in r['notes']), 'otherwise it says what is missing')
    r = web({'App.jsx': 'nope.x;\nexport default () => <b>x</b>;'})
    ok(len(r['errors']) == 1 and 'nope' in r['errors'][0] and '(App.jsx line 1)' in r['errors'][0], 'a file that stops early gives one error')
    ok(page.evaluate("PC.doubt('src/App.js', 'export default function App() { return <div>x</div>; }', [], false)") == '', 'JSX in a pasted .js file is no reason for doubt')

    # three.js of 2021: the middle of a lit ball. The real r128 gives 184.
    ball = """<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
const s = new THREE.Scene(), k = new THREE.PerspectiveCamera(75, 1, .1, 100), r = new THREE.WebGLRenderer(); r.setSize(100, 100); k.position.z = 3;
s.add(new THREE.Mesh(new THREE.SphereGeometry(1, 32, 32), new THREE.MeshStandardMaterial({ color: 0xffffff })), new THREE.AmbientLight(0x404040)); const p = new THREE.PointLight(0xffffff, 1, 100); p.position.set(10, 10, 10); s.add(p); r.render(s, k);
const g = r.getContext(), b = new Uint8Array(4); g.readPixels(50, 50, 1, 1, g.RGBA, g.UNSIGNED_BYTE, b); console.log(b[0]);</script>"""
    r = web({'index.html': ball})
    fine(r, 'old three.js pages run')
    ok(abs(int(r['logs'][0]) - 184) < 10, 'and are as bright as they were')

    # an old run stays out of the next one
    got = page.evaluate("""async () => {
      const real = PC.linkAll; const wait = (ms) => new Promise((r) => setTimeout(r, ms)); let fail, seen = 0;
      PC.linkAll = (f, p, b, progress) => new Promise((_, no) => { fail = () => { progress(5); no(new Error('x')); }; });
      const r = PC.run([{ name: 'a.js', text: "import * as d3 from 'framer-motion'" }], undefined, document.createElement('div'), () => { seen += 1; });
      r.stop(); fail(); await wait(200); PC.linkAll = real; return seen;
    }""")
    ok(got == 0, 'a stopped run says nothing more')
    ok(not errors, 'no errors in the app itself')
    browser.close()
print('ALL OK')
