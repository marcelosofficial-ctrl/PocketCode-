# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 00:00 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U489, trust START_HERE.

## Just finished

U484–U489. Do not redo U244–U489. Do not redo U301 MessageChannel, U353 window.opener, U389 execCommand, or the existing BroadcastChannel, window.parent, window.top, designMode, Notification, and requestIdleCallback files.

- U484 queryCommandState — `b84e75e750083d896ba7450fdef4024e3d88f955` (not U471)
- U485 scheduler.postTask — `c562b6786a9a17c090f070cf74327ea61dd23f3f`
- U486 navigator.userActivation — `c0381ebdadb550c09b0a2d00fd8219996f8e2216`
- U487 isSecureContext — `a8d7fc74d85db490b656f92c6fdde562e260cd8f`
- U488 hardwareConcurrency — `947b77bddb7d67d3aeb5ab79a51896465a7830c0`
- U489 queryCommandEnabled — `86e786fbf7d911227b2e70fbe382451ed4848466` (not U484)

Tests/CI NOT RUN. Issue #1 OPEN. M484-01 through M489-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`queryCommandIndeterm`, or other editing APIs. Do not write another designMode, Notification, or requestIdleCallback file. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
