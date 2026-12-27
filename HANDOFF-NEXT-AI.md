# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 23:25 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U812, trust START_HERE.

## Just finished

U808–U812. Do not redo U244–U812. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U808 performance.now — `8568b0640efba18be8674b6667f44ecb14a68e01`
- U809 performance.timeOrigin — `6fc56a5416268cdccfa23b043f528ec5019d9542` (not U808)
- U810 navigator.doNotTrack — `9c3dbb9aa0c8b27d3e268966b128f86da34c52eb` (not U762)
- U811 document.baseURI — `5de0c9f64dc3a293f1ac834a0f2ab5ff8136c2c3` (not U804)
- U812 document.documentElement — `483b2e23f95b544ee84a2a9a515ee0ab747d1d2a` (not U811)

Tests/CI NOT RUN. Issue #1 OPEN. M808-01 through M812-01 owner-gated.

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
