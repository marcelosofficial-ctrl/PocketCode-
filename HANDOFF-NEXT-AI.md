# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 00:15 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U842, trust START_HERE.

## Just finished

U838–U842. Do not redo U244–U842. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U838 document.createElementNS — `21e85b56e4e4ebaaa5fa315b38f3af91cc3e3287`
- U839 document.createTextNode — `9d1f57db64da7440a4bc09c4c14be1d0cb84282f` (not U838)
- U840 document.createComment — `092d5d743f0c42fbb007b0fa34362733abf70e54` (not U839)
- U841 requestIdleCallback — `2a6111373ca5aeec896a13ab425328ecccfd6781` (not U707)
- U842 performance.timing — `ad9a8f35cea2476c02d3924c7c15fec61175727b` (not U808)

Tests/CI NOT RUN. Issue #1 OPEN. M838-01 through M842-01 owner-gated.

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
