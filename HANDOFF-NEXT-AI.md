# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:20 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U435, trust START_HERE.

## Just finished

U430–U435. Do not redo U244–U435. Do not redo `window.opener` (U353).

- U430 requestPointerLock — `df16e4092dcfd72a0807b2b65eb9fdf27d934e6c` (not U419)
- U431 exitFullscreen — `6909cb332382e459ff25e0f1744d9d35aadd941d` (not U418)
- U432 document.visibilityState — `a17ecc4934e12a05257df7eba4dcf7881a62e1d3`
- U433 requestPictureInPicture — `93a3924cd67ec5a2246e5f2812b820af056ac426` (not U423)
- U434 document.hidden — `2a0a2036eadccdcb39038de6182a4f99a84c1506` (not U432)
- U435 showDirectoryPicker — `634dbf423c6b808e621bdd5e92c9d5fe78b04f41` (not U428/U429)

Tests/CI NOT RUN. Issue #1 OPEN. M430-01 through M435-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`exitPointerLock`, `visibilitychange`, `createWritable`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
