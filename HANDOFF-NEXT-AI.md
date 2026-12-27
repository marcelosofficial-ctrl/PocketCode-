# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 23:50 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U832, trust START_HERE.

## Just finished

U828–U832. Do not redo U244–U832. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U828 performance.getEntriesByType — `be7df89d7ef004c85666a6ff6b504f2848840c68` (not U821)
- U829 performance.getEntriesByName — `20613f78e8435b169245217ed19e1bde19842744` (not U828)
- U830 navigator.permissions — `0f52acd3f73030242baf8cf23ea0f4250a1fd60f` (not U738)
- U831 document.adoptNode — `bccd4f10b457eaa9303998880398cd5ccc18db0a`
- U832 structuredClone — `0cfe48e504e54f243892be9efd3f766f6320e326`

Tests/CI NOT RUN. Issue #1 OPEN. M828-01 through M832-01 owner-gated.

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
