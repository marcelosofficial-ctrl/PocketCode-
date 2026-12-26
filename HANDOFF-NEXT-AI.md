# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:19 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U429, trust START_HERE.

## Just finished

U424–U429. Do not redo U244–U429. Do not redo `window.opener` (U353).

- U424 document.hasFocus — `b0bc11e5530520214e2aa66fb9d47e0581cd9fad`
- U425 window.print — `13ed0d3888394b51fbe07d03f6b9b0337fae9f8b`
- U426 window.find — `48fd32d3569d42a75f90bf60ab17d59e32238481`
- U427 requestFullscreen — `653917ea85d75422954a4ba8db41da36810aef1a` (not U418 fullscreenElement)
- U428 showOpenFilePicker — `e5a0723c03cfc3fd595c64f3ca0453a9371dfc7d`
- U429 showSaveFilePicker — `1f124ca2fc54f91fb89cdfb3281a0ca6da9eea58`

Tests/CI NOT RUN. Issue #1 OPEN. M424-01 through M429-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`requestPointerLock`, `exitFullscreen`, `exitPointerLock`, `document.visibilityState`, `visibilitychange`, `requestPictureInPicture`. Also absent and not units: `showDirectoryPicker`, `createWritable`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
