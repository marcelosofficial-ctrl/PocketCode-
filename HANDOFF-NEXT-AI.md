# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 13:06 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U895, trust START_HERE.

## Just finished

U888–U895. Do not redo U244–U895. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U888 click — `db291421df9d047c37e768c797b7a20ea26a0e92` (not U885)
- U889 document.activeElement — `4f9bb47b6892729b6d17932b12b5a906dfcf91b6` (not U879 or U880)
- U890 textContent — `df169c8500d6406caceab5c6fb796874b58d70b4` (not the innerHTML ban)
- U891 document.createRange — `2ae43de03c4baabaff4cf7d42cb798e91a9df819` (not U886)
- U892 window.frames — `bd3d7e75f42c4cdce1a6ce78ad5173275ef7b670` (not U884)
- U893 nodeType — `764ab561882da2bf4543f7536a9df200994ccb15`
- U894 innerText — `4245cdd7485897cb209d466f38d6eee09c0165c8` (not U890)
- U895 Selection — `57e7efe50c8d4994522efcadcd2470abd8841772` (not U857 or U886)

Tests/CI NOT RUN. Issue #1 OPEN. M888-01 through M895-01 owner-gated.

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
