"""End-to-end check of PocketCode at 360px. Run: python3 docs/test_v1.py
Needs: pip install playwright && playwright install chromium. No network needed."""
import functools, http.server, shutil, sys, tempfile, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

site = Path(tempfile.mkdtemp()) / 'site'
shutil.copytree(Path(__file__).parent, site)  # a copy, so the version-bump check can edit it


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(port=0):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(Quiet, directory=str(site)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def ok(cond, name):
    print('ok  ' if cond else 'FAIL', name)
    if not cond:
        sys.exit(1)


server = serve()
port = server.server_port
base = f'http://127.0.0.1:{port}/'
with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={'width': 360, 'height': 740})
    outside = []

    def guard_net(route):
        if route.request.url.startswith(base):
            route.continue_()
        else:
            outside.append(route.request.url)
            route.abort()

    ctx.route('**/*', guard_net)
    selftest = browser.new_context(viewport={'width': 360, 'height': 740})  # slow, so it runs beside the rest; read at the end
    selftest.route('**/*', guard_net)
    probes = selftest.new_page()
    probes.goto(base + 'tests.html')
    page = ctx.new_page()
    page_errors = []  # the app's own errors only; pasted code in the frames is meant to fail
    page.expose_function('appError', lambda m: page_errors.append(m))
    page.add_init_script("if (window === top) for (const t of ['error', 'unhandledrejection']) addEventListener(t, e => appError(String(e.message || e.reason)))")
    page.goto(base)
    NAMES = {'html': 'index.html', 'css': 'style.css', 'js': 'script.js'}
    pane = lambda box: f'[data-file="{NAMES[box]}"]'
    area = lambda box: pane(box) + ' textarea'
    tab = lambda box: page.locator('#tabs button', has_text=NAMES[box])
    status, output = page.locator('#status'), page.locator('#output')

    def put(box, value):
        tab(box).click()
        page.fill(area(box), value)

    def run(js='', html='', css='', want=None):
        put('html', html)
        put('css', css)
        put('js', js)
        page.click('#run')
        if want:
            expect(status).to_have_text(want, timeout=8000)

    def report():
        page.click('#copy')
        expect(page.locator('#report')).to_be_visible()
        return page.input_value('#report')

    def no_sideways():
        return page.evaluate('document.documentElement.scrollWidth <= 360')

    ok(no_sideways(), '360px: no sideways scroll (empty)')
    expect(page.locator('#empty')).to_be_visible()
    page.click('#example')
    expect(page.locator('#empty')).to_be_hidden()
    page.click('#run')
    expect(status).to_have_text('NO ERRORS OBSERVED', timeout=8000)
    page.frame_locator('#preview iframe').locator('#tap').click()
    expect(output).to_contain_text('tapped 1')
    ok(True, 'example loads and runs clean')
    page.click('#close')
    expect(page.locator('#sheet')).to_be_hidden()
    ok(page.locator('#preview iframe').count() == 1, 'closing the output keeps the run alive')

    def painted(box):
        return page.evaluate(f"document.querySelector('{pane(box)} .hl').textContent === document.querySelector('{area(box)}').value + '\\n '")

    for box, code, want in [('js', 'const a = `x ${f(1)}` // c\nlet s = "open', {'key', 'str', 'fn', 'num', 'com'}),
                            ('css', '/* c */\na:hover { color: #fff; margin: 2px }', {'com', 'tag', 'prop', 'num'}),
                            ('html', "<!-- c -->\n<p class=\"a\">it's < 2</p>", {'com', 'tag', 'prop', 'str'})]:
        put(box, code)
        got = set(page.eval_on_selector_all(pane(box) + ' .hl span', 'e => e.map(x => x.className)'))
        ok(want <= got and painted(box), f'highlight {box}: text matches, colours {sorted(got)}')
    put('js', '1\n2\n3')
    ok(page.inner_text(pane('js') + ' .gutter').split() == ['1', '2', '3'], 'line numbers')

    put('js', 'ab')
    page.locator('#keys button[aria-label="("]').click()
    ok(page.input_value(area('js')) == 'ab()', 'a symbol key pairs brackets')
    page.locator('#keys button[aria-label="Move left"]').click()
    page.locator('#keys button[aria-label="Tab"]').click()
    ok(page.input_value(area('js')) == 'ab  ()' and page.evaluate('document.activeElement.ariaLabel') == 'script.js' and painted('js'),
       'symbol keys insert at the cursor and keep focus')
    page.keyboard.press('Control+z')
    ok(page.input_value(area('js')) == 'ab()', 'undo covers a key insert')

    def typed(box, keys, start=''):
        put(box, start)
        page.press(area(box), 'Control+End')
        for key in keys:
            if key == '\n':
                page.keyboard.press('Enter')
            else:
                page.keyboard.type(key)
        return page.input_value(area(box))

    ok(typed('js', 'f(a["b"])') == 'f(a["b"])', 'typed closers step over the paired ones')
    ok(typed('js', "it's") == "it's" and typed('js', "'") == "''" and typed('css', '`') == '`', 'no pair after a word, or backtick outside JS')
    ok(typed('js', '(', 'x') == 'x()', 'bracket pairs at the end of a line')
    put('js', '((x)')
    page.locator(area('js')).evaluate('a => a.setSelectionRange(3, 3)')
    page.keyboard.type(')')
    ok(page.input_value(area('js')) == '((x))', 'a missing closer can still be typed')
    ok(typed('js', ['if (a) {', '\n', 'b()']) == 'if (a) {\n  b()\n}' and painted('js'), 'Enter inside {} opens an indented line')
    ok(typed('js', ['\n', 'y'], '    x') == '    x\n    y', 'Enter keeps the indent')
    page.keyboard.press('Control+z')  # Chromium groups the new line with the letter typed after it
    ok(page.input_value(area('js')) == '    x', 'undo covers auto-indent')
    typed('js', '(')
    page.keyboard.press('Control+z')
    ok(page.input_value(area('js')) == '', 'undo removes a typed pair in one step')

    put('js', 'x' * 200)
    page.locator(area('js')).press('End')
    page.keyboard.type('yz')
    ok(page.eval_on_selector(pane('js'), 'e => e.scrollLeft') > 0 and no_sideways(), 'long line scrolls inside the editor')

    page.set_viewport_size({'width': 360, 'height': 400})  # roughly what is left above a phone keyboard
    page.wait_for_timeout(300)  # the app resizes on a visualViewport event
    page.focus(area('js'))
    keys, run_box = page.locator('#keys').bounding_box(), page.locator('#run').bounding_box()
    ok(keys['y'] + keys['height'] <= run_box['y'] and run_box['y'] + run_box['height'] <= 400, 'short screen: keys and Run stay in view')
    page.set_viewport_size({'width': 360, 'height': 740})
    first_key = lambda: page.locator('#keys button').nth(3).inner_text()
    put('css', '')
    css_first = first_key()
    put('js', '')
    ok((css_first, first_key()) == ('{', '('), 'symbol row is ordered for the open file')

    page.on('dialog', lambda d: d.accept())
    put('js', 'gone')
    page.click('#more')
    page.click('#m-clear')
    ok(page.input_value(area('js')) == '', 'menu: clear a file')
    run("b.onclick = () => h.textContent = 'changed'", '<h1 id="h">before</h1><button id="b">go</button>',
        'h1 { color: rgb(255, 0, 0) }', 'NO ERRORS OBSERVED')
    frame = page.frame_locator('#preview iframe')
    frame.locator('#b').click()
    expect(frame.locator('#h')).to_have_text('changed')
    ok(frame.locator('#h').evaluate('e => getComputedStyle(e).color') == 'rgb(255, 0, 0)', 'run: button works, CSS applies')
    ok(page.get_attribute('#preview iframe', 'sandbox') == 'allow-scripts allow-forms', 'sandbox flags')
    page.click('#stop')
    ok(page.locator('#preview iframe').count() == 0, 'stop removes the frame')

    run("addEventListener('hashchange', () => console.log('hash ' + location.hash)); console.log('ready')", '<a id="a" href="#two">go</a><p id="two">2</p>', want='NO ERRORS OBSERVED')
    expect(output).to_contain_text('ready')  # the status may still be the last run's, and a tap before the script counts for nothing
    page.frame_locator('#preview iframe').locator('#a').click()
    expect(output).to_contain_text('hash #two')
    ok(page.frame_locator('#preview iframe').locator('#two').count() == 1 and 'blocked' not in output.inner_text(), '#link stays in the preview')

    run('console.log(1); alert(2); localStorage.a=1; nope()', want='FAIL')
    expect(output).to_contain_text('nope is not defined (script.js line 1)')
    expect(output).to_contain_text('alert: 2')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=base.rstrip('/'))
    text = report()
    expect(page.locator('#copied')).to_have_text('Report copied.')
    ok(page.evaluate('navigator.clipboard.readText()').replace('\r', '') == text, 'report reaches the clipboard')
    ok('Verdict: FAIL' in text and '- 1' in text and 'nope()' not in text, 'console/errors captured; FAIL report without code')
    page.check('#include')
    ok('nope()' in report(), 'include my code')
    page.uncheck('#include')

    def line_at():
        return page.evaluate("(() => { const a = document.activeElement; return [a.ariaLabel, a.value.slice(0, a.selectionStart).split('\\n').length] })()")

    run('\n' * 40 + '  nope()' + '\n' * 40, want='FAIL')
    page.locator('#output button').click()
    expect(page.locator('#sheet')).to_be_hidden()
    ok(line_at() == ['script.js', 41] and page.eval_on_selector(area('js'), 'a => a.value.slice(a.selectionStart, a.selectionStart + 6)') == 'nope()', 'tap an error: jumps to its line')
    top = page.eval_on_selector(pane('js'), 'e => e.scrollTop')
    ok(900 < top < 1000, f'tap an error: line scrolled into view ({top})')
    run(html='<p>a</p>\n<button onclick="for(;;){}">freeze</button>', want='NO ERRORS OBSERVED')
    page.frame_locator('#preview iframe').locator('button').click()
    expect(status).to_have_text('INCOMPLETE', timeout=8000)
    page.locator('#output button').click()
    ok(line_at() == ['index.html', 2], 'tapped inline loop is stopped; tap jumps to the HTML line')

    for name, js in [('while(true){}', 'while(true){}'), ('braceless for(;;);', 'for(;;);'), ('nested', 'for(;;){ for(;;){} }')]:
        started = time.time()
        run(js, want='INCOMPLETE')
        expect(output).to_contain_text('loop stopped, line 1')
        ok(page.evaluate('1+1') == 2 and time.time() - started < 7, f'loop guard: {name}')
    ok('Verdict: INCOMPLETE' in report(), 'INCOMPLETE report')
    run('console.log("x".repeat(5000)); for (let i=0;i<500;i++) console.log("a very long line " + "y".repeat(100))',
        want='NO ERRORS OBSERVED (output truncated)')
    text = report()
    ok('Verdict: NO ERRORS OBSERVED' in text and 'Truncated: yes' in text, 'clean + truncated report')
    ok(no_sideways(), '360px: no sideways scroll (full output and report)')

    put('js', 'console.log("draft kept")')
    page.reload()
    ok(page.input_value(area('js')) == 'console.log("draft kept")' and page.locator('#preview iframe').count() == 0,
       'reload restores draft, does not run')

    moving = "document.getAnimations().filter(a => a.playState === 'running').length"
    page.click('#more')
    page.keyboard.press('Escape')
    ok(page.evaluate('document.activeElement.id') == 'more', 'menu closes and focus returns to its button')
    tab('css').click()
    page.click(area('css'))
    page.keyboard.type('a{}')
    page.wait_for_timeout(400)
    ok(page.evaluate(moving) == 0 and page.input_value(area('css')).endswith('a{}'), 'nothing moves while typing')
    page.click('#show')
    page.click('#show')
    page.click('#show')
    expect(page.locator('#sheet')).to_be_visible()  # quick toggles land in the last state
    page.click('#show')
    page.emulate_media(reduced_motion='reduce')
    page.click('#run')
    ok(page.evaluate(moving) == 0, 'reduced motion: nothing animates')
    page.emulate_media(reduced_motion='no-preference')
    page.click('#close')

    def drag(dy, hold):
        page.wait_for_timeout(450)  # let a close that is still animating finish
        page.click('#show') if page.locator('#sheet').is_hidden() else None
        page.wait_for_timeout(450)
        b = page.locator('#status').bounding_box()
        x, y = b['x'] + 20, b['y'] + b['height'] / 2
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x, y + dy, steps=6)
        page.wait_for_timeout(hold)
        page.mouse.up()
        page.wait_for_timeout(450)
        return page.locator('#sheet').is_visible()

    ok(drag(60, 200), 'drag: a short slow pull springs back')
    ok(page.eval_on_selector('#sheet', 'e => e.style.transform') == '', 'drag: nothing is left behind')
    ok(drag(-80, 200), 'drag: pulling up only resists')
    ok(not drag(400, 200), 'drag: a long pull closes the output')
    # a flick is measured in time, and a busy computer can deliver it late: three tries
    ok(any(not drag(60, 0) for _ in range(3)), 'drag: a quick flick closes the output')

    page.set_viewport_size({'width': 1280, 'height': 800})  # wide: side by side, editor stays usable after Run
    run('console.log("wide")', want='NO ERRORS OBSERVED')
    ok(page.locator('#editor').evaluate('e => !e.inert') and page.locator('#sheet').bounding_box()['x'] > 600, 'wide: output beside an editable editor')
    copy_y = lambda: page.locator('#copy').bounding_box()['y']
    before = copy_y()
    page.focus(area('js'))
    ok(page.locator('#keys').is_visible() and copy_y() == before, 'wide: symbol row does not move Copy report')
    page.set_viewport_size({'width': 360, 'height': 740})
    expect(page.locator('#sheet')).to_be_hidden()  # narrow again: output closes

    expect(probes.locator('#summary')).not_to_have_text('Running...', timeout=90000)
    print(probes.locator('#output').inner_text())
    ok(probes.locator('#summary').get_attribute('data-failed') == '0', 'self-test: ' + probes.locator('#summary').inner_text())
    ok(not outside, f'nothing left the machine {outside}')
    ok(not page_errors, f'no errors in the app itself {page_errors}')

    page.goto(base)
    page.evaluate('navigator.serviceWorker.ready')
    page.wait_for_function('navigator.serviceWorker.controller !== null')
    server.shutdown()
    server.server_close()
    ctx.set_offline(True)
    page.reload()
    run('console.log("offline run")', want='NO ERRORS OBSERVED')
    expect(output).to_contain_text('offline run')
    ok(True, 'offline reload (server stopped) opens and runs')

    ctx.set_offline(False)
    server = serve(port)
    for name, old, new in [('sw.js', 'pocketcode:v5.2', 'pocketcode:v5.2-test'), ('index.html', 'Code</h1>', 'Code bumped</h1>')]:
        f = site / name
        ok(old in f.read_text(), f'{name} has {old} (update this test when VERSION changes)')
        f.write_text(f.read_text().replace(old, new))
    page.reload()
    for _ in range(100):  # the new worker installs in the background, then drops the old cache
        if page.evaluate('caches.keys()') == ['pocketcode:v5.2-test']:
            break
        page.wait_for_timeout(100)
    page.reload()
    expect(page.locator('h1')).to_have_text('Pocket/Code bumped')
    ok(True, 'version bump updates the cached app')
    browser.close()
server.shutdown()
print('ALL OK')
