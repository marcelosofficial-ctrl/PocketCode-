# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 13:31 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U927, trust START_HERE.

## Just finished

U920–U927. Do not redo U244–U927. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U920 getAttributeNS — `dc63f4764ad00e12681ca50bc8db12cd16f0f28f` (not U899)
- U921 setAttributeNS — `bce5ec72d540bc07b72a5995bc017a162cd5e3fe` (not U900/U920)
- U922 removeAttributeNS — `ce30e6e15f324f5a57c6a7530bab230d6255a0f2` (not U901/U921)
- U923 hasAttributeNS — `86690425fa5e1805f089db5f21b771fb1d26fde0` (not U902 or U920–U922)
- U924 nodeValue — `400135dcaefb7c641f43820b58cf57eccbbc37cf` (not U890/U894)
- U925 namespaceURI — `b1847f8c382a1284a0aa818dfcf221f2be8bbeb7` (not U867/U838)
- U926 localName — `94f9ee2f2b785749b55952babc773af75de37fec` (not U897/U898)
- U927 ownerDocument — `69a464ba95d2ea240bb8146468341107764c908a` (not U812/U860)

Tests/CI NOT RUN. Issue #1 OPEN. M920-01 through M927-01 owner-gated.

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
