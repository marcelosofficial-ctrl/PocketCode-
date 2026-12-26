# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 00:29 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U514, trust START_HERE.

## Just finished

U506, U507, and U510–U514. Do not redo U244–U514. Do not create another serial, HID, screen.orientation, share, bluetooth, usb, locks, caches, designMode, Notification, or requestIdleCallback file.

- U506 watchPosition — `aec4d09e23343cb21dea775a367516f2f6f8cd51` (not U496)
- U507 crypto.getRandomValues — `fed55cc624b20b9a5f90ec5e42e03bdad51f1a8d` (not U501)
- U510 document.activeElement — `71395ec58ab35535da5cdd96d1a70ba1781d71f3` (not U478)
- U511 checkVisibility — `9d53d50e13d828e07ed629956f2b749fa6767edd` (not U469)
- U512 reportError — `2afa7afa461ea7b64593c574fb01d4f0ec96a13f`
- U513 navigator.userAgent — `f407cde0dbf26240d0839a76f4a727df041a659e` (not U483)
- U514 getBattery — `9d3424888e4b9a1d9100a2e0ba3d1de6527771b3` (not U488)

U508, U509, and U515 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M506-01, M507-01, and M510-01 through M514-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`crypto.randomUUID`, `navigator.keyboard`, `navigator.vibrate`, `document.fullscreenElement`, `document.pointerLockElement`, `performance.now`. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
