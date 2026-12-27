# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 14:17 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U967, trust START_HERE.

## Just finished

U960–U967. Do not redo U244–U967. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U960 isConnected — `4b73dcb091af4e2fc3afd2186e80f32876db0617` (not U927)
- U961 specified — `acf6bfea1dbb3b418e159d55bbc6cd1901d40e30` (not U944)
- U962 getElementsByTagNameNS — `6d3664978e1fe9964820c75a0555842bd38c5750` (not prior getElementsByTagName)
- U963 createAttribute — `2d56712853269fbf3cf1f74450c5350bb851dbff` (not U945)
- U964 createAttributeNS — `fa4ef226b3b02767bcfd7275d129541040ab6550` (not U963/U948)
- U965 toggleAttribute — `0ea2815a74a5750e3df7a4c61602bb18b2cf971e` (not U900/U901)
- U966 getAttributeNames — `0dc34390dd631dd4d00e5b7e06f996b7aa96c1dd` (not U899)
- U967 hasAttributes — `3a6b4e9b693135d559adcf6153b689aea3976e8e` (not U902)

Tests/CI NOT RUN. Issue #1 OPEN. M960-01 through M967-01 owner-gated.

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
