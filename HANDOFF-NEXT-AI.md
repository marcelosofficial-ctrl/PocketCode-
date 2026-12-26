# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:43 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U465, trust START_HERE.

## Just finished

U454–U458, U460, and U465. Do not redo U244–U465. Do not redo U301 MessageChannel, U353 window.opener, or the existing BroadcastChannel, window.parent, window.top, and designMode files.

- U454 storage.estimate — `529d5b914bd1dcb34b58e9eec08a921a865644e9` (indexedDB ban is not this method)
- U455 storage.persist — `f7f0199ca5cae410e187c638102fa1f6745b99f9`
- U456 importNode — `12d73835aa7423e9d78956afcc9254b3c494c809`
- U457 moveBefore — `055d3213bfb668d3cece4a38b5c0edff1d2fffbb` (replaceChildren stays required)
- U458 webkitdirectory — `f81218655ae7de6ef018f57d70397ac0e2517c2f` (not U435)
- U460 postMessage — `8540e459a4065c175e31e1ea1fe973d80e7db43a`
- U465 contentWindow — `1a9cb0ec7fe92d73efd2570ed5834174ae53b1bd`

U459, U461, U462, U463, and U464 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M454-01 through M458-01, M460-01, and M465-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`startViewTransition`, `getCoalescedEvents`, `scrollIntoView`, `getBoundingClientRect`, `document.cookie`. `indexedDB` is already forbidden. Do not audit it as absent. A follow-up found no `<iframe` in the preview. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
