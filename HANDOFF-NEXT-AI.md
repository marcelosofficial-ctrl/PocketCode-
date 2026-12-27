# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 14:36 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U983, trust START_HERE.

## Just finished

U976–U983. Do not redo U244–U983. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U976 getRootNode — `6894c962230b9f0a99ea28c86a675fba0c81e096` (not U904/U927)
- U977 shadowRoot — `e4f24f1b1a706ddb76ebba7d2c3c40e2d9550258` (not U976)
- U978 attachShadow — `0e29df0dad1cc4dda6ff988991ac84c84a248e29` (not U977)
- U979 getElementById — `201158b073d8c3474f3c51b3afe4c4c419bddd93` (not prior querySelector)
- U980 getElementsByClassName — `622a99e4366b568e5abd83bf04751fa534dd1843` (not U962/U959)
- U981 querySelector — `85769823abd588e6a1ec99749475409e8f816bbe` (not U882/U877)
- U982 querySelectorAll — `99edf4ae8128c63fbddce971fa71e59d505c18e4` (not U981)
- U983 assignedNodes — `8960048702461ae1228d5459445883fea14ba175` (not U977/U978)

Tests/CI NOT RUN. Issue #1 OPEN. M976-01 through M983-01 owner-gated.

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
