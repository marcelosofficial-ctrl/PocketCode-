# PocketCode

Static phone web app: projects of HTML/CSS/JS and text files, run in a sandbox, with console, errors and a report for any AI.
No server, accounts, AI calls or build step. Works offline after one visit. Published by GitHub Pages straight from the working branch's `docs/`: a push goes live.

## Files
`index.html`, `style.css`, `app.js` (files, editor, output) - `motion.js` - `panels.js` (menu, projects, names) - `changes.js` (paste a reply, history) - `store.js` (projects and their history in localStorage) - `zip.js` (open and save) -
`link.js` (one document out of many files) - `runner.js` (sandbox, console bridge) - `guard.js` (loop guard) - `editor.js` (colouring, line numbers, symbol keys, keyboard height) - `modules.js` (`import` and `export` between files) - `report.js` (report, request for an AI, secret-key check) - `reply.js` (files in an AI's reply, line diff) -
`sw.js`, `manifest.webmanifest`, icons - `tests.html`, `tests.js` (self-test) - `test_v1.py` (editor, runner, offline), `test_projects.py` (projects, zips), `test_reply.py` (AI request and reply), `test_history.py` (versions).

## How files run together
- The open page runs, or else `index.html`. Its `<link rel=stylesheet>`, `<script src>` and `<img src=*.svg>` are filled in from the project; `fetch('data.json')` reads project files.
- A page that links none of the project's styles gets them all; the same for scripts. A file that is missing or not linked is named in the output.
- Script files can `import` each other, also without an `index.html`. Imports from the internet (`three`, a CDN) are not loaded and the output says so. Circular imports get a note.
- Not yet: CSS `@import` and `url()`, dynamic `<script src>`, images other than svg.

## Rules for changes
- Never add `allow-same-origin`, popups, top-navigation or modals to the sandbox. Never loosen the CSP without a recorded decision.
- Never use `innerHTML` or `eval` in the app. Everything from the frame is hostile text.
- Anything that replaces, clears or deletes files goes through `replace` in `panels.js`: it keeps a history version and offers Undo.
- Bump `VERSION` in `sw.js` (and the strings in `test_v1.py`) whenever a cached file changes.
- Run all tests. Any FAILED self-test row blocks a release.

## Test
`python3 docs/test_v1.py`, `test_projects.py`, `test_reply.py` and `test_history.py` (need `pip install playwright && playwright install chromium`).
On a phone: open `tests.html` from the served app; every row must say BLOCKED, CAPPED or PASS.

## Limits
- Projects are stored only in this browser: about 5 million characters for the whole site, 1 million and 100 files per opened zip (checked before unpacking). Clearing website data deletes them.
- CDN scripts, fetch from the internet, remote images and eval are blocked.
- Leaving the page (link, or form sent without preventDefault) is blocked and empties the preview.
- The loop guard covers loops and function calls (runaway recursion). It also covers inline `on*=` handlers written in an HTML file. It misses handlers and scripts added while the code runs (`innerHTML`, `setAttribute`, a new `<script>`: the guard rewrites source before the run), `javascript:` links and huge single operations. These can freeze a phone. `eval` and `Function` are blocked by the CSP, so they cannot.
- `localStorage`/`sessionStorage` are in-memory stand-ins. `#` links change `location.hash` instead of navigating.
- Memory bombs can crash the tab. WebRTC is not covered by CSP, so `runner.js` removes it from the sandbox; a frame made by the code inside the sandbox still has its own. Do not claim "no network possible".
- The secret-key warning before copying knows only common key shapes.
- Pasted code can fake console lines; the report is not proof.
- All `<user>.github.io` project sites share one origin and storage. Keys and caches are prefixed `pocketcode:`.

## Licences
- `vendor/acorn.js`: acorn 8.19.2 from npm, unmodified, MIT, see `vendor/acorn-LICENSE`. Third-party, so exempt from the 1,500-word file limit.
- `vendor/fflate.js`: fflate 0.8.4 `umd/index.js` from npm, unmodified, MIT, see `vendor/fflate-LICENSE`.
- Loop-guard idea from jsbin/loop-protect (MIT). No code copied.
