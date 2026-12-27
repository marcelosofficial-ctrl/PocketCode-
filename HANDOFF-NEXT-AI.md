# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 00:05 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U837, trust START_HERE.

## Just finished

U833–U837. Do not redo U244–U837. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U833 document.importNode — `c769f9226540c4a035890cc067a49dc968111217` (not U831)
- U834 document.createDocumentFragment — `4483611a74804f927b88a0aa853504cc3549598a` (not U833)
- U835 queueMicrotask — `deb66cc11d244784d97e07138e90a84bc3960a10` (not U707)
- U836 performance.navigation — `96e23fbf68d3ba2b7e7ce85d8cdf1f3ac0727b76` (not U821)
- U837 navigator.storage — `bc36068c1dd537c7892d6fcaa04db1c13f14f293` (not U755)

Tests/CI NOT RUN. Issue #1 OPEN. M833-01 through M837-01 owner-gated.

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
