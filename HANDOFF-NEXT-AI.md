# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 23:00 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U797, trust START_HERE.

## Just finished

U793–U797. Do not redo U244–U797. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U793 location.protocol — `0c0b4c8ba80434b110f2b30bdf2e099f1d27aa47` (not U709)
- U794 location.host — `a4493fa6c2502084b2d73f5c659e9d1c1961a284` (not U793)
- U795 location.hostname — `784c62a10340b3cf72b23752da555038087e41ff` (not U794)
- U796 location.port — `79eba1cd304a89bbb48dbf268dff3b03b0f968d2` (not U795)
- U797 location.pathname — `c7936eaa6d5af1b814d6b58b4243e0225f93710b` (not U796)

Tests/CI NOT RUN. Issue #1 OPEN. M793-01 through M797-01 owner-gated.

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
