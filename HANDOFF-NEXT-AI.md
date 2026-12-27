# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 14:54 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U999, trust START_HERE.

## Just finished

U992–U999. Do not redo U244–U999. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U992 prepend — `1f80029b55b34bf858a7fffd895808b23274e589` (not U991)
- U993 replaceChildren — `d56cac4cda3e445e3fd42baadd0da5652144dd02` (not prior replaceChild)
- U994 replaceWith — `c0f0a062f7f8a63f89d9b78df5b5b0ca6a4055e3` (not prior replaceChild)
- U995 getBoundingClientRect — `0f5462124372bd9e45a1a9be372533ffddb40e1d` (not U851)
- U996 scrollIntoView — `cf4dbf89bdc4ddbb6f279cb3ce0520797443877d` (not U970)
- U997 id — `10b00f63873d696e6edb356b30da9146e33e6807` (not U979)
- U998 select — `55df5e6c7cdc295d4837605e4e2fe9e8c1f557f5` (not U989)
- U999 setSelectionRange — `a50e4007e000998ca642a1e91bc4ee730a0674db` (not U998)

Tests/CI NOT RUN. Issue #1 OPEN. M992-01 through M999-01 owner-gated.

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
