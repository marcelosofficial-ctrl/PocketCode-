"""History: versions, comparing, going back. Run: python3 docs/test_history.py (needs what test_v1.py needs)."""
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

    versions = lambda: page.evaluate("PC.history.list(project.id).map((v) => [v.why, v.result])")
    now = lambda: page.evaluate("project.files.map((f) => [f.name, f.text])")

    def history():
        page.click('#more')
        page.click('#m-history')

    def run(want):
        page.click('#run')
        expect(page.locator('#status')).to_have_text(want, timeout=8000)
        page.wait_for_timeout(100)
        page.click('#close')

    def back(row):
        history()
        page.locator('#history-list > li > details > summary').nth(row).click()
        page.click('.back')

    history()
    expect(page.locator('#history-info')).to_contain_text('Nothing here yet')
    page.keyboard.press('Escape')
    tab('script.js').click()
    area('script.js').fill('console.log("good")\n')
    run('NO ERRORS OBSERVED')
    run('NO ERRORS OBSERVED')
    ok(versions() == [['Run', 'NO ERRORS OBSERVED']], 'two runs of the same code are one version, with its result')
    good = now()
    area('script.js').fill('bad()\n')
    run('FAIL')
    ok(versions()[1:] == [['Run', 'FAIL']], 'changed code is a new version')

    # an AI reply that breaks things, undone
    page.click('#paste-open')
    page.wait_for_function('navigator.clipboard.readText().then(() => new Promise((r) => setTimeout(() => r(true), 50)), () => true)')
    page.fill('#paste-text', 'script.js\n```js\nworse()\n```\nextra.js\n```js\nx = 1\n```')
    page.click('#paste-ok')
    expect(page.locator('#status')).to_contain_text('FAIL')
    ok(area('script.js').input_value() == 'worse()' and tabs()[-1] == 'extra.js', 'reply applied')
    history()
    rows = page.locator('#history-list > li > details')
    rows.nth(2).locator('summary').click()
    expect(rows.nth(2).locator('.back')).to_be_visible()
    text = rows.nth(2).inner_text()
    ok('no errors' in text and 'extra.js (goes away)' in text and 'index.html' not in text, 'a version lists only the files that would change')
    rows.nth(2).locator('details summary').first.click()
    expect(rows.nth(2).locator('pre').first).to_be_visible()
    ok(rows.nth(2).locator('pre').first.inner_text().split('\n')[:2] == ['- worse()', '+ console.log("good")'], 'and shows the lines')
    shot('history')
    page.click('.back')
    expect(page.locator('#notice')).to_contain_text('Went back')
    page.click('#undo')
    ok(area('script.js').input_value() == 'worse()' and 'extra.js' in tabs(), 'Undo after going back')
    back(2)
    ok(now() == good and tabs() == ['index.html', 'style.css', 'script.js'], 'go back to the last working version')
    page.reload()
    ok(now() == good and versions()[-1] == ['Run', 'FAIL'], 'it survives a reload, and the version left behind is kept')
    back(0)
    ok(now()[-1] == ['extra.js', 'x = 1'] and area('script.js').input_value() == 'worse()', 'going back can itself be undone')

    # clear and delete
    tab('extra.js').click()
    page.click('#more')
    page.click('#m-delete')
    ok('extra.js' not in tabs(), 'deleted')
    before = len(versions())
    back(0)
    ok('extra.js' in tabs() and len(versions()) == before + 1, 'a deleted file comes back')
    tab('extra.js').click()
    page.click('#more')
    page.click('#m-clear')
    ok(area('extra.js').input_value() == '' and versions()[-1][0] == 'Before clearing extra.js', 'a version is kept before clearing')

    # limits
    page.evaluate("for (let i = 0; i < 40; i++) { project.files[0].text = 'v' + i; PC.history.add(project, 'n' + i) }")
    ok(len(versions()) == 30 and versions()[-1][0] == 'n39', 'at most 30 versions, the oldest go')
    page.evaluate("for (let i = 0; i < 6; i++) { project.files[0].text = i + 'z'.repeat(400000); PC.history.add(project, 'big' + i) }")
    size = page.evaluate("localStorage.getItem('pocketcode:history:' + project.id).length")
    ok(size <= 1500000 and versions()[-1][0] == 'big5', f'big versions stay within the limit ({size})')
    page.evaluate("localStorage.setItem('fill', ''); for (let n = 1 << 22; n > 8; n >>= 1) try { localStorage.setItem('fill', localStorage.getItem('fill') + 'x'.repeat(n)) } catch {}")
    ok(page.evaluate("(project.files[0].text = 'w'.repeat(500000), save())"), 'full storage: old versions make room for your files')
    page.reload()
    ok(len(now()[0][1]) == 500000, 'and the files are really saved')
    page.evaluate("localStorage.removeItem('fill')")
    key = page.evaluate("'pocketcode:history:' + project.id")
    page.evaluate("k => localStorage.setItem(k, '[{\"files\": 5}, null, 7]')", key)
    history()
    ok(page.locator('#history-list li').count() == 0, 'damaged history is ignored')
    page.keyboard.press('Escape')
    page.evaluate("PC.history.add(project, 'x')")
    page.click('#project')
    page.click('#p-delete')
    ok(page.evaluate('k => localStorage.getItem(k)', key) is None, 'deleting a project deletes its history')
    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
server.shutdown()
print('ALL OK')
