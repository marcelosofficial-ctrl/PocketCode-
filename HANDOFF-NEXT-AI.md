# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 14:28 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U975, trust START_HERE.

## Just finished

U968–U975. Do not redo U244–U975. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U968 attributes — `975a033181e6d7a69b6bb2fe4e1bd4a9042f512c` (not U966/U944)
- U969 createTextNode — `2afb492914a4b924a702a0d50c8209f3808ccf93` (not U838/U956)
- U970 scrollIntoViewIfNeeded — `10927a57df6f1bb8ea60be24d283c53e0b1aeec9` (not prior scrollIntoView)
- U971 classList — `8dede73592fd3c685f0447e3b40103a4a8cc4cbc` (not prior className)
- U972 getAnimations — `0b786f422419298f1c5c37a7cdd808380d0228bd` (not worklet notes)
- U973 before — `e32d3f222962bafcc3609b78de8c6d411b667e9f` (not prior insertBefore)
- U974 after — `c702973fc39f6d62d526d19cca1595dc37191f99` (not U973)
- U975 animate — `ecc19eb171a4656895f8e99274316dbd89868295` (not U972)

Tests/CI NOT RUN. Issue #1 OPEN. M968-01 through M975-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

`FORBIDDEN_SCRIPT` already names `fetch(`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `indexedDB`, `localStorage`, `sessionStorage`, `serviceWorker`, `eval(`, `new Function`, `importScripts(`, `Worker(`, `SharedWorker(`, `import(`, clipboard read, drop listeners, `sendBeacon(`, `WebTransport`, `RTCPeerConnection`, `FileReader`, `.arrayBuffer(`, `.stream(`, `.text(`, `innerHTML`, `outerHTML`, `insertAdjacentHTML(`, and `document.write(`. Do not write a new unit that only restates those bans. `Worker(` does not match `layoutWorklet`, `paintWorklet`, or `animationWorklet`. `\bfetch\s*\(` does not match `fetchLater(`.

## Next, re-scan before writing

Further absent APIs not previously unitized. Confirm absence and no existing unit file before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
