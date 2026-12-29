"""Libraries, JSX and TypeScript. Run: python3 docs/test_libs.py (needs what test_v1.py needs)."""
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

    # nothing is downloaded before a project needs it
    r = web({'index.html': '<p>plain</p><script src="a.js"></script>', 'a.js': 'const s = "</p>"; console.log(1)'})
    ok(not any('vendor/libs' in u for u in asked_for), 'a page without libraries downloads none')

    # one component, as an AI gives it: no page, no import of React, Tailwind classes
    app = """import { useState } from 'react';
import { Heart, Check } from 'lucide-react';

export default function App() {
  const [n, setN] = useState(0);
  return (
    <div className="p-4 bg-blue-500 text-white">
      <h1 className="text-2xl font-bold">Don't panic</h1>
      <button id="b" onClick={() => setN(n + 1)}><Heart /> {n}</button>
      {n > 0 && <Check />}
    </div>
  );
}
"""
    r = web({'App.jsx': app}, "(document.querySelector('#b').click(), new Promise((r) => setTimeout(() => r([document.body.innerText, getComputedStyle(document.querySelector('h1').parentNode).padding, document.querySelectorAll('svg').length]), 300)))")
    fine(r, 'a lone React component shows itself, with hooks, icons and Tailwind', lambda s: "Don't panic" in s[0] and '1' in s[0] and s[1] == '16px' and s[2] == 2)
    ok(any('vendor/libs/react.js' in u for u in asked_for) and not any('three' in u for u in asked_for), 'only what it needs is downloaded')
    ok(page.evaluate("caches.keys()").count('pocketcode:libs-1') == 1, 'libraries are kept for offline use')

    # a project from a build tool: folders, no endings, styles, data, TypeScript
    r = web({'index.html': '<div id="root"></div><script type="module" src="/src/main.tsx"></script>',
             'src/main.tsx': "import React from 'react';\nimport { createRoot } from 'react-dom/client';\nimport App from './App';\nimport './index.css';\ncreateRoot(document.getElementById('root')!).render(<React.StrictMode><App /></React.StrictMode>);\n",
             'src/App.tsx': "import type { FC } from 'react';\nimport { Card } from '@/components/Card';\nimport list from './data.json';\ninterface Row { id: number; name: string }\nconst App: FC = () => <ul>{(list as Row[]).map((r) => <Card key={r.id} name={r.name} />)}</ul>;\nexport default App;\n",
             'src/components/Card.tsx': "type Props = { name: string };\nexport function Card({ name }: Props) { return <li className=\"card\">{name}</li>; }\n",
             'src/index.css': '.card { color: rgb(1, 2, 3); }', 'src/data.json': '[{"id":1,"name":"One"},{"id":2,"name":"Two"}]'},
            "[document.body.innerText, getComputedStyle(document.querySelector('.card')).color]")
    fine(r, 'a project made for a build tool runs', lambda s: s[0].split() == ['One', 'Two'] and s[1] == 'rgb(1, 2, 3)')

    # React from a CDN with Babel in the page, in two files
    r = web({'index.html': '<html><head><script crossorigin src="https://unpkg.com/react@18/umd/react.development.js"></script><script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>\n<script src="https://unpkg.com/@babel/standalone/babel.min.js"></script></head><body>\n<script type="text/babel" src="list.jsx"></script>\n<script type="text/babel">\n  const { useState } = React;\n  function App() { const [x] = useState("hi"); return <div>{x}<List /></div>; }\n  ReactDOM.createRoot(document.getElementById("root")).render(<App />);\n</script><div id="root"></div></body></html>',
             'list.jsx': 'const { useState } = React;\nfunction List() { const [l] = useState(["a", "b"]); return <ul>{l.map((x) => <li key={x}>{x}</li>)}</ul>; }'})
    fine(r, 'React and Babel from a CDN', lambda s: s.split() == ['hi', 'a', 'b'])

    # Tailwind as most AIs write it (version 3)
    r = web({'index.html': '<!doctype html><html class="dark"><head><script src="https://cdn.tailwindcss.com"></script><script>tailwind.config = { darkMode: "class", theme: { extend: { colors: { brand: { DEFAULT: "#010203", 500: "#040506" } }, fontFamily: { sans: ["Inter", "sans-serif"] }, keyframes: { up: { "0%": { opacity: 0 }, "100%": { opacity: 1, marginTop: "1px" } } }, animation: { up: "up 1s" } } } }</script></head><body><i id="a" class="bg-brand text-brand-500 dark:p-2 flex-shrink-0 border animate-up font-sans"></i><b id="c" class="fixed inset-0 bg-black bg-opacity-50"></b><u id="d" class="flex-grow bg-gradient-to-r from-red-500 to-blue-500"></u></body></html>'},
            "((c, d) => [c.backgroundColor, c.color, c.paddingLeft, c.flexShrink, c.borderColor, c.animationName, c.fontFamily, getComputedStyle(document.querySelector('#c')).backgroundColor, d.flexGrow, d.backgroundImage.slice(0, 15)])(getComputedStyle(document.querySelector('#a')), getComputedStyle(document.querySelector('#d')))")
    fine(r, 'Tailwind with a version 3 config', lambda s: s[0] == 'rgb(1, 2, 3)' and s[1] == 'rgb(4, 5, 6)' and s[2] == '8px' and s[3] == '0' and 'oklch(0.9' in s[4] and s[5] == 'up' and 'Inter' in s[6] and '0.5' in s[7] and s[8] == '1' and s[9] == 'linear-gradient')
    r = web({'App.jsx': 'import "./index.css";\nexport default () => <p className="btn">x</p>;', 'index.css': '@tailwind base;\n@tailwind components;\n@tailwind utilities;\n@layer components { .btn { @apply px-4 text-red-500; } }', 'tailwind.config.js': 'module.exports = {}', 'vite.config.js': "import x from 'vite'"}, "getComputedStyle(document.querySelector('.btn')).paddingLeft")
    fine(r, 'a style file made for Tailwind, and settings of build tools stay out', lambda s: s == '16px')

    # the others
    r = web({'index.html': '<script src="https://cdn.jsdelivr.net/npm/chart.js"></script><script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.8.5/d3.min.js"></script><script src="https://code.jquery.com/jquery-3.7.1.min.js"></script><script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.21/lodash.min.js"></script><script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.2/dist/confetti.browser.min.js"></script><script src="https://unpkg.com/lucide@latest"></script><link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-x"><script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script><i data-lucide="heart"></i><div style="width:200px"><canvas id="c"></canvas></div><button class="btn btn-primary">b</button><script src="a.js"></script>',
             'a.js': "lucide.createIcons();\nconst c = new Chart(document.getElementById('c'), { type: 'bar', data: { labels: ['a'], datasets: [{ data: [3] }] } });\nd3.csv('d.csv', d3.autoType).then((rows) => console.log(JSON.stringify(rows)));\nconsole.log(_.chunk([1, 2, 3], 2).length, $('button').text(), typeof bootstrap.Modal, c.data.datasets.length);\nconfetti();", 'd.csv': 'x,name\n1,A\n2,'},
            "[!!document.querySelector('svg.lucide'), getComputedStyle(document.querySelector('.btn')).backgroundColor]")
    fine(r, 'Chart.js, D3, jQuery, lodash, confetti, Lucide and Bootstrap from a CDN', lambda s: s == [True, 'rgb(13, 110, 253)'])
    ok(any('"x":1,"name":"A"' in l for l in r['logs']) and '2 b function 1' in r['logs'], 'and they do their work')
    r = web({'index.html': '<script type="importmap">{"imports":{"three":"https://unpkg.com/three@0.160.0/build/three.module.js","three/addons/":"https://unpkg.com/three@0.160.0/examples/jsm/"}}</script><script type="module">\nimport * as THREE from "three";\nimport { OrbitControls } from "three/addons/controls/OrbitControls.js";\nimport _, { debounce } from "https://esm.sh/lodash@4";\nimport confetti from "canvas-confetti";\nconst s = new THREE.Scene(); s.add(new THREE.Mesh(new THREE.BoxGeometry(), new THREE.MeshBasicMaterial()));\nconsole.log(s.children.length, typeof OrbitControls, typeof debounce, _.last([1, 2]), typeof confetti);\n</script>'})
    fine(r, 'three.js and others as modules')
    ok(r['logs'] == ['1 function function 2 function'], 'and their names arrive')
    r = web({'App.jsx': "import { BarChart, Bar, XAxis, ResponsiveContainer } from 'recharts';\nimport { motion, AnimatePresence } from 'framer-motion';\nimport Chart from 'chart.js/auto';\nimport { Chart as C, registerables } from 'chart.js';\nC.register(...registerables);\nexport default function App() { return <div style={{ width: 300, height: 200 }}><AnimatePresence><motion.p initial={{ opacity: 0 }} animate={{ opacity: 1 }}>moved</motion.p></AnimatePresence><ResponsiveContainer width=\"100%\" height={150}><BarChart data={[{ n: 'a', v: 2 }]}><XAxis dataKey=\"n\" /><Bar dataKey=\"v\" /></BarChart></ResponsiveContainer></div>; }"},
            "[document.querySelectorAll('.recharts-bar-rectangle').length, getComputedStyle(document.querySelector('p')).opacity]", "document.querySelector('p') && getComputedStyle(document.querySelector('p')).opacity === '1'")
    fine(r, 'Recharts and Framer Motion', lambda s: s == [1, '1'])

    # what goes wrong is said, with the right line
    r = web({'App.jsx': 'export default function App() {\n  const x = undefined;\n  return <p>{x.y}</p>;\n}'})
    ok(any('(App.jsx line 3)' in e for e in r['errors']), 'an error in JSX has its own line')
    r = web({'App.jsx': 'export default function App() {\n  return (\n    <div>\n      <b>\n    </div>\n  );\n}'})
    ok(any(e.startswith('SyntaxError') and '(App.jsx line' in e for e in r['errors']), 'so has a mistake in the JSX itself')
    r = web({'App.jsx': "import { Nope } from 'lucide-react';\nimport create from 'zustand';\nexport default () => <Nope />;"})
    ok(any("App.jsx wants Nope from lucide-react" in e for e in r['errors']) and any('#130' in e and 'a component is undefined' in e for e in r['errors']) and any('imports zustand, which PocketCode does not have' in n for n in r['notes']), 'names and libraries that do not exist are named')
    r = web({'index.html': '<script src="https://cdn.jsdelivr.net/npm/vue@3"></script><script src="https://unpkg.com/three@0.128.0/examples/js/loaders/GLTFLoader.js"></script>'})
    ok(len([n for n in r['notes'] if 'does not have' in n]) == 2, 'also for script tags')
    r = web({'index.html': '<div id="root"></div>', 'script.js': "const App = () => <b>js</b>;\nReactDOM.createRoot(document.getElementById('root')).render(<App />);"})
    fine(r, 'JSX in a .js file', lambda s: s == 'js')
    r = web({'App.jsx': 'export default function App() {\n  while (true) {}\n}'}, None, pause=6000)
    ok(r['loops'] and 'App.jsx' in r['loops'][0] and 'line 2' in r['loops'][0], 'an endless loop in JSX is stopped')
    # through the app itself: paste an answer, run it, save it as one page
    page.evaluate("openProject(PC.store.fresh('My project'))")
    items = page.evaluate("(r) => PC.readReply(r, project.files, 'index.html').items.map((i) => i.name)", 'Here:\n\n```jsx\n' + app + '```\n\n**src/Card.tsx**\n```tsx\nexport const a: number = 1;\n```\n')
    ok(items == ['App.jsx', 'src/Card.tsx'], 'an answer with JSX and TypeScript files is read')
    page.evaluate("(text) => openProject(PC.store.fresh('Hearts', [{ name: 'App.jsx', text }]))", app)
    ok(page.locator('.hl .tag').count() > 4 and page.locator('.hl .key').count() > 4, 'JSX is coloured')
    page.click('#run')
    expect(page.frame_locator('#preview iframe').locator('h1')).to_have_text("Don't panic", timeout=9000)
    expect(page.locator('#status')).to_contain_text('NO ERRORS')
    shot('react')
    saved = page.evaluate("PC.linkAll(project.files, undefined).then((b) => b.doc)")
    away = ctx.new_page()
    away.set_content(saved)
    away.wait_for_timeout(600)
    ok(away.locator('h1').inner_text() == "Don't panic" and '__pcg' not in saved, 'a saved page brings its libraries along')
    away.close()
    ok(page.evaluate("PC.packet(project.files, null, '').includes('Chart.js')"), 'the request tells the AI which libraries work')
    page.evaluate("caches.delete('pocketcode:libs-1')")
    page.reload() # forgets what is in memory
    ctx.route('**/vendor/libs/three.js', lambda r: r.abort())
    r = web({'a.js': "import * as T from 'three'; console.log(1)"})
    ok(any('could not be loaded' in e for e in r['errors']), 'no internet the first time: it says so')
    ok(not errors, 'no errors in the app itself')
    browser.close()
print('ALL OK')
