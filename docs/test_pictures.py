"""Pictures in a project. Run: python3 docs/test_pictures.py (needs what test_v1.py needs)."""
import base64, functools, http.server, io, sys, threading, zipfile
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
    ctx.on('request', lambda r: asked.append(r.url))
    page.expose_function('appError', lambda m: errors.append(m))
    page.add_init_script("if (window === top) for (const t of ['error', 'unhandledrejection']) addEventListener(t, e => appError(String(e.message || e.reason)))")
    base = f'http://127.0.0.1:{server.server_port}/'
    notice = page.locator('#notice')
    out = page.locator('#output')
    tabs = lambda: page.locator('#tabs button').all_inner_texts()
    shot = lambda name: SHOTS and (page.wait_for_timeout(400), page.screenshot(path=str(SHOTS / (name + '.png'))))

    def drawn(w, h, kind, noise=False):
        """A picture made by the browser, as bytes."""
        return base64.b64decode(page.evaluate('''([w, h, kind, noise]) => {
          const c = Object.assign(document.createElement('canvas'), { width: w, height: h }), x = c.getContext('2d');
          x.fillStyle = 'rgb(200,30,60)'; x.fillRect(0, 0, w, h); x.fillStyle = '#fd5'; x.fillRect(w / 4, h / 4, w / 2, h / 2);
          if (noise) for (let i = 0; i < 40000; i++) { x.fillStyle = `hsl(${i * 7 % 360} 80% 50%)`; x.fillRect(i * 97 % w, i * 31 % h, 9, 9); }
          return c.toDataURL(kind, 0.95).split(',')[1]; }''', [w, h, kind, noise]))

    page.goto(base)
    photo = drawn(4000, 3000, 'image/jpeg', True)
    exif = b'\xff\xe1' + (2 + 10).to_bytes(2, 'big') + b'Exif\0\0GPSx'
    photo = photo[:2] + exif + photo[2:]
    icon = drawn(20, 10, 'image/png')
    files = lambda *f: [{'name': n, 'mimeType': 'application/octet-stream', 'buffer': b} for n, b in f]

    # adding
    page.click('#more')
    ok(page.locator('#m-photos').is_visible(), 'Add photos is in the menu')
    page.keyboard.press('Escape')
    page.set_input_files('#photos', files(('My cat (1).JPG', photo), ('icon.png', icon), ('image.jpg', drawn(30, 30, 'image/jpeg')), ('fake.png', b'nope')))
    expect(notice).to_contain_text('Added 3 files')
    ok(tabs()[-3:] == ['My-cat-1.jpg', 'icon.png', 'image.jpg'] and 'fake.png' in notice.inner_text(), 'photos get names that fit a web page; what is no picture stays out')
    about = page.evaluate("PC.pictures.about(textOf('My-cat-1.jpg'))")
    kept = page.evaluate("(() => { const b = PC.pictures.get(textOf('My-cat-1.jpg')).bytes; return [b.length, new TextDecoder('latin1').decode(b).includes('GPS')] })()")
    ok('1600 x 1200' in about and kept[0] < len(photo) / 2 and not kept[1], f'a camera photo is made small and loses its hidden data ({len(photo)} to {kept[0]})')
    ok(page.evaluate("PC.pictures.get(textOf('icon.png')).bytes.length") == len(icon), 'a small png stays as it is')
    page.set_input_files('#photos', files(('image.jpg', drawn(31, 30, 'image/jpeg'))))
    expect(notice).to_contain_text('Added 1 file')
    ok(tabs()[-1] == 'image-2.jpg', 'an iPhone calls every photo image.jpg: none is replaced')
    page.get_by_role('tab', name='My-cat-1.jpg').click()
    expect(page.locator('.picture:visible img')).to_have_js_property('naturalWidth', 1600)
    shot('picture')
    ok(page.evaluate('document.documentElement.scrollWidth <= 360'), 'the picture fits the screen')
    page.click('#more')
    ok(page.locator('#m-clear').is_hidden(), 'a picture cannot be cleared like text')
    page.click('#m-rename')
    page.fill('#ask-text', 'cat.txt')
    page.click('#ask-ok')
    expect(page.locator('#ask-error')).to_contain_text('ending of a picture')
    page.fill('#ask-text', 'img/cat.jpg')
    page.click('#ask-ok')
    expect(page.locator('#tabs button').nth(3)).to_have_text('img/cat.jpg')
    ok(page.evaluate("JSON.stringify(localStorage).length") < 20000, 'the pictures are not in the small text storage')

    # using them: every usual way
    page.evaluate('''() => { const put = (n, t) => { project.files.find((f) => f.name === n).text = t; };
      put('index.html', '<img id="a" src="img/cat.jpg"><img id="gone" src="lost.png"><div id="b" style="background: url(icon.png)">x</div><p id="c"></p><style>#e { background: url("icon.png") }</style><i id="e">e</i>');
      put('style.css', '#c { background-image: url("./icon.png"); height: 9px }');
      put('script.js', `const seen = (n, i) => i.decode().then(() => console.log(n + ' ' + i.naturalWidth), () => console.log(n + ' BROKEN'));
        seen('html', a);
        const i = new Image(); i.src = 'icon.png'; seen('new Image', i);
        i.decode().then(() => { const c = document.createElement('canvas').getContext('2d'); c.drawImage(i, 0, 0); console.log('canvas ' + c.getImageData(1, 1, 1, 1).data[3]); });
        const s = document.createElement('img'); s.setAttribute('src', './img/cat.jpg'); seen('setAttribute', s);
        document.body.insertAdjacentHTML('beforeend', '<section><img id="d" src="image.jpg"></section>');
        b.style.color = 'red'; c.style.backgroundColor = 'blue';
        const dyn = document.createElement('div'); dyn.style.backgroundImage = 'url(icon.png)'; document.body.append(dyn);
        setTimeout(() => { seen('innerHTML', d); for (const [n, el] of Object.entries({ b, c, e, dyn })) console.log(n + ' ' + /^url\\\\("(data:image|blob)/.test(getComputedStyle(el).backgroundImage)); }, 100);
        fetch('icon.png').then((r) => r.blob()).then((x) => console.log('fetch ' + x.size + ' ' + x.type));`);
      sync(project.files[0]); save(); }''')
    page.click('#run')
    expect(out).to_contain_text('innerHTML', timeout=8000)
    page.wait_for_timeout(300)
    text = out.inner_text()
    ok(all(t in text for t in ('html 1600', 'new Image 20', 'canvas 255', 'setAttribute 1600', 'innerHTML 30', 'b true', 'c true', 'e true', 'dyn true', f'fetch {len(icon)} image/png')), 'pictures work in html, css, scripts, canvas and fetch: ' + text.replace('\n', ' | '))
    ok('asks for lost.png' in text and 'BROKEN' not in text, 'a missing picture is named')
    ok(not any(u.startswith(base) and u.endswith(('cat.jpg', 'icon.png')) for u in asked), 'none was looked for on the website')  # innerHTML may start to, before it is put right
    shot('pictures-run')
    page.click('#fix')
    packet = page.evaluate('navigator.clipboard.readText()')
    ok('img/cat.jpg (1600 x 1200' in packet and 'image/jpeg' not in packet, 'the AI is told the names and sizes, not the data')

    # history, reload
    page.click('#close')
    page.get_by_role('tab', name='icon.png').click()
    page.click('#more')
    page.click('#m-delete')
    ok('icon.png' not in tabs(), 'delete a picture')
    page.click('#undo')
    page.reload()
    page.get_by_role('tab', name='icon.png').click()
    expect(page.locator('.picture:visible img')).to_have_js_property('naturalWidth', 20)
    ok(True, 'Undo brings it back; pictures survive a reload')
    page.click('#run')
    expect(out).to_contain_text('innerHTML 30')
    page.click('#close')
    page.evaluate("replace('x', () => { project.files = project.files.filter((f) => f.name !== 'image.jpg'); sync(project.files[0]); }, 'gone')")
    page.click('#more')
    page.click('#m-history')
    page.locator('#history-list details').first.click()
    expect(page.locator('#history-list')).to_contain_text('image.jpg: 30 x 30')
    page.locator('#history-list .back').first.click()
    ok('image.jpg' in tabs(), 'an old version brings a picture back')

    # zip out and in
    with page.expect_download() as got:
        page.click('#project')
        page.click('#p-save')
    raw = Path(got.value.path()).read_bytes()
    z = zipfile.ZipFile(io.BytesIO(raw))
    ok(z.testzip() is None and z.read('icon.png') == icon and len(z.read('img/cat.jpg')) == kept[0], 'the zip holds the pictures')
    page.set_input_files('#pick', files(('again.zip', raw)))
    expect(notice).to_contain_text('as a new project')
    ok(sorted(tabs()) == sorted(z.namelist()) and page.evaluate("PC.pictures.get(textOf('img/cat.jpg')).bytes.length") == kept[0], 'and opens again, byte for byte')
    bad = io.BytesIO()
    with zipfile.ZipFile(bad, 'w', zipfile.ZIP_DEFLATED) as zz:
        zz.writestr('s/index.html', '<img src=a.png>')
        zz.writestr('s/a.png', b'\x89PNG' + b'0' * 30_000_000)
        zz.writestr('s/b.gif', 'not a picture')
    page.set_input_files('#pick', files(('bomb.zip', bad.getvalue())))
    expect(notice).to_contain_text('Opened 1 file')
    ok('a.png' in notice.inner_text() and 'b.gif' in notice.inner_text(), 'a huge or false picture in a zip is left out')

    # cleaning up, and pictures the browser threw away
    ok(page.evaluate('PC.pictures.tidy()') == 0, 'nothing in use is cleaned up')
    n = page.evaluate('''async () => { for (const k of Object.keys(localStorage)) localStorage.removeItem(k); const now = Date.now; Date.now = () => now() + 2 * 86400000; const n = await PC.pictures.tidy(); Date.now = now; return n; }''')
    ok(n == 4, f'pictures nothing points to go after a day ({n})')
    page.evaluate("openProject(PC.store.fresh('lost', [{ name: 'index.html', text: '<img src=a.png>' }, { name: 'a.png', text: 'image/png 5x5 99 ' + 'a'.repeat(64) }, { name: 'b.png', text: 'junk' }]))")
    page.click('#run')
    expect(out).to_contain_text('a.png is gone from this browser')
    ok('b.png is gone' in out.inner_text(), 'a lost picture is explained, the page still runs')
    ok(not errors, f'no errors in the app itself {errors}')
    browser.close()
server.shutdown()
print('ALL OK')
