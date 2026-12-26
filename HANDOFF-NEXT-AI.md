# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:57 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U483, trust START_HERE.

## Just finished

U472–U475, U477–U480, U482, and U483. Do not redo U244–U483. Do not redo U301 MessageChannel, U353 window.opener, U389 execCommand, or the existing BroadcastChannel, window.parent, window.top, designMode, Notification, and requestIdleCallback files.

- U472 cookieStore — `037918bd32242ce993363f462cc71227a05ad7c7` (not U470)
- U473 credentials.get — `a4281bcde05c1cae26817a3e2ab57561f195390b`
- U474 getUserMedia — `bb75bb9e85fa21b4c76eecd43b9172b66d4bfafc`
- U475 getDisplayMedia — `6b4751b432c80221eb0f5c6563a76b75e69b1016` (not U474)
- U477 showPopover — `c17741abdda5f4b993f43c56f039554f57ed3d81`
- U478 elementFromPoint — `7c43e3d1f543112a54ba32fc97df1c22c9f65ec0` (not U469)
- U479 insertBefore — `42c7ed410138bee424aba5ade990c00d57581b58`
- U480 adoptNode — `b062652c1e99b7f090e7c2b4cb91acdd78d839f1` (not U456)
- U482 structuredClone — `e5f2444bde21156b097ce890fb874b8838db1a85` (not U460)
- U483 navigator.webdriver — `a78c6db3d4995a90f57b2154c0f787be99ba5ef5`

U476 and U481 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. The new M-proposals are owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`queryCommandState`, `scheduler.postTask`, `navigator.userActivation`, `isSecureContext`, `hardwareConcurrency`. Do not write another designMode, Notification, or requestIdleCallback file. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
