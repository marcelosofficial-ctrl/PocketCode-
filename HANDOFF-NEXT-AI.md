# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 12:56 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U887, trust START_HERE.

## Just finished

U880–U887. Do not redo U244–U887. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U880 blur — `0a99de962670d4d46df830e5e5c3fdb116934927` (not U879)
- U881 getElementsByTagName — `1a0472349565d19864d3e25234e4e75779fc2e8a` (not U874 or U873)
- U882 matches — `51e34475c67068becb376bab3df241fcd73e3e8e` (not U868)
- U883 contains — `e6d7879c616a9b4749d23c380a20808856883381`
- U884 window.frameElement — `93157268a6839fcf16ea1d9e866b503dc34aeaa5` (not U872 or U866)
- U885 addEventListener — `20b9b0577b79f5aa012f8db27d9dd0af937d1c3b` (not U878 or U871)
- U886 Range — `e08585fc4cbb363b7698531ac1a07e467ef1f796` (not U857)
- U887 getElementsByClassName — `bd5590b709b0799c208e968113a42cb649640012` (not U881 or U875)

Tests/CI NOT RUN. Issue #1 OPEN. M880-01 through M887-01 owner-gated.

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
