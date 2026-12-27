# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 23:40 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U822, trust START_HERE.

## Just finished

U818–U822. Do not redo U244–U822. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U818 document.scripts — `54e3626b3ef309d47e03db4a3b26063ee0044ff3` (not U817)
- U819 document.styleSheets — `64b069dab4c744a955ce63d652b2747110bc62da` (not U818)
- U820 document.anchors — `5716ad7da651a32350ef383d72a47c5f21618789` (not U819)
- U821 performance.getEntries — `3372720d8f7a49b949f064dcc5978c33d5c2a4e0` (not U808)
- U822 performance.mark — `edd90e7b3bc3a9da14f14f754dbd50e0b7766ba2` (not U821)

Tests/CI NOT RUN. Issue #1 OPEN. M818-01 through M822-01 owner-gated.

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
