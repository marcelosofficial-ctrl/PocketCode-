# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:10 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U423, trust START_HERE.

## Just finished

U418–U423. Do not redo U244–U423.

- U418 fullscreenElement — `c49af191c1378e0a9a141e1d545e3883588265b9`
- U419 pointerLockElement — `6ec00651ff91ff1f8a4026a2612571c712234360`
- U420 document.wasDiscarded — `a0bee4a1551031c9c2317dc4f5e7d7cea9eb2ae1`
- U421 document.close — `1692ee43ded5114af39804f2e6d26f308bcbd5e9` (not the document.write ban)
- U422 innerText — `55caa0aefe843f25dd73912c77721df9afdc543f` (not U415 outerText)
- U423 pictureInPictureElement — `4d29a603d28b0eb984378ca5166fc5c4fd93d53c`

Tests/CI NOT RUN. Issue #1 OPEN. M418-01 through M423-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`requestFullscreen`, `requestPointerLock`, `document.visibilityState`, `document.exitFullscreen`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
