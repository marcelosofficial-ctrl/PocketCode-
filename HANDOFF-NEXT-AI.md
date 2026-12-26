# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 00:43 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U524, trust START_HERE.

## Just finished

U516, U518, and U521–U524. Do not redo U244–U524. Do not create another keyboard, fullscreenElement, pointerLockElement, or onLine file.

- U516 crypto.randomUUID — `989221694b2bf6079fb90014a0d82d13de5ff7e8` (not U507)
- U518 navigator.vibrate — `955ff0f96094d6a33bf70c8966c462f2f57ba553` (not U514)
- U521 performance.now — `2b3abff7d87276ff9a0781bae51c9bb952d14079` (not performance.mark)
- U522 caretPositionFromPoint — `b82fd95cb7ce15dc9c526f199794fbf4b476a0e1` (not U478)
- U523 getPredictedEvents — `e0fecf578814bfca097d34632551a8585a93daf5` (not U467)
- U524 document.readyState — `bd687db94a0f51c1847a35dfd4b4bc2813ddab61`

U517, U519, U520, and U525 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M516-01, M518-01, and M521-01 through M524-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`performance.mark`, `navigator.language`, `devicePixelRatio`, `createTreeWalker`, `compareDocumentPosition`, `TextEncoder`. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
