# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 01:36 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U603, trust START_HERE.

## Just finished

U598–U603. Do not redo U244–U603. Do not create another webdriver, hardwareConcurrency, deviceMemory, document.hidden, window.opener, pictureInPictureElement, window.print, showPopover, platform, vendor, queueMicrotask, or onLine file.

- U598 togglePopover — `a65fb2105042b98f2e6fc80ecb1ba631f4bb6b9f` (not U477)
- U599 hidePopover — `42c936ed5891f907ec86bf2788412a6ca456217d` (not U598)
- U600 showModal — `3a9aae21dcdb6306ed0b8e08d52a76e7d7475e26`
- U601 document.evaluate — `fe94c33fec8bf7da32d1c35d865680b138b140c1`
- U602 visualViewport.scale — `1e87f199139582b79aeeb8e85512fa79da84d734`
- U603 performance.timeOrigin — `1351386408a2fd8c37889a1b928f556b9a7c74e2` (not U521)

Tests/CI NOT RUN. Issue #1 OPEN. M598-01 through M603-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`performance.getEntriesByType`, `document.fonts.ready`, `navigator.onLine`. `indexedDB` is already forbidden. Re-scan before writing. An onLine file already exists. Do not create another.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
