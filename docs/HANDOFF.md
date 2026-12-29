# v5.1 handoff (2026-12-29): the website's look

Branch `design/v5.1-website-look-2026-12-29`, built on v5.0 (0fe20a0, live). NOT live until the owner says yes. Guide: `choom-ops/design/WEBSITE-VIBE.md` in DevRelay-Missions.

- Lime only for Run, the open file and small marks; other main buttons are off-white. Hairlines, mono labels, slightly larger corners, the website's landing curve on the output sheet.
- Empty screen: bigger headline, the artwork stands clear of the words, one row of facts. Phones on their side no longer cut the headline.
- Output: time, errors and console lines of each run. Projects say Web or Python.
- Independent review: 5 small findings, 4 fixed (old run showing in the next project, waiting time counted, wrong "+", focus ring). Left: with text doubled in size the empty screen's headline is cut off, as before.
- `:has()` on the body is gone (slow while typing): classes `is-empty` and `running`.

Tested: nine `test_*.py`, axe-core on 10 screens, empty screen at 10 sizes from 320x568 to 1920x1080 (headless Chromium), self-test in WebKitGTK. NOT RUN: real iPhone, Safari app, Firefox, very large text settings.

---

# v5.0 handoff (2026-12-29): Python, pictures, ask first

Branch `design/v5-2026-12-29`, built on v4.4 (acd15e5, live). NOT live until the owner says yes.

- Python in the browser (Pyodide, self-hosted, loaded at the first Python run only). Files, `input()`, errors with file and line, files it writes. Decision D-V2 in `DECISIONS.md`.
- Pictures in projects: add, preview, use in pages, zip in and out, AI request names them.
- From the RevDev comparison: "Ask an AI" from an empty project (say what you want, get a request to copy), find in files, save as one web page.
- Design: labelled buttons in the bottom bar, clearer empty screen, 44 px targets, Run no longer cut off at 320 px.
- Fixed: in the Safari engine a mistake in JavaScript showed only "Script error." and no line (11 of 44 self-test rows failed there). Now the real message, file and line. The live v4.4 most likely has this on iPhones (INFERRED, its code is the same).

- Independent review (2026-12-29): no way out of the sandbox and no data leak found; 14 bugs, all fixed on this branch and kept fixed by `test_review.py`. The fixes themselves had no second review.

