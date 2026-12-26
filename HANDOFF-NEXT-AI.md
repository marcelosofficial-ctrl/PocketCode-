# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:48 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U471, trust START_HERE.

## Just finished

U466–U471. Do not redo U244–U471. Do not redo U301 MessageChannel, U353 window.opener, or the existing BroadcastChannel, window.parent, window.top, and designMode files.

- U466 startViewTransition — `14d32cd0cc180da6af938e976087d6bb27e6b987`
- U467 getCoalescedEvents — `10e1b98a2a11b0b15a73b4102261871c37ceb98e`
- U468 scrollIntoView — `f49c21c418296e0303f4fad8a969914ae415717f`
- U469 getBoundingClientRect — `10b371639d757aecc6433807153924e8288f1611`
- U470 document.cookie — `c01f987ea7a2e58d696e16b1158cf24e3f276c36`
- U471 document.execCommand — `87240af17a05f9d2c61fc0bba7c41a5d9c9d18bd`

Tests/CI NOT RUN. Issue #1 OPEN. M466-01 through M471-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`document.designMode`, or other editing APIs. `indexedDB` is already forbidden. Do not audit it as absent. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
