# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 14:10 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U959, trust START_HERE.

## Just finished

U952–U959. Do not redo U244–U959. Do not create another getComputedStyle, setPointerCapture, or moveBefore file. matches/closest/contains already unitized (U882/U877/U883).

- U952 importNode — `480b768032ce3d8cb50ccf1e0eaf8f423cb96e95` (not prior clone/createElement)
- U953 adoptNode — `e08dc24bfbc2ccaaecc5e3c54a566d31f6d22eb7` (not U952)
- U954 createDocumentFragment — `aea7b9d95e07e8495709b4ac017cc38e48694752` (not prior createElement)
- U955 normalize — `c141097e863e55b8ab941580252aa4377d18c170` (not U924)
- U956 createComment — `ef1d879febc463ed71b85bf973df8d07335cf896` (not U838)
- U957 createCDATASection — `512bd75132d2696e08bd197f898cdb0ff5db3c06` (not U956)
- U958 createProcessingInstruction — `51cb7d03ff701ef23df9122f7c1349d0bad60eed` (not U956/U957)
- U959 getElementsByName — `c9f019f027f331a8c5159ef80a4986989aceb349` (not prior getElementsBy*)

Tests/CI NOT RUN. Issue #1 OPEN. M952-01 through M959-01 owner-gated.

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
