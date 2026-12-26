# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 22:05 America/Recife (UTC-3). For any future Grok, ChatGPT, Claude, or other assistant. This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Active working branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. Do not trust this file if START_HERE names a unit past U387.
- Resume files: `AI_COLLAB/START_HERE_AI.md`, `STATE.md`, `INDEX.md`, `CHECKPOINT.md`.

## Current unit

U382–U387 are complete. Do not redo U244–U387.

- U382 `setInterval` — `754b35ab8cba4cafc182a9f222755bd4821f1113` (not U286 `setTimeout`)
- U383 `queueMicrotask` — `966a6209ef68777752e53dbe93cd8a9a8a539d65`
- U384 `requestAnimationFrame` — `adf7677872b5ae03eb9132d51e8d0f46ddd351f3` (not U278)
- U385 `customElements` — `13b5279fcb3ba750a256aceeb559087aeccb4408`
- U386 `attachShadow` — `d2832c9351359f1fff2eeba4c773fd4530d13ba8`
- U387 WebAssembly — `c42072af60a934e0d2ddebbb6fe8efa1677f28cb`

Tests/CI NOT RUN. Issue #1 remains OPEN. M382-01 through M387-01 remain owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`SpeechRecognition`, `execCommand`, `navigator.gpu`, `crossOriginIsolated`, `captureStream`, `history.back`, `history.go`, `periodicSync`, `document.forms`, `window.toolbar`, `window.menubar`, `window.locationbar`. Re-scan before writing. The checker rejects `inert` only on the task-status region; that is not a finished global-`inert` unit.

Older U244–U381 rows: INDEX blob `6caaafbf67fe2219f57765b39c324196a9b25d36` in commit `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d`.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
