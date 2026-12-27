# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 12:34 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U871, trust START_HERE.

## Just finished

U864–U871. Do not redo U244–U871. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U864 history.state — `a9b2adffc56dac7ef9aa13503d524c1305de6327` (not U859)
- U865 window.opener — `6d35ec95702700277d339da2b0aa1463f8c86357` (not U731)
- U866 window.parent — `ae626c2bf59cfad34c65880c77e1b8fedae015f5` (not U865)
- U867 document.createAttributeNS — `91fc9566f93398c69c45fe92169631cb1ead8011` (not U863 or U838)
- U868 querySelector — `e0a1d6683bccd768216fc5923eb8c6d642f18972`
- U869 scrollIntoView — `74bcc6134d115230824616e6904b6cb70a19813d`
- U870 CustomEvent — `17929e14440e6328c0f8eec9f4c0e10ed7e33470`
- U871 dispatchEvent — `d8aded43febf024b883b9d7e18aff41b4ecb4cac` (not U870)

Tests/CI NOT RUN. Issue #1 OPEN. M864-01 through M871-01 owner-gated.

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
