# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 14:45 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U991, trust START_HERE.

## Just finished

U984–U991. Do not redo U244–U991. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U984 host — `ab485f2d925884185b7ea30c467e3d6aab1c33d3` (not U977)
- U985 assignedSlot — `a260650f2bf00809dc35be368bf11032977df50c` (not U983)
- U986 mode — `5fbe15f7d1b6931f705bd486d25b929c5a409b1d` (not U978)
- U987 cloneNode — `bec3dcfc058d7d16e2a141fa3f28f06613e3bc0d` (not U952)
- U988 createRange — `b70a1886e2f8631e6bbe930ad734732caa7aa5e7` (not prior selection)
- U989 getSelection — `095c7549bec682d337e08b14a7dff7915cd92efd` (not U988)
- U990 remove — `5ca28f16da57c75e2c3dab166d13160f6d79fc84` (not prior removeChild)
- U991 append — `ce61e68317781879932e1dace298449a9587320b` (not U912)

Tests/CI NOT RUN. Issue #1 OPEN. M984-01 through M991-01 owner-gated.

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
