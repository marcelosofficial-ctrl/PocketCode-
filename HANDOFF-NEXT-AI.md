# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 13:14 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U911, trust START_HERE.

## Just finished

U904–U911. Do not redo U244–U911. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U904 parentNode — `faca1f030146d240540b3c7c5ef5fd77385e45a2` (not U866/U872/U884)
- U905 parentElement — `b306f660cbf32bb4155cc59bdd14e819c895540f` (not U904)
- U906 nextSibling — `7a00ee124e61aba9535e3f0bb8ee16110c51e57b` (not U904/U905)
- U907 previousSibling — `23e20d466b9b6237dfbb42552b64c05b36716ab5` (not U906)
- U908 firstChild — `dcb13a31e71850edb996481a4c4d57e62ad1c92d` (not U904/U906/U907)
- U909 lastChild — `fc3052309bd6a262103c2d113a9c3ffd28d70d76` (not U908)
- U910 childNodes — `2d717e0af363d870f6d0b079ecb9b58a6957973b` (not U908/U909)
- U911 children — `06881c263406bf9e2949624d83e4df479acdf2be` (not U910)

Tests/CI NOT RUN. Issue #1 OPEN. M904-01 through M911-01 owner-gated.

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
