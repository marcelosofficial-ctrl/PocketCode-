# PocketCode v1

Static phone web app: paste HTML/CSS/JS, run it in a sandbox, see console and errors, copy a report for any AI.
No server, accounts, AI calls or build step. Works offline after one visit. Published by GitHub Pages straight from the working branch's `docs/`: a push goes live.

## Files
`index.html`, `style.css`, `app.js` (UI) - `runner.js` (sandbox, console bridge) - `guard.js` (loop guard) -
`editor.js` (colouring, line numbers, symbol keys, keyboard height) - `report.js` - `sw.js`, `manifest.webmanifest`, icons - `tests.html`, `tests.js` (self-test) - `test_v1.py` (browser test).

## Rules for changes
- Never add `allow-same-origin`, popups, top-navigation or modals to the sandbox. Never loosen the CSP without a recorded decision.
- Never use `innerHTML` or `eval` in the app. Everything from the frame is hostile text.
- Bump `VERSION` in `sw.js` (and the two strings in `test_v1.py`) whenever a cached file changes.
- Run both tests. Any FAILED self-test row blocks a release.

## Test
`python3 docs/test_v1.py` (needs `pip install playwright && playwright install chromium`).
On a phone: open `tests.html` from the served app; every row must say BLOCKED, CAPPED or PASS.

## Limits
- CDN scripts, fetch, remote images and eval are blocked.
- Leaving the page (link, or form sent without preventDefault) is blocked and empties the preview.
- The loop guard covers loops and function calls (runaway recursion). It also covers inline `on*=` handlers written in the HTML box. It misses handlers and scripts added while the code runs (`innerHTML`, `setAttribute`, a new `<script>`: the guard rewrites source before the run), `javascript:` links and huge single operations. These can freeze a phone. `eval` and `Function` are blocked by the CSP, so they cannot.
- `localStorage`/`sessionStorage` are in-memory stand-ins. `#` links change `location.hash` instead of navigating.
- Memory bombs can crash the tab. WebRTC is not covered by CSP: do not claim "no network possible".
- Pasted code can fake console lines; the report is not proof.
- All `<user>.github.io` project sites share one origin and storage. Keys and caches are prefixed `pocketcode:`.

## Licences
- `vendor/acorn.js`: acorn 8.19.2 from npm, unmodified, MIT, see `vendor/acorn-LICENSE`. Third-party, so exempt from the 1,500-word file limit.
- Loop-guard idea from jsbin/loop-protect (MIT). No code copied.
