# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 13:53 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U943, trust START_HERE.

## Just finished

U936–U943. Do not redo U244–U943. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U936 scrollLeft — `91589d92e9a7d1c3ca7fbd4de58ebc66080f3348` (not U934/U928)
- U937 scrollTop — `da52094ee519a5ff937ed1ae929d6e93ce3f9cbd` (not U936/U935/U929)
- U938 scrollTo — `bfb0072d701913407ebde857f27a6bc454eb5322` (not U936/U937)
- U939 scrollBy — `1a78d2eb87b1b3730abe107dc1faf82cb906387c` (not U938)
- U940 offsetParent — `1cea72b1b38b6ff7e81fd4d3e3aa0b3ef533d2fb` (not U934/U935)
- U941 getClientRects — `b494ca9c4511f641d8e9c05a62a73012f5c13261` (not U861)
- U942 lookupPrefix — `5edde936d410e878150ff4eb6a51ee7efc7a7888` (not U925)
- U943 prefix — `cfe7d801745ee687a812c3ea840769ae297f10c1` (not U926/U942)

Tests/CI NOT RUN. Issue #1 OPEN. M936-01 through M943-01 owner-gated.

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
