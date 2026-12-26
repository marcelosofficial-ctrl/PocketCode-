# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:40 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U453, trust START_HERE.

## Just finished

U448–U453. Do not redo U244–U453. Do not redo `window.opener` (U353).

- U448 leavepictureinpicture — `6e48040bc04b38abaa1eea481966ec9f04e04a54` (not U447)
- U449 setPointerCapture — `43ef1f025b83c8b973df52b7c1f299b17bd33020` (not U430)
- U450 releasePointerCapture — `5c4027e595e03db1349ae722baaaf13be93eceda` (not U449)
- U451 requestStorageAccess — `b882cda03b75974f7c90a0699e0138ce809e49d5` (not U441)
- U452 navigator.storage — `d50477a0565c7f540d57a306a13735af87ae0ac5`
- U453 launchQueue — `e977db2e7c2fe0cf955235f74d0330e3c21a691a` (not U428/U429)

Tests/CI NOT RUN. Issue #1 OPEN. M448-01 through M453-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`storage.estimate`, `storage.persist`, `importNode`, `moveBefore`, `webkitdirectory`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
