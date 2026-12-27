# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 12:45 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U879, trust START_HERE.

## Just finished

U872–U879. Do not redo U244–U879. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U872 window.top — `06bc3ad3264df0f0174cc71559e6edcd5965a570` (not U866 or U865)
- U873 querySelectorAll — `1855582b13ade05737c7155bb5a4a975ac007f9a` (not U868)
- U874 getElementById — `85250df93606de8b66158c7aa0e1e553e33dec3f` (not U868 or U873)
- U875 classList — `a48859e4284b7819b5deb1992936b028137320d6`
- U876 dataset — `d4e438aa69d790809fa02440d6abb0f6b5d7c256`
- U877 closest — `c9bf8d4abac2777805272e292187205b0528fef3` (not U868)
- U878 removeEventListener — `31b7549216237b1e026cffca51af6ff9db66f672` (not U871)
- U879 focus — `a6124e63cec60df801bf1cac60e10e944c181d51` (not U757)

Tests/CI NOT RUN. Issue #1 OPEN. M872-01 through M879-01 owner-gated.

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
