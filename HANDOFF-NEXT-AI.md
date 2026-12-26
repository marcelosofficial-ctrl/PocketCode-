# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 01:32 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U596, trust START_HERE.

## Just finished

U584, U591, and U593–U596. Do not redo U244–U596. Do not create another webdriver, hardwareConcurrency, deviceMemory, document.hidden, window.opener, pictureInPictureElement, window.print, showPopover, platform, vendor, queueMicrotask, or onLine file.

- U584 cancelAnimationFrame — `5be4db350aa1b3923f003d1d70b363c291e26f12` (not U574)
- U591 navigator.mediaSession — `bf7392448c1e19b4e4d84f81c1112a0dc13f9438`
- U593 history.scrollRestoration — `f7fb26d9df3d3bc45067b62fc6eefd549bfadd36` (not U545)
- U594 document.wasDiscarded — `cba9bc65afee8c2e56d66e70387f95ee86647467`
- U595 document.prerendering — `5fbd494ee2ad82db64966c7534d70e79cd942a6b` (not U594)
- U596 navigator.pdfViewerEnabled — `9a4d27f156bbe3181844d023d9d0cd87416d2a77`

U585–U590, U592, and U597 were not issued. Those filenames already belonged to older units. U578–U583 were left unused.

Tests/CI NOT RUN. Issue #1 OPEN. M584-01, M591-01, and M593-01 through M596-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`togglePopover`, `hidePopover`, `showModal`, `document.evaluate`, `visualViewport.scale`, `performance.timeOrigin`. `indexedDB` is already forbidden. Re-scan before writing. Do not create another onLine file.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
