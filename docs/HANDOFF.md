# v5.6 handoff (2027-01-01): three small things

Branch `design/v5.6-smooth-2027-01-01`, built on the live Pages HEAD 996e695 (v5.5 in `docs/`). NOT live until the owner says yes.

- Part of a file in an answer: "Ask the AI for the whole file" copies a short request with the file as it is now (`PC.askWhole`, `PC.isPart`).
- Copy buttons in apps work: `navigator.clipboard.writeText` in the sandbox uses `execCommand('copy')`, which needs a tap. Reading the clipboard stays impossible. Sandbox and CSP unchanged.
- The editor's text boxes and the ticks have names (Chrome DevTools note).

Tested in headless Chromium: fifteen `test_*.py`, self-test 44/44; `test_webkit.py` in WebKitGTK. No independent review (few tokens). NOT RUN: real iPhone, Safari app, Firefox, repo CI.

---

# v5.5 handoff (2026-12-30): worth opening again

Branch `design/v5.5-come-back-2026-12-30`, built on v5.4 (b5d2a05, live). LIVE since 2026-12-30; the owner on an iPhone: "works". The owner picked these three fixes.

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

Older handoffs: git history of this file.
