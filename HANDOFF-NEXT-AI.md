# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 00:54 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U537, trust START_HERE.

## Just finished

U532–U537. Do not redo U244–U537. Do not create another keyboard, fullscreenElement, pointerLockElement, or onLine file.

- U532 performance.measure — `d009bdd2d4e1ee56fa1b55758180e215631365fc` (not U526)
- U533 navigator.languages — `51973d2b9a24a522f42434867304663b9ed93f87` (not U527)
- U534 TextDecoder — `bc04280e5e020948515717fdf083b1f19e0f1c01` (not U531)
- U535 performance.getEntries — `fea53aed941b331fb3cad6dc9fb0a7149ea30b03` (not U526)
- U536 document.fonts — `b2c8df0ca9fdd8e286ed26e9af0fc5f69516cd11`
- U537 navigator.connection — `d884a4eca3029e2015262f910fc55629cb75774c`

Tests/CI NOT RUN. Issue #1 OPEN. M532-01 through M537-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`performance.getEntriesByType`, `document.fonts.ready`, `navigator.onLine`. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
