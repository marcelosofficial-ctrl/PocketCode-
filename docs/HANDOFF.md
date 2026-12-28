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
