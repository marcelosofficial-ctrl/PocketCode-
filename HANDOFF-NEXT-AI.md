# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 01:18 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U570, trust START_HERE.

## Just finished

U564, U567, U568, U569, and U570. Do not redo U244–U570. Do not create another platform, vendor, queueMicrotask, window.frames, keyboard, fullscreenElement, pointerLockElement, or onLine file.

- U564 moveBy — `3d2986a25dc244b62996c76fc1ba0a75220f87af` (not U546, not U553)
- U567 screen.colorDepth — `a0fb313608f2b27b18653630c8e2fd9ba64a8a54` (not U528)
- U568 navigator.maxTouchPoints — `e52a2c1d29c4795454f301be4262a28bdea82e73` (not U523)
- U569 getGamepads — `da6c42e67c9e96e4284626af4612708b827f2df8`
- U570 customElements.get — `b27ff030d1d5d9b88a12b589f1c74330b4b46ae9` (not U556)

U565, U566, and U571 were not issued. Those filenames already belonged to older units. U558–U563 were left unused because the previous handoff had queued `performance.getEntriesByType`, `document.fonts.ready`, and `navigator.onLine`. The onLine file already exists. Do not create another.

Tests/CI NOT RUN. Issue #1 OPEN. M564-01 and M567-01 through M570-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`screen.pixelDepth`, `customElements.define`, `requestAnimationFrame`, `navigator.windowControlsOverlay`, `createDocumentFragment`, `document.compatMode`. `indexedDB` is already forbidden. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
