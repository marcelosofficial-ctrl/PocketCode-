# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 13:22 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U919, trust START_HERE.

## Just finished

U912–U919. Do not redo U244–U919. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U912 appendChild — `95a5b32a2296058bc3c79080c156e8e257ad62fa` (not U910/U911)
- U913 removeChild — `006f4a1bac85f565717a2d9648b4563a1e5fda82` (not U912)
- U914 replaceChild — `beabc62eef2d811ed9b01202aa8fa3c1c4e283a7` (not U912/U913)
- U915 insertBefore — `6c3973ab00c3fe2ebc1f46cd3916d95b92f4b51c` (not U912)
- U916 hasChildNodes — `a0f1c66c9ac84a0cf2a897c847a1f0c64c1cd392` (not U910/U911 or U912–U915)
- U917 isEqualNode — `af52e8234ac59eb08d868f7f783a38f1042a6cbd` (not U918)
- U918 isSameNode — `f7c875a2c948dfcb157a1d1e71d4dea3bbd0706a` (not U917)
- U919 compareDocumentPosition — `b568921f7392c63e79171bd72c8939a29bdb0f35` (not U917/U918)

Tests/CI NOT RUN. Issue #1 OPEN. M912-01 through M919-01 owner-gated.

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