Tested 2026-12-29: nine `test_*.py` in headless Chromium; self-test 44/44 in Chromium and in WebKitGTK 2.52 (Safari's engine on Linux); Python, `input()` and pictures by hand-written script in WebKitGTK; axe-core 0 problems on 10 screens. Python start: about 2 s in Chromium, 3 to 4 s in WebKitGTK, on a cloud computer.
NOT RUN: a real iPhone (speed, memory, photo picker, share sheet), the Safari app, Firefox, repo CI.

Next: the owner's yes, then back up the Pages branch and fast-forward it. Later: numpy or other packages only if asked for (each adds megabytes).

---

# v4.4 handoff (2026-12-29): safer, imports, Undo

Branch `design/v4.4-2026-12-29`, built on v4.3 (3ba1e29, live). NOT live until the owner says yes.

- Safety: WebRTC removed from the sandbox (a test page got 3 packets out through it before, 0 after); a zip is measured before it is unpacked; a warning before copying a request that seems to hold a secret key; long lines in a pasted reply or CSS file no longer freeze the page (1 to 3 s before, under 0.3 s now, tested).
- `import` and `export` between script files (`modules.js`).
- Undo after every replace, clear, delete and added file, instead of a question first. The changed tab lights up.
- Small screens: long file names show their end, long project names wrap, the project list scrolls inside the menu.

Tested (headless Chromium): the four `test_*.py`, self-test 44 rows, a 320 px pass with very long names, axe-core. NOT RUN: real phone, iOS Safari, Firefox, repo CI.

Next: publish on the owner's yes (back up the Pages branch, then fast-forward). Later: photos in projects, Python (needs a decision about the runtime).

---

# v4 handoff (2026-12-29): phone RevDev

Branch `design/v4-projects-2026-12-29`, built on v3.4. NOT live: the Pages branch is untouched.

- 4.0 projects with several files; new, rename, delete; open a zip or files; save as zip. How files link: README. A v3.4 draft becomes the first project and the old `pocketcode:draft` entry is left alone.
- 4.1 "Copy a request for an AI" (error, rules and all files), share, and "Paste an AI reply": finds the files, shows the changes, replaces only what is ticked. Parts, cut-off and much shorter files start unticked.
- 4.2 History: a version at each run (with its result) and before an AI reply, added files, clear, delete and going back. Up to 30 per project; the oldest go first, and make way when the files need the space.
- 4.3 Notes for the next AI: a `NOTES.md` file in the project. The request tells the AI to read it and return it updated.
- Storage: `pocketcode:project:<id>` and `pocketcode:history:<id>` per project, `pocketcode:open` for the last one.
- Fixed on the way: a page with `<script src="app.js">` or `<link href="style.css">` used to load PocketCode's own file of that name.

Tested: `test_v1.py`, `test_projects.py`, `test_reply.py`, `test_history.py`, self-test, headless Chromium. NOT RUN: real phone, iOS Safari (share sheet, file picker, clipboard prompt), Firefox, repo CI.

Next: owner tries it on the phone, then publish on a yes (back up the Pages branch first, then fast-forward). Later: `import` between files, photos in projects, Python.

---

# v3.4 handoff (2026-12-28): pull the output down to close it

Branch `design/v3.4-2026-12-28`, built on v3.3. The Pages branch is untouched, so nothing is live.

- Phones: the output sheet follows the finger on its top bar. A flick or a third of the way closes it; less springs back; pulling up resists. The Code button and arrow still work.
- Empty screen: the pocket artwork leans a little toward the pointer; the opening arrives line by line, once.
- Cache is `pocketcode:v3.4`, and `test_v1.py` now pins the same text and has drag checks.

Tested: headless Edge at 390x844 and 1280x800 with a separate script (drag, close button, report, wide layout, reduced motion, self-test 34/34, no app errors). NOT RUN: `test_v1.py` itself (Python playwright is not on this laptop), real phone, iOS Safari, Firefox.

---

# v3.3 handoff (2026-12-28): less round, more editor

Branch `design/v3.3-2026-12-28` (the Pages branch is untouched, so nothing is live).

- Radii 6/8/12 instead of pills; underline file tabs; full-bleed editor on phones; lime Run.
- Console rows have thin-line icons (arrow = tap to jump) instead of dotted links; menu icons; own checkbox; art and app icon are flat lime lines, no gradient.
- Motion (transform/opacity, off under reduced motion): tapped tab slides in, output sheet rises while the editor steps back, preview fades up, progress line while running, cross-fade to the self-test where supported.
- Cache is `pocketcode:v3.2.1`, not v3.3: `test_v1.py` pins the text `pocketcode:v3.2`. Update both together when the test may be edited.

Tested: `test_v1.py` ALL OK; screenshots at 390x844 and 1280x800, headless Chromium. NOT RUN: real phone and keyboard, iOS Safari, Firefox, frame rate, published URL.

---

# v3.2 handoff (2026-12-28): portfolio look and motion

v3.2 adds short transform/opacity motion (tabs, sheet, menu from its button, press, run state, new output rows, one-time art ripple); off under reduced motion, none while typing. Frame rate not measured.

Local branch `design/v3-2026-12-28`, NOT pushed (a push to the Pages branch goes live).

- Look: the portfolio's ink, warm off-white, lime `#d6ff57` and a trace of aqua (owner rejected the pink of v3); `art.svg` (pocket contour lines) on the empty state and empty preview, never behind code; `POCKET/CODE` wordmark; segmented file tabs; glass pill dock; new icons; cache `pocketcode:v3.2`.
- At 900px+ wide (500px+ tall), code and output sit side by side.
- Highlighting already existed; only its colours changed. Draft format, sandbox flags and CSP unchanged.

Tested: `test_v1.py` ALL OK and screenshots at 390x844 and 1280x800, headless Chromium. NOT RUN: real phone and keyboard, iOS Safari (glass, safe areas), Firefox, installed-app icon, published URL.

---

# v2.1 handoff (2026-12-28)

Local branch `design/v2.1-2026-12-28`, NOT pushed (a push to the Pages branch goes live). v2 below is now live.

## Done
- Loop guard covers `on*=` handlers written in the HTML box.
- Enter keeps indent (one step deeper after `([{`); brackets and quotes pair, from the keyboard and the symbol keys. Uses `beforeinput`, so undo works; composing input is left alone.
- Tap an error or loop row with a line number to jump there.
- Cache `pocketcode:v2.1`. Draft format unchanged.

## Not closed, on purpose
Handlers and scripts added while the code runs (`innerHTML`, `setAttribute`, new `<script>`) and `javascript:` links are unguarded. The guard rewrites source before the run; catching these needs the parser inside the sandbox and a hook on every way of adding code, and any missed way still freezes. `eval`/`Function` need nothing: the CSP blocks them (self-test rows).

## Tested / not run
`test_v1.py` ALL OK and a 390x844 check, headless Chromium only. NOT RUN: real phone keyboard (Android, iOS), Safari, Firefox, published URL.

## Next action
Owner or lead: review, publish, then on the phone type brackets and Enter, and tap an error.

---

# v2 handoff (2026-12-28): redesign

Owner reviewed the published v1 on a phone and asked for a much better design. v2 is on local branch `design/v2-2026-12-28`, NOT pushed (a push to the Pages branch goes live).

## v2 decisions
- Identity: indigo denim, one copper topstitch, pocket mark. No new dependencies.
- One file at a time (tabs), line numbers, colouring (`editor.js`; JS via acorn's tokenizer), symbol keys ordered per file, output as a sheet, Run at thumb height.
- Loop guard now also checks function calls (runaway recursion).
- Draft key and format unchanged.

## v2 tested
Headless desktop Chromium only, 360x740 and 390x844, including offline reload and a v1 to v2 upgrade keeping the draft.

## v2 not run
Owner's phone; iOS Safari; Android Chrome; a real on-screen keyboard; Firefox; installed-app icon; published URL.

## v2 next action
Owner or lead: review and publish. Then on the phone: close and reopen the app once or twice to get v2, run `tests.html`, type with the keyboard up.

---

# v1 handoff (2026-12-28)

## Decisions (made by Claude under owner delegation)
Owner, 2026-12-28: "for pocketcode, do whatever fits our project best. be self autonomous. make the choices that are best for us."
1. HTML/CSS/JS first; no Python in v1.  2. CDN libraries blocked in v1.
3. Verdict wording "NO ERRORS OBSERVED", not PASS.  4. Start the build.
Also: `console.error` and `console.assert` failures count toward FAIL, so the clean verdict is never shown beside an error.

## Done
Plan tasks 1-7 built in `docs/` and tested in headless desktop Chromium at 360px. Licences and limits (task 8 docs) are in README.md.

## Not run
Owner's phone; iOS Safari; Android Chrome; Firefox; installing to the home screen; the published GitHub Pages URL; repo CI (docs/ is outside its paths).

## Next action (v1, superseded)
Owner: enable GitHub Pages (branch above, folder `/docs`), open `tests.html` then the app on the phone, try airplane mode.
Next agent: record phone results here; fix any FAILED row before anything else.

## How to test
`python3 docs/test_v1.py` - must end with `ALL OK`.

## Repo rule conflicts seen
- BOOT.md and START_HERE_AI.md say GitHub connector only and one unit per turn. This build used a git clone and several units, as the task from the owner's session directed.
- PRODUCT_SPEC.md says "provisionally Python"; decision 1 supersedes it for v1 only. PRODUCT_SPEC.md was not edited.
