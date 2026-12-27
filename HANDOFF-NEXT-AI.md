# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 12:12 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U855, trust START_HERE.

## Just finished

U849–U855. Do not redo U244–U855. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U849 cancelAnimationFrame — `a4a9b45d0528307ad4daf5eb4953c011ec20d8b7` (not U844)
- U850 ResizeObserver — `99396a9cc1bf41b86f2e3e70def37141c5ecf477` (not U845 or U846)
- U851 PerformanceObserver — `78f3c0fc1b82b61d5ea6ef87bf636013c7280aa6`
- U852 TextDecoder — `43554f29377e4d9cc7082fec210ca10034b2e151` (not U848)
- U853 performance.memory — `7325dab053083c9ee223c353b651d0e040717ae0` (not U808 or U842)
- U854 fetchLater — `04f95610b02dfec2320985cd022f3726a14aaec2` (not the fetch ban)
- U855 DOMParser — `6ed51430387659f6029f853df1d7972041b9ef88`

Tests/CI NOT RUN. Issue #1 OPEN. M849-01 through M855-01 owner-gated.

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
