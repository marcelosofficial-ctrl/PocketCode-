# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 02:13 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U649, trust START_HERE.

## Just finished

U634, U637, U640, U643–U645, and U649. Do not redo U244–U649. Do not create another showOpenFilePicker, showSaveFilePicker, document.referrer, Atomics, OffscreenCanvas, createImageBitmap, BroadcastChannel, hasFocus, or structuredClone file.

- U634 clearMeasures — `6cfbdf6bbe43b482b3f3287b33ea983795e87334` (not U630)
- U637 requestStorageAccessFor — `90cd686f1b02f83fc31bdfa0765faa4ea67c4432`
- U640 MediaRecorder — `dca68ee25b866a882c4a0697cbc0be613156a818` (not U591)
- U643 cancelIdleCallback — `1799286fc98b097e57316eb7dd3d1887bb16fce2` (not U584)
- U644 transferControlToOffscreen — `2b8e80b7092e694dda5b25351a49658ebdeb27b0`
- U645 visualViewport.offsetLeft — `7a2ac95bf447f4733a9936be4791f738fb20d93b` (not U602)
- U649 permissions.query — `03ef3f8f53f962feee12e1f787412064c7852bdf`

U635, U636, U638, U639, U641, U642, and U646–U648 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M634-01, M637-01, M640-01, M643-01 through M645-01, and M649-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`visualViewport.offsetTop`, `postMessage`, `AudioContext`, `performance.clearResourceTimings`, `window.navigation`, `SpeechRecognition`. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
