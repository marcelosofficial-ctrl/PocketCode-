# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 23:45 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U827, trust START_HERE.

## Just finished

U823–U827. Do not redo U244–U827. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U823 performance.measure — `734c16cc8996b616b2385584ca996eecafee9132` (not U822)
- U824 performance.clearMarks — `1746572fe8d90391fffedc8b714c6416db279a08` (not U823)
- U825 performance.clearMeasures — `d675f1612648a588eae09bf0b85a37fdd2e52a84` (not U824)
- U826 navigator.userActivation — `aba3147887efacd24d2624640cd633a8daf1e26f`
- U827 document.currentScript — `9541eed5ad056c2705e5c5aceef0c68454b00144` (not U818)

Tests/CI NOT RUN. Issue #1 OPEN. M823-01 through M827-01 owner-gated.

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
