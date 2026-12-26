# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 01:41 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U617, trust START_HERE.

## Just finished

U610, U615, U616, and U617. Do not redo U244–U617. Do not create another userAgentData, crossOriginIsolated, isSecureContext, navigator.storage, webdriver, hardwareConcurrency, deviceMemory, document.hidden, window.opener, pictureInPictureElement, window.print, showPopover, platform, vendor, queueMicrotask, or onLine file.

- U610 navigator.userActivation — `7bd7535369081d490aac09f0105888052a3552ff` (not U549)
- U615 navigator.wakeLock — `59e6a7e42a4c950578539d55abd42086583ff01d` (not U514)
- U616 queryLocalFonts — `99aabc8a5d553633a0809c37c064230260540463` (not U536)
- U617 navigator.canShare — `55ea8e96b4b10e85035c44ea429d632a6abeacad` (not the fetch ban, not navigator.share)

U611–U614 were not issued. Those filenames already belonged to older units. U604–U609 were left unused.

Tests/CI NOT RUN. Issue #1 OPEN. M610-01 and M615-01 through M617-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`getHighEntropyValues`, `SharedArrayBuffer`, `document.hasStorageAccess`, `navigator.setAppBadge`, `speechSynthesis`, `window.getScreenDetails`. `indexedDB` is already forbidden. Re-scan before writing. Do not create another onLine file.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
