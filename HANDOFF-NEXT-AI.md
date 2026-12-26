# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 22:28 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U399, trust START_HERE.
- Resume: `AI_COLLAB/START_HERE_AI.md`, `STATE.md`, `INDEX.md`, `CHECKPOINT.md`.

## Just finished

U394–U399. Do not redo U244–U399.

- U394 Periodic Background Sync — `5b0b5606f30e0080f833a38ca3043f5af1f1498b`
- U395 document.forms — `531a6c03808b16565308f6ef0efef3c239cc5431`
- U396 toolbar / menubar / locationbar — `770ce80f2fd4b855138290bc3e887d6078a26b57` (not U381 statusbar)
- U397 requestVideoFrameCallback — `dc5f38baa9c4915121731ecf3fb09c02c57c365b` (not U384)
- U398 scheduler.yield — `b7b9c05309238b8d506c509a4cc0e8a8946d0f33`
- U399 getSelection — `87ef048334b2adda5197914a298c94ed3fe6f237`

Tests/CI NOT RUN. Issue #1 OPEN. M394-01 through M399-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`location.reload`, `location.replace`, `getComputedStyle`, `matchMedia`, `visualViewport`, `setHTMLUnsafe`, `deviceMemory`, `originAgentCluster`. Also absent, not yet units: `<form`, `selectionStart`, `personalbar`, `scrollbars`, `document.prerendering`, `document.wasDiscarded`, `fullscreenElement`, `pointerLockElement`, `getAnimations`, `CSS.paintWorklet`, `FontFace`, `checkVisibility`, `navigation.canGoBack`, `document.timeline`. Re-scan before writing.

Older index commits: `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d` (through U381), `6f641b0a136d561ae61ad28e2226a5e64466a31c` (through U387), `370c3f3c9513e674fec89a2aa117eee28fc4c9b1` (through U393).

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
