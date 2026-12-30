# PocketCode

Static phone web app: projects of HTML/CSS/JS, Python, pictures and text files, run in a sandbox, with console, errors and a report for any AI.
No server, accounts, AI calls or build step. Works offline after one visit. Published by GitHub Pages straight from the working branch's `docs/`: a push goes live.

## Files
`index.html`, `style.css`, `app.js` (files, editor, run), `output.js` (the output list) - `motion.js` - `panels.js` (menu, projects, names) - `changes.js` (paste a reply, history) - `store.js` (projects and their history in localStorage) - `zip.js` (open and save) -
`link.js` (one document out of many files), `scripts.js` (its scripts, in order), `libs.js` (which library is meant, JSX and TypeScript), `versions.js` (code written for older versions), `vendor/libs/` - `runner.js` (sandbox), `inside.js` (what runs in it before the code: console bridge, stand-ins), `asks.js` (alert, confirm, prompt) - `guard.js` (loop guard) - `editor.js` (colouring, line numbers, symbol keys, keyboard height) - `modules.js` (`import` and `export` between files) - `report.js` (report, request for an AI, secret-key check) - `reply.js` (files in an AI's reply, line diff), `bare.js` (the same without ``` fences) - `ask.js` (Ask an AI, share) - `extras.js` (find in files, save as one web page) -
`python.js` (Python in the sandbox), `python-driver.js` (its Python side), `load.js` (gets big files once, for Python and libraries), `vendor/pyodide/` - `pictures.js` (picture storage), `assets.js` (project files a page asks for by name) -
`sw.js`, `manifest.webmanifest`, icons - `tests.html`, `tests.js` (self-test) - `test_v1.py` (editor, runner, offline), `test_projects.py` (projects, zips), `test_reply.py` (AI request and reply), `test_history.py` (versions), `test_python.py`, `test_python_safe.py` (what Python must not reach), `test_pictures.py`, `test_extras.py`, `test_libs.py` (libraries, JSX), `test_libs_more.py` (what the v5.2 review found), `test_review.py` (what the v5.0 review found), `test_bare.py` (code without fences), `test_loop.py` (ask, paste, run, fix), `test_daily.py` (kept data, questions, full screen), `test_webkit.py` (every window in Safari's engine).

## How files run together
- The open page runs, or else `index.html`. Its `<link rel=stylesheet>`, `<script src>` and `<img src=*.svg>` are filled in from the project; `fetch('data.json')` reads project files.
- A page that links none of the project's styles gets them all; the same for scripts. A file that is missing or not linked is named in the output.
- Script files can `import` each other, also without an `index.html`. Circular imports get a note.
- Pictures work in `<img>`, CSS `url()`, `new Image()`, canvas, `innerHTML` and `fetch`. Their bytes are in IndexedDB `pocketcode:pictures`; the project file is one line that points to them (`image/png 800x600 123456 <hash>`). Camera JPEGs are redrawn at up to 1600 px, which also drops the place they were taken. Pictures from a zip stay as they are.
- Each script goes into the page as text and gets a blob address there (`__pcs` in `inside.js`). Safari says only "Script error." for scripts without an address.
- Not yet: CSS `@import`, dynamic `<script src>`, sound and video files.

## Libraries and React
- A CDN tag or an import that means a library in `vendor/libs` gets that copy, whatever version it asked for. The list is `LIBS` and `NAMES` in `libs.js`. Others: a note that names the ones there are.
- They are downloaded when a project first uses them (React 47 kB, three.js 200 kB compressed) into their own cache `pocketcode:libs-1`. `PC.link` is run again until nothing is missing (`PC.linkAll`).
- `.jsx`, `.tsx`, `.ts`, `type="text/babel"` and JSX in a `.js` file go through Sucrase, which keeps every line where it was. Types are removed, not checked.
- One component with a default export and nothing that shows it: PocketCode shows it, with Tailwind when its classes look like it. Imports may leave out endings and use `@/` for `src/`, as build tools allow.
- Tailwind is version 4; `PC.tailwindFirst` reads a version 3 `tailwind.config`, in the page or as `tailwind.config.js`. Plugins and functions in it are ignored.
- three.js pages that name a version before 155 get the light strength of then (`PC.oldThree`).
- React is 18 because 19 has no file for the browser. Its numbered errors get a short explanation.
- To update: change versions in `vendor/libs/build.mjs`, run it as it says, then the sizes and `CACHE` in `libs.js`.

## Python
- The open `.py` file runs, or else `main.py`. Files can import each other and `open()` project files. New files the program writes can be kept with one tap.
- Pyodide 314.0.8 (CPython 3.14.2), served from here: 13.4 MB on disk, about 6 MB to download, once, and only at the first Python run. It has its own cache `pocketcode:python-314.0.8`; `sw.js` leaves it alone.
- It runs in a worker made by the sandboxed frame, so it has no network and no storage, and an endless loop cannot freeze the page: Stop ends it.
- `input()` starts the program over with the answers so far, hides what was already shown and keeps `random`, `secrets` and `uuid` the same (an unseeded `random.Random()` still changes). Work done before an `input()` is done again; the clock moves on.
- To update: replace the four files, then `PYTHON` and `lockFileContents` in `python.js`.

## Rules for changes
- Never add `allow-same-origin`, popups, top-navigation or modals to the sandbox. Never loosen the CSP without a recorded decision.
- Never use `innerHTML` or `eval` in the app. Everything from the frame is hostile text.
- Anything that replaces, clears or deletes files goes through `replace` in `panels.js`: it keeps a history version and offers Undo.
- Bump `VERSION` in `sw.js` (and the strings in `test_v1.py`) whenever a cached file changes.
- Run all tests. Any FAILED self-test row blocks a release.

## Test
`python3 docs/test_v1.py`, `test_projects.py`, `test_reply.py`, `test_history.py`, `test_python.py`, `test_python_safe.py`, `test_pictures.py`, `test_extras.py`, `test_libs.py`, `test_libs_more.py`, `test_bare.py`, `test_loop.py`, `test_daily.py`, `test_return.py` and `test_review.py` (need `pip install playwright && playwright install chromium`, `test_pictures.py` also `pillow`). The flick check in `test_v1.py` can fail on a busy computer. `test_webkit.py` needs `apt install webkit2gtk-driver xvfb`; run it before every release, because Chromium hides Safari's layout bugs.
On a phone: open `tests.html` from the served app; every row must say BLOCKED, CAPPED or PASS.

## Limits
- Projects are stored only in this browser: about 5 million characters for the whole site, 1 million and 100 files per opened zip (checked before unpacking). Clearing website data deletes them.
- Pictures: 5 MB each, in the browser's own storage. iPhones may clear a site's data after 7 days without a visit unless the app is on the Home Screen: `#safe` says so.
- Exports (`a[download]` with a blob: or data: address, 5 MB, 20 a run) go to `give()`: the user saves.
- Python: standard library only. No pip, internet, threads or windows. Needs iOS 16.4.
- CDN scripts other than the libraries above, web fonts, internet, remote images and eval are blocked.
- Leaving the page (link, or form sent without preventDefault) is blocked and empties the preview.
- The loop guard covers loops and function calls (runaway recursion). It also covers inline `on*=` handlers written in an HTML file. It misses handlers and scripts added while the code runs (`innerHTML`, `setAttribute`, a new `<script>`: the guard rewrites source before the run), `javascript:` links and huge single operations. These can freeze a phone. `eval` and `Function` are blocked by the CSP, so they cannot.
- `localStorage` is a stand-in that stays with the project (`pocketcode:saved:<id>`, up to 500,000 characters, also in the zip); `sessionStorage` starts empty on every run. The page sends its content by message; `PC.saved` lets only text entries through. History does not cover it. When the page reloads itself, `runner.js` starts it again with the newest data (`boot`). When another tab writes newer data, the run here stops.
- `alert`, `confirm` and `prompt` appear in the page. A question stops the handler that asked; then the same event is dispatched again with the answer (`asks.js`). So what a tap does before it asks happens twice, a `try` around it sees an error, and a question that no tap started (loading, timers, after a real wait) is answered Cancel. IndexedDB does not work.
- `#` links change `location.hash` instead of navigating.
- Memory bombs can crash the tab. WebRTC is not covered by CSP, so `inside.js` removes it from the sandbox; a frame made by the code inside the sandbox still has its own. Do not claim "no network possible".
- The secret-key warning before copying knows only common key shapes.
- Pasted code can fake console lines; the report is not proof.
- All `<user>.github.io` project sites share one origin and storage. Keys and caches are prefixed `pocketcode:`.

## Licences
- `vendor/acorn.js`: acorn 8.19.2 from npm, unmodified, MIT, see `vendor/acorn-LICENSE`. Third-party, so exempt from the 1,500-word file limit.
- `vendor/fflate.js`: fflate 0.8.4 `umd/index.js` from npm, unmodified, MIT, see `vendor/fflate-LICENSE`.
- `vendor/pyodide/`: Pyodide 314.0.8 from npm, unmodified, MPL-2.0, see `vendor/pyodide/LICENSE`. Source: https://github.com/pyodide/pyodide/tree/314.0.8
- `vendor/libs/`: unmodified files from npm, except d3 (one function that needed `eval`) and those bundled into one file (three, lucide-react, framer-motion, sucrase). MIT or ISC, with small parts in Apache-2.0, BSD and Unlicense. Versions and recipe: `build.mjs`; texts: `LICENSES.txt`.
- Loop-guard idea from jsbin/loop-protect (MIT). No code copied.
