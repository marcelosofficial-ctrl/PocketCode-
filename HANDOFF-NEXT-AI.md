# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 02:00 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U632, trust START_HERE.

## Just finished

U618, U621, U623, U625, U628, and U630–U632. Do not redo U244–U632. Do not create another SharedArrayBuffer, hasStorageAccess, speechSynthesis, requestStorageAccess, launchQueue, contacts, cookieStore, showDirectoryPicker, or onLine file.

- U618 getHighEntropyValues — `58cc8fd9a6141f0aaecf0eda2eaf533f841639cb` (not U513)
- U621 setAppBadge — `5a1009473156f03ac6fa369bcae22e9d05277e0e`
- U623 getScreenDetails — `6f8e84e55544cf6a8ede014ed7c69c9434ce8676` (not U567)
- U625 clearAppBadge — `5de2c4f3559630e09ac0d6bf5cac827aa636456e` (not U621)
- U628 documentPictureInPicture — `bf166b0194abc9d937d703d7ed2095a14d419f79`
- U630 clearMarks — `d8d5db82dfdaea180d58f1af99d4a1b33a042a4e` (not U526)
- U631 navigator.ink — `ed93a93a9ae0651861fbc0c4e6092f7f569903db` (not U523)
- U632 location.ancestorOrigins — `8fe1fe743330983732b1802d66ceb86688d8e5df` (not U463)

U619, U620, U622, U624, U626, U627, U629, and U633 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M618-01, M621-01, M623-01, M625-01, M628-01, and M630-01 through M632-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`performance.clearMeasures`, `showOpenFilePicker`, `showSaveFilePicker`, `requestStorageAccessFor`, `document.referrer`, `Atomics`. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
