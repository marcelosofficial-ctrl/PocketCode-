# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 22:50 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U792, trust START_HERE.

## Just finished

U788–U792. Do not redo U244–U792. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U788 pageXOffset — `92207c9c470e5ddfac80b3dc6e3fecaa12c7d6a6` (not U784)
- U789 pageYOffset — `6b3430d6673cd91b1daa2fd60b6d2be03038a22a` (not U788)
- U790 screenLeft — `5043ec2411ca617607b8a63260e606eaeaf30d75` (not U786)
- U791 screenTop — `5ae7c30411b23efc6abe6ad9309d7faa8461ef03` (not U790)
- U792 visualViewport — `e26aebbf5bf7fae39c42b3701e4e457b304f4437`

Tests/CI NOT RUN. Issue #1 OPEN. M788-01 through M792-01 owner-gated.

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
