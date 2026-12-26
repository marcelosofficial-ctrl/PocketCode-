# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 03:04 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U693, trust START_HERE.

## Just finished

U676, U677, U684, and U686–U693. Do not redo U244–U693. Do not create another scheduler.yield, location.assign, CSS.highlights, navigator.serial, location.replace, navigator.hid, or parseHTMLUnsafe file.

- U676 PublicKeyCredential — `15c0e5ff5a95593673c5702af047f190a1588a79` (not U670)
- U677 PaymentResponse — `dc2a6c657aabd46e3b582867bee54fe6f870a6bd` (not U669)
- U684 FaceDetector — `87127506dcc0136dc142af0765fb6a8a698491c1` (not U674)
- U686 OTPCredential — `ed2b49c992efe68b3566a6fad9abb591e99c057f` (not U676)
- U687 orientation.lock — `957c601ba6d78470b30bc5edb03719b7b6c82cfe`
- U688 paintWorklet — `c62aa2949f1d51eaf533e4efaa8e6ee370c87c94` (not U667; not the `Worker(` ban)
- U689 ImageCapture — `86cdac3999f8dabacd78073c53996b81190e19f4` (not U640)
- U690 FileSystemObserver — `b89623c4ee1f4aa844b543639e10c87c51e1b59d`
- U691 ScrollTimeline — `1042972ef8baa3cab026c216781511a1eb588994` (not U551)
- U692 computedStyleMap — `2cf7664c5ada648fb51ea2f9d3f566c27754d18c`
- U693 traverseTo — `d0eff28d66398f7b3c4d936dbbeca6890ea5839a` (not U654)

U678–U683 and U685 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M676-01, M677-01, M684-01, and M686-01 through M693-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

`FORBIDDEN_SCRIPT` already names `fetch(`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `indexedDB`, `localStorage`, `sessionStorage`, `serviceWorker`, `eval(`, `new Function`, `importScripts(`, `Worker(`, `SharedWorker(`, `import(`, clipboard read, drop listeners, `sendBeacon(`, `WebTransport`, `RTCPeerConnection`, `FileReader`, `.arrayBuffer(`, `.stream(`, `.text(`, `innerHTML`, `outerHTML`, `insertAdjacentHTML(`, and `document.write(`. Do not write a new unit that only restates those bans. `Worker(` does not match `paintWorklet` or `AudioWorklet`. `\bfetch\s*\(` does not match `fetchLater(`.

## Next, already confirmed absent

`layoutWorklet`, `ViewTimeline`, `orientation.unlock`, `getComputedStyle`, `history.back`, `IdentityCredential`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
