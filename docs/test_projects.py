"""Projects, files and zips at phone size. Run: python3 docs/test_projects.py (needs what test_v1.py needs)."""
import functools, http.server, io, json, sys, threading, zipfile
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


def zipped(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
    return buf.getvalue()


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
    stored = lambda: page.evaluate("PC.store.list().map((p) => [p.name, p.files.map((f) => f.name)])")

    def answer(text):
        page.fill('#ask-text', text)
        page.click('#ask-ok')
        page.wait_for_timeout(50)  # the app goes on after the dialog's close event

    def projects(button):
        page.click('#project')
        page.click(button)

    # a v3.4 draft moves in, and is left where it was
    page.goto(base + 'icon.svg')
    page.evaluate("localStorage.setItem('pocketcode:draft', JSON.stringify({ html: '<p>old</p>', css: '', js: 'console.log(\"old draft\")' }))")
    page.goto(base)
    ok(tabs() == ['index.html', 'style.css', 'script.js'] and area('script.js').input_value() == 'console.log("old draft")', 'old draft becomes the first project')
    page.click('#run')
    expect(page.locator('#output')).to_contain_text('old draft')
    ok(page.evaluate("localStorage.getItem('pocketcode:draft')").count('old') == 2, 'old draft is kept')
    page.click('#close')

    # files
    page.click('#add')
    answer('nope.exe')
    expect(page.locator('#ask-error')).to_contain_text('Endings')
    answer('Style.css')
    expect(page.locator('#ask-error')).to_contain_text('already has')
    shot('ask')
    answer('js/util.js')
    expect(area('js/util.js')).to_be_focused()
    ok(tabs()[-1] == 'js/util.js', 'new file opens ready to type')
    page.keyboard.type('const hi = 1')
    ok(page.evaluate('document.documentElement.scrollWidth <= 360'), '360px: four tabs, no sideways scroll')
    tab('script.js').click()
    page.wait_for_timeout(250)
    area('script.js').focus()
    page.keyboard.press('Control+End')
    page.keyboard.type(';hi')
    page.keyboard.press('Control+z')
    ok('old draft' in area('script.js').input_value(), 'a file keeps its undo history when others are added')
    tab('js/util.js').click()
    page.click('#more')
    shot('menu')
    page.click('#m-rename')
    answer('util.js')
    page.reload()
    ok(tabs()[-1] == 'util.js' and tab('util.js').get_attribute('aria-selected') == 'true' and area('util.js').input_value() == 'const hi = 1', 'rename and open file survive a reload')
    page.click('#more')
    page.click('#m-delete')
    page.reload()
    ok('util.js' not in tabs(), 'delete a file')

    page.click('#add')
    answer('components/navigation/really-long-sidebar-menu.css')
    ok(tabs()[-1] == '\u2026long-sidebar-menu.css' and page.locator('#tabs button').last.get_attribute('aria-label') == 'components/navigation/really-long-sidebar-menu.css', 'a long path shows its end')
    page.click('#more')
    page.click('#m-delete')

    # undo
    tab('script.js').click()
    was = area('script.js').input_value()
    page.click('#more')
    page.click('#m-clear')
    ok(area('script.js').input_value() == '' and page.locator('#undo').is_visible(), 'clear a file, no question asked')
    shot('undo')
    page.click('#undo')
    ok(area('script.js').input_value() == was and page.locator('#undo').is_hidden(), 'Undo brings the code back')
    page.click('#more')
    page.click('#m-delete')
    page.click('#undo')
    page.reload()
    ok(area('script.js').input_value() == was and tabs() == ['index.html', 'style.css', 'script.js'], 'Undo brings a deleted file back, for good')
    page.click('#more')
    page.click('#m-clear')
    area('script.js').fill('new')
    ok(page.locator('#undo').is_hidden(), 'typing ends the Undo, so it cannot drop new code')
    page.click('#more')
    page.click('#m-clear')
    page.evaluate("openProject(PC.store.fresh('other', [{ name: 'index.html', text: 'other' }]))")
    ok(page.locator('#undo').is_hidden(), 'opening another project ends the Undo, so it cannot land in the wrong one')
    page.evaluate("openProject(PC.store.load(PC.store.list().find((p) => p.name !== 'other').id))")
    page.click('#more')
    page.click('#m-clear')
    page.evaluate("dispatchEvent(new StorageEvent('storage', { key: PC.store.key(project.id), newValue: 'x' }))")
    ok(page.locator('#undo').is_hidden(), 'changes from another tab end the Undo')
    area('script.js').fill(was)

    # projects
    projects('#p-new')
    answer('Second')
    ok(tabs() == ['index.html', 'style.css', 'script.js'] and page.locator('#project').inner_text() == 'Second' and page.locator('#empty').is_visible(), 'new project starts empty')
    page.click('#example')
    ok(stored()[0][0] == 'Second' and 'taps' in area('script.js').input_value(), 'the example fills an empty project')
    page.click('#more')
    page.click('#m-example')
    ok([n for n, _ in stored()] == ['Pocket counter', 'Second', 'My project'], 'over existing code the example becomes its own project')
    page.click('#project')
    shot('projects')
    page.locator('#project-list button', has_text='My project').click()
    ok('old draft' in area('script.js').input_value(), 'switch project')
    projects('#p-rename')
    answer('My old project with quite a long name')
    ok(page.evaluate('document.documentElement.scrollWidth <= 360') and page.locator('#more').bounding_box()['x'] + 44 <= 360, 'a long project name fits')
    shot('longname')

    # zip in
    page.set_input_files('#pick', {'name': 'site.zip', 'mimeType': 'application/zip', 'buffer': zipped({
        'site-main/index.html': '<link rel="stylesheet" href="css/a.css"><h1>zip</h1><script src="js/a.js" defer></script>',
        'site-main/css/a.css': 'h1 { color: rgb(1, 2, 3) }',
        'site-main/js/a.js': "\r\nconsole.log('from zip');\r\nboom()",
        'site-main/logo.png': b'\x89PNG\x00\xff', 'site-main/bad.txt': b'\xff\xfe\xfa',
        'site-main/.git/config': 'x', '__MACOSX/site-main/._a.js': 'x', 'site-main/../evil.js': 'x', 'site-main/node_modules/x/i.js': 'x',
        'site-main/huge.txt': 'a' * 1500000})})
    expect(page.locator('#notice')).to_contain_text('Opened 3 files')
    notice = page.locator('#notice').inner_text()
    ok(sorted(tabs()) == ['css/a.css', 'index.html', 'js/a.js'] and all(n in notice for n in ('logo.png', 'huge.txt', 'bad.txt')), 'zip: folder removed, text kept, the rest named')
    ok(page.locator('#project').inner_text() == 'site' and len(stored()) == 4, 'zip opens as a new project')
    shot('zip')
    page.click('#run')
    expect(page.locator('#output')).to_contain_text('from zip')
    expect(page.locator('#output')).to_contain_text('boom is not defined (js/a.js line 3)')
    ok(page.frame_locator('#preview iframe').locator('h1').evaluate('e => getComputedStyle(e).color') == 'rgb(1, 2, 3)', 'zip project runs with its linked files')
    page.locator('#output button').click()
    ok(tab('js/a.js').get_attribute('aria-selected') == 'true', 'tap an error: opens the right file')
    page.set_input_files('#pick', {'name': 'x.zip', 'mimeType': 'application/zip', 'buffer': b'not a zip'})
    expect(page.locator('#notice')).to_contain_text('Could not open x.zip')
    ok(len(stored()) == 4, 'a broken zip changes nothing')

    page.set_input_files('#pick', {'name': 'bomb.zip', 'mimeType': 'application/zip', 'buffer': zipped({**{f'w\\f{i}.txt': 'a' * 90000 for i in range(400)}})})
    expect(page.locator('#notice')).to_contain_text('Opened 11 files')
    ok('and 384 more' in page.locator('#notice').inner_text() and tabs()[0] == 'f0.txt', 'a zip that unpacks huge stops at the limit; Windows paths work')
    projects('#p-delete')
    page.click('#project')
    page.locator('#project-list button', has_text='site').click()

    # loose files join the open project
    page.set_input_files('#pick', [{'name': 'data.json', 'mimeType': 'application/json', 'buffer': b'{"a": 1}'}, {'name': 'pic.jpg', 'mimeType': 'image/jpeg', 'buffer': b'\xff\xd8'}])
    expect(page.locator('#notice')).to_contain_text('Added 1 file')
    ok('data.json' in tabs() and 'pic.jpg' in page.locator('#notice').inner_text(), 'loose files are added')

    # zip out, and round trip
    with page.expect_download() as got:
        projects('#p-save')
    out = zipfile.ZipFile(got.value.path())
    want = dict(page.evaluate("project.files.map((f) => [f.name, f.text])"))
    ok(got.value.suggested_filename == 'site.zip' and out.testzip() is None and {n: out.read(n).decode() for n in out.namelist()} == want, 'saved zip holds every file')

    # delete, full storage, two tabs, broken data
    before = len(stored())
    projects('#p-delete')
    ok(len(stored()) == before - 1 and 'site' not in [n for n, _ in stored()], 'delete a project')
    other = ctx.new_page()
    other.goto(base)
    name = other.locator('#project').inner_text()
    ok(name == page.locator('#project').inner_text(), 'a second tab opens the same project')
    other.locator('#tabs button').nth(1).click()
    other.locator('[data-file="style.css"] textarea').fill('/* other tab */')
    expect(area('style.css')).to_have_value('/* other tab */')
    ok(True, 'an edit in one tab reaches the other')
    other.close()
    page.evaluate("localStorage.setItem('fill', ''); for (let n = 1 << 22; n > 8; n >>= 1) try { localStorage.setItem('fill', localStorage.getItem('fill') + 'x'.repeat(n)) } catch {}")
    tab('style.css').click()
    area('style.css').fill('y' * 5000)
    expect(page.locator('#notice')).to_contain_text('Not saved')
    page.evaluate("localStorage.removeItem('fill')")
    area('style.css').fill('ok')
    ok(page.locator('#notice').is_hidden(), 'full storage is reported, then clears')
    page.evaluate("localStorage.setItem(PC.store.key('bad'), '{oops'); localStorage.setItem('pocketcode:open', 'bad')")
    page.reload()
    ok(area('style.css').input_value() == 'ok' and page.evaluate("localStorage.getItem(PC.store.key('bad'))") == '{oops', 'damaged data is skipped, not overwritten')
    page.set_viewport_size({'width': 1280, 'height': 800})
    shot('wide')
    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
server.shutdown()
print('ALL OK')
