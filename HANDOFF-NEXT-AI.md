# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 23:05 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U417, trust START_HERE.

## Just finished

U412–U417. Do not redo U244–U417.

- U412 createContextualFragment — `415d2f13b4c43b2e0e40dec997b17ad8cd407e3f`
- U413 document.open — `d4bfc77187ade9c18cfce6fe07ac8c384795dad4` (`document.write` is already banned; `document.close` is absent and not its own unit)
- U414 document.evaluate — `256e2b379faf0f0924cc47a31103fa9fde7c3a46`
- U415 outerText — `a83b351c44d8e94c699bdac8edffd183918856ff` (`innerText` not scanned)
- U416 document.prerendering — `f6d75fa7273cd9f8bfc76afef13cb0f7c6d3183d`
- U417 XMLSerializer — `e88cdde34f9e8220491d02292d83e6fafa331339`

Canonical U411 DOMParser remains `16bd309f977233167a0fee19f30961450a1a43a6` in `CHATGPT_G2_MOBILE_PREVIEW_DOMPARSER_AUDIT_20261225.md`. The other filename `CHATGPT_G2_MOBILE_PREVIEW_DOM_PARSER_AUDIT_20261225.md` is only a pointer.

`replaceChildren` is used: `fileList.replaceChildren()` in the preview, and the checker requires it. Do not audit it as absent.

Tests/CI NOT RUN. Issue #1 OPEN. M412-01 through M417-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`fullscreenElement`, `pointerLockElement`, `document.wasDiscarded`. Re-scan before writing. Do not redo U406–U411 from the other chat.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
