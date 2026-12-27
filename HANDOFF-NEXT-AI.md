# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 14:03 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U951, trust START_HERE.

## Just finished

U944–U951. Do not redo U244–U951. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U944 getAttributeNode — `ed3daadb52837da6330430655e7aa58a5e953753` (not U899)
- U945 setAttributeNode — `32ab97f8dae75121e340470ec9daf968cb8bd221` (not U900/U944)
- U946 removeAttributeNode — `af3a02e0ac71e549c3b86aa613d15dfcf0f8847a` (not U901/U945)
- U947 getAttributeNodeNS — `9a2e96e14a4d2614d678877d6f3e5cf602fcd2b7` (not U920/U944)
- U948 setAttributeNodeNS — `bca800890d9be52a3126d04b4a0dbf712696855e` (not U921/U945/U947)
- U949 lookupNamespaceURI — `51346d30b0ab184e89db39c22813bcb0105574aa` (not U942/U925)
- U950 isDefaultNamespace — `c77a152c42c3162c52c45cfe85af73fc4a28bd28` (not U949/U925)
- U951 createEvent — `8bc4d7adb380ee1a827a5fb4c98f6c4e07606a84` (not prior event-listener units)

Tests/CI NOT RUN. Issue #1 OPEN. M944-01 through M951-01 owner-gated.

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
