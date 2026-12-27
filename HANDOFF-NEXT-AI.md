# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 22:30 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U782, trust START_HERE.

## Just finished

U778–U782. Do not redo U244–U782. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U778 product — `922be4d7cd5b82d2606ff9d3a03a224e7d86789a` (not U774)
- U779 appCodeName — `96004cb5b9932dc1e584949994e2e1b59e50e8ac` (not U778)
- U780 availWidth — `ab74af94c7793a6df970d27812f2157dbc9e217d` (not U765)
- U781 availHeight — `0be67ae09ad61d9ff0969ed477ca3010134c5635` (not U780)
- U782 colorDepth — `f913ff9e7c3879353a03fbb6f88e5807fe49be21`

Tests/CI NOT RUN. Issue #1 OPEN. M778-01 through M782-01 owner-gated.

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
