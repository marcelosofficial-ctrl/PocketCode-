# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:32 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U447, trust START_HERE.

## Just finished

U442–U447. Do not redo U244–U447. Do not redo `window.opener` (U353).

- U442 fullscreenchange — `47405cc20cda73461eecd11e40c8fecb19671d95`
- U443 pointerlockchange — `a4298ea0504889a3020cc77e0392fd10a911c220`
- U444 pictureInPictureEnabled — `ad298016464649a64fb32dacb29acd420fafa097`
- U445 fullscreenerror — `421472257cce645fd33ccb980c3659f8f6d270d9`
- U446 pointerlockerror — `f6819ca04981f82cd2358901bf89e51d423df171`
- U447 enterpictureinpicture — `5e54ebb0abb528c80afcb248a7a2f912336a8967`

`CHATGPT_G2_MOBILE_PREVIEW_VISIBILITY_STATE_AUDIT_20261225.md` is a pointer. Canonical U432 is `a17ecc4934e12a05257df7eba4dcf7881a62e1d3`.

Tests/CI NOT RUN. Issue #1 OPEN. M442-01 through M447-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`leavepictureinpicture`, `setPointerCapture`, `releasePointerCapture`, `requestStorageAccess`, `navigator.storage`, `storage.estimate`, `storage.persist`, `launchQueue`, `importNode`, `moveBefore`, `webkitdirectory`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
