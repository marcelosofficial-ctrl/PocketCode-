# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 22:40 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U787, trust START_HERE.

## Just finished

U783–U787. Do not redo U244–U787. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U783 pixelDepth — `1b5a33d6e7e9e518d80fffc517737c691ee3bbbc` (not U782)
- U784 scrollX — `829acfcaae88fd6b0a1ccd8f1f4c52f035da8f6e`
- U785 scrollY — `5132c9ec5ceb3c0a70c536228b67baa8e92beb95` (not U784)
- U786 screenX — `944cfab388bf4ae6f3230f4818ff873b0596096a`
- U787 screenY — `0cfcab15ce2e5b1ada32f14d876b56fc129fffaa` (not U786)

Tests/CI NOT RUN. Issue #1 OPEN. M783-01 through M787-01 owner-gated.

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
