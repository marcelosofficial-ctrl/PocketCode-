"""The windows of the app in WebKit, the engine of Safari: is everything in them really visible?
Chromium hides nothing of what this found (v5.2: a text box of height 0 on iPhones).
Needs: apt install webkit2gtk-driver xvfb. Run: python3 docs/test_webkit.py [folder for screenshots]"""
import base64, functools, http.server, json, os, subprocess, sys, threading, time, urllib.request
from pathlib import Path


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(Path(__file__).parent)))
threading.Thread(target=server.serve_forever, daemon=True).start()
env = dict(os.environ, DISPLAY=':78', WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1', WEBKIT_DISABLE_COMPOSITING_MODE='1', LIBGL_ALWAYS_SOFTWARE='1')
programs = [subprocess.Popen(['Xvfb', ':78', '-screen', '0', '1400x1000x24'], stderr=subprocess.DEVNULL)]
time.sleep(1)
programs.append(subprocess.Popen(['WebKitWebDriver', '--port=4456'], env=env, stderr=subprocess.DEVNULL))
time.sleep(1)


def call(method, path, body=None):
    q = urllib.request.Request('http://127.0.0.1:4456' + path, method=method, data=None if body is None else json.dumps(body).encode())
    return json.load(urllib.request.build_opener(urllib.request.ProxyHandler({})).open(q, timeout=50))['value']


failed = []
try:
    browser = '/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser'
    s = '/session/' + call('POST', '/session', {'capabilities': {'alwaysMatch': {'webkitgtk:browserOptions': {'binary': browser, 'args': ['--automation']}}}})['sessionId']
    js = lambda code: call('POST', s + '/execute/sync', {'script': code, 'args': []})
    call('POST', s + '/window/rect', {'width': 390, 'height': 900})
    call('POST', s + '/url', {'url': f'http://127.0.0.1:{server.server_port}/'})
    time.sleep(1)
    # what a finger could not reach: too small, or something else lies over its middle
    HIDDEN = """const d = document.querySelector('dialog[open]'); if (!d) return ['no window'];
      return [...d.querySelectorAll('textarea, input:not(.tick), button, a, h2, ol')].filter((e) => e.checkVisibility() && !e.closest('details:not([open])')).filter((e) => {
        e.scrollIntoView({ block: 'nearest' }); const r = e.getBoundingClientRect(); const at = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2);
        return r.height < 12 || !at || !(e.contains(at) || at.contains(e) && at !== d && !at.classList.contains('body')); }).map((e) => e.id || e.tagName + ' ' + e.textContent.slice(0, 20));"""
    OPEN = {'request': "$('ask-ai').click()", 'sent': 'sent()', 'paste': "$('paste-open').click(); $('paste-text').value = 'a.js\\n```js\\nx = 1\\n```'; readPasted()", 'menu': "$('more').click()",
            'projects': "$('project').click()", 'history': "$('m-history').click()", 'find': "$('m-find').click()", 'ask': "$('add').click()"}
    for keyboard in (False, True):
        for name, code in OPEN.items():
            js("document.querySelectorAll('dialog[open]').forEach((d) => d.close()); const root = document.documentElement;"
               + ("root.classList.add('keyboard'); root.style.setProperty('--height', '390px');" if keyboard else '') + code)
            time.sleep(.4)
            hidden = js(HIDDEN)
            if len(sys.argv) > 1:
                Path(sys.argv[1], f'webkit-{name}{"-keyboard" if keyboard else ""}.png').write_bytes(base64.b64decode(call('GET', s + '/screenshot')))
            print('FAIL' if hidden else 'ok  ', name, 'with the keyboard up' if keyboard else '', hidden or '')
            failed += hidden
    # a question, and a page that reloads itself: Safari reports errors and messages its own way
    page = '<p id="o"></p><button id="q">Q</button><button id="r">R</button><script>const o = document.getElementById("o"); o.textContent = "n" + localStorage.getItem("n"); document.getElementById("q").onclick = () => { if (confirm("Sure?")) localStorage.n = 5; }; document.getElementById("r").onclick = () => { localStorage.n = 6; location.reload(); };</script>'
    js("document.querySelectorAll('dialog[open]').forEach((d) => d.close()); document.documentElement.classList.remove('keyboard'); openProject(PC.store.fresh('t', [{ name: 'index.html', text: " + json.dumps(page) + " }])); $('run').click();")
    time.sleep(1.5)

    def inner(code):
        call('POST', s + '/frame', {'id': call('POST', s + '/element', {'using': 'css selector', 'value': '#preview iframe'})})
        out = js(code)
        call('POST', s + '/frame', {'id': None})
        time.sleep(.8)
        return out

    inner("setTimeout(() => document.getElementById('q').click())")
    inner("setTimeout(() => [...document.documentElement.lastElementChild.shadowRoot.querySelectorAll('button')].at(-1).click())")
    got = js("return PC.store.saved(project.id) + JSON.stringify(current.errors)")
    inner("setTimeout(() => document.getElementById('r').click())")
    got += inner("return document.getElementById('o').textContent")
    good = got == '{"n":"5"}[]n6'
    print('ok  ' if good else 'FAIL', 'a question and a reload', '' if good else got)
    failed += [] if good else [got]
    # an export, and coming back to the app
    page = '<h1 id="o">app</h1><button id="q">Q</button><script>document.getElementById("q").onclick = () => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["x"])); a.download = "x.csv"; a.click(); };</script>'
    js("project.asked = false; openProject(PC.store.fresh('e', [{ name: 'index.html', text: " + json.dumps(page) + " }])); $('run').click();")
    time.sleep(2.6)
    inner("setTimeout(() => document.getElementById('q').click())")
    got = str(js("return $('give').open && $('give-name').textContent + gift.size"))
    call('POST', s + '/refresh', {})
    time.sleep(2)
    got += ' ' + inner("return document.getElementById('o').textContent") + js("return document.body.className")
    good = got.startswith('x.csv, 1 bytes1 app') and 'full' in got
    print('ok  ' if good else 'FAIL', 'an export, and coming back to the app', '' if good else got)
    failed += [] if good else [got]
    # a Copy button in an app, with a real tap
    page = '<button id="k">Copy</button><p id="o">-</p><script>document.getElementById("k").onclick = () => navigator.clipboard.writeText("hi").then(() => { o.textContent = "done"; }, (e) => { o.textContent = e.name; });</script>'
    js("project.asked = false; openProject(PC.store.fresh('c', [{ name: 'index.html', text: " + json.dumps(page) + " }])); $('run').click();")
    time.sleep(1.5)
    call('POST', s + '/frame', {'id': call('POST', s + '/element', {'using': 'css selector', 'value': '#preview iframe'})})
    key = call('POST', s + '/element', {'using': 'css selector', 'value': '#k'})
    call('POST', s + '/element/' + list(key.values())[0] + '/click', {})
    time.sleep(.5)
    got = js("return document.getElementById('o').textContent")
    call('POST', s + '/frame', {'id': None})
    print('ok  ' if got == 'done' else 'FAIL', 'a Copy button in an app', '' if got == 'done' else got)
    failed += [] if got == 'done' else [got]
    call('DELETE', s)
finally:
    for p in reversed(programs):
        p.terminate()
print('FAILED' if failed else 'ALL OK')
sys.exit(bool(failed))
