# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 00:14 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U505, trust START_HERE.

## Just finished

U496, U498, U501, U503, and U505. Do not redo U244–U505. Do not create another share, bluetooth, usb, locks, caches, designMode, Notification, or requestIdleCallback file.

- U496 getCurrentPosition — `e1beb4aa924b8592207bbbbab99eda62224f5a45` (not watchPosition)
- U498 sendBeacon — `abb7f77d14299a1dece1aa6d7118d721bbc1b3e7` (not the fetch ban)
- U501 crypto.subtle — `b6c190d8a2de2a0957ba9de382260db18018d9d0` (not getRandomValues)
- U503 showModal — `5729da0f2a3b3e145105e7106cff2ab27cc417c9` (not U477)
- U505 window.origin — `ac61ebf0aa377701a17551532412df3620138bc5` (not U487)

U490–U495 were left unused. U497, U499, U500, U502, and U504 were not issued because those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M496-01, M498-01, M501-01, M503-01, and M505-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`watchPosition`, `crypto.getRandomValues`, `navigator.serial`, `navigator.hid`, `document.activeElement`, `checkVisibility`. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
