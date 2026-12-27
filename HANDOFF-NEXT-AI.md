# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 11:55 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U848, trust START_HERE.

## Just finished

U843–U848. Do not redo U244–U848. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U843 cancelIdleCallback — `49a5cdb4a23fc778e7d41c8256999b95592db5a6` (not U841)
- U844 requestAnimationFrame — `66189e28095eeae9c540e58070e677633f6c8e80`
- U845 MutationObserver — `ef2286c4d0e7354d4f8a873c9dbec47fed44d48e`
- U846 IntersectionObserver — `3e9817924f2f282afda1cbd016a038745fe525fe` (not U845)
- U847 crypto.randomUUID — `a95c8477a0275bfeb9d7339b0f30932b09ef559c` (not U725 or U727)
- U848 TextEncoder — `81d40543802d5a6c63bc479852b5a2ce9dee56e4`

Tests/CI NOT RUN. Issue #1 OPEN. M843-01 through M848-01 owner-gated.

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
