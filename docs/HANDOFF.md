# v5.5 handoff (2026-12-30): worth opening again

Branch `design/v5.5-come-back-2026-12-30`, built on v5.4 (b5d2a05, live). NOT live until the owner says yes. The owner picked these three fixes.

- A few CSS rules in an answer without a page are added at the end of the style file (`PC.addCss`); before, they replaced it. Parts of HTML, JS or Python are not ticked and say so. Weak spot: a part of a JS file longer than half of it still looks whole.
- A web app that ran clean for 2 seconds opens as an app next time (`resume` in extras.js), full screen on a phone unless you left full screen. Not after an edit, an error, a crash in the first 2 seconds, or while you fetch an AI answer.
- Export links reach the user through a Save window (`give`). iPhones outside the Home Screen get a note about the 7 days (`keepSafe`); other browsers are asked to keep the data.
- Sandbox and CSP unchanged.

Tested in headless Chromium: fifteen `test_*.py`, self-test 44/44; `test_webkit.py` in WebKitGTK, which found that late fonts closed the reopened app. No independent review: the owner asked for no helpers and few tokens. NOT RUN: real iPhone, Safari app, share sheet, the real 7 days, Firefox, repo CI.

---

# v5.4 handoff (2026-12-30): apps you can use every day

Branch `design/v5.4-daily-use-2026-12-30`, built on v5.3 (1cb8da0, live). LIVE since 2026-12-30.

- Four realistic AI answers (work hours, yen to CAD, flashcards, pay script) were used on a phone-sized WebKitGTK screen. All were read and ran, but apps forgot everything on each run, got half a screen, and Delete buttons did nothing because `confirm` always said Cancel.
- Now: `localStorage` stays with the project; Full screen, remembered per project; `alert`, `confirm` and `prompt` work after a tap; the menu can empty what an app saved; "No internet in PocketCode" instead of "blocked: connect-src". Sandbox and CSP unchanged. How: README, Limits.

- Independent review: 21 findings. Fixed: all of the high ones (reload brought back old data, questions that could not be answered or closed, zips without the data) and most others; the fixes had no second review. Left: a message in full screen about an error only says FAIL; data saved in `pagehide` is lost on Run; no history for the data.

Tested in headless Chromium: fourteen `test_*.py`, self-test 44/44; `test_webkit.py` in WebKitGTK. NOT RUN: real iPhone, Safari app, Firefox, repo CI.

---

# v5.3 handoff (2026-12-29): the round trip on a phone

Branch `design/v5.3-phone-loop-2026-12-29`, built on v5.2 (fff354b). LIVE since 2026-12-29.

- The owner tried v5.2 on an iPhone and found two bugs. (1) Words typed in Ask an AI were invisible: Safari gave the text box a height of 0. Chromium does not, so no test saw it. `test_webkit.py` now opens every window in Safari's engine. (2) "Use" stayed grey after pasting. INFERRED cause: the code was copied without its fences. Now code without fences or names is read too, and the button is grey only when there is no code.
- The loop: Ask, links to the AI apps, "Paste the answer" (reads the clipboard by itself), "Use and run", "Fix it with an AI" copies the error and files. The same error twice: the request tells the AI so. Your own request pasted back is explained.
- Independent review: 16 findings, all in the new code, all fixed; the fixes had no second review. `bare.js` was written new for them: words are cut only at the edges and only when surely words, the rest stays and gets a doubt.
- Left: Python, CSS and HTML that are cut off get no warning (only JS and React can be checked). Share does not show the "now give it to your AI" window.

Tested in headless Chromium: thirteen `test_*.py`, self-test 44/44; `test_webkit.py` in WebKitGTK. NOT RUN: real iPhone, Safari app, Firefox, repo CI.

---

# v5.2 handoff (2026-12-29): libraries and React

Branch `design/v5.2-libraries-2026-12-29`, built on v5.1 (d500fbe, live). NOT live until the owner says yes.

- Code that asks for React, Tailwind, Bootstrap, Lucide, Recharts, Framer Motion, Chart.js, three.js, D3, jQuery, lodash or confetti now runs: PocketCode puts in its own copy. Decision D-V3 in `DECISIONS.md`. CSP and sandbox unchanged.
- `.jsx`, `.tsx`, `.ts` and Babel pages run; a lone component shows itself. Errors keep file and line. How: README.
- `runner.js` was split (`inside.js`), `python-load.js` became `load.js`.

- Independent review: sandbox and CSP as before; 14 bugs and some small ones, fixed except those below. The fixes had no second review.
- Left: plugins and functions in a Tailwind config; three.js extras other than OrbitControls; a hostile TypeScript line can keep the app busy for seconds (Sucrase runs in the app, a worker would solve it); old D3 5 pages get a note only.

Tested 2026-12-29 in headless Chromium: eleven `test_*.py`, self-test 44/44. In WebKitGTK (Safari's engine on Linux): React, Tailwind, Recharts, Chart.js and three.js pages. NOT RUN: real iPhone, Safari app, Firefox, repo CI.

---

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

Older handoffs: git history of this file.
