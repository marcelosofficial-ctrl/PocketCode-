# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 02:44 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U674, trust START_HERE.

## Just finished

U666 through U674. Do not redo U244–U674. Do not create another scheduler.postTask file.

- U666 pageLeft — `b28f6402e2c99971f904c66ea78f9d22bf6663bc` (not U662)
- U667 AudioWorklet — `5f0a5a91cc3e6501d9cabf767e1bb42dd6bd6c1a` (not U652; not the `Worker(` ban)
- U668 cancelVideoFrameCallback — `0d6ed92485a0a039f84424d6216b9c499d8e3431` (not U584)
- U669 PaymentRequest — `22ca16a3373c5e0ca7ee0a7282e32e4e8e882815`
- U670 navigator.credentials — `ed556a152c453699819695d74acad6a20f2378e0` (not U649)
- U671 history.pushState — `2b91b497e46599a8a92e0526123d5f55a9ac5ae1` (not U654)
- U672 history.replaceState — `c6488b5988c9f757b15d13113a29d5d666ed0176` (not U671)
- U673 EyeDropper — `c2348cbe32cca90193fe3e53af65711161ca3727`
- U674 BarcodeDetector — `050875576715e7a0697de79b2b36d47c25bc756f`

U675 was not issued. That filename already belonged to an older unit.

Tests/CI NOT RUN. Issue #1 OPEN. M666-01 through M674-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

`FORBIDDEN_SCRIPT` already names `fetch(`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `indexedDB`, `localStorage`, `sessionStorage`, `serviceWorker`, `eval(`, `new Function`, `importScripts(`, `Worker(`, `SharedWorker(`, `import(`, clipboard read, drop listeners, `sendBeacon(`, `WebTransport`, `RTCPeerConnection`, `FileReader`, `.arrayBuffer(`, `.stream(`, `.text(`, `innerHTML`, `outerHTML`, `insertAdjacentHTML(`, and `document.write(`. Do not write a new unit that only restates those bans. `\bfetch\s*\(` does not match `fetchLater(`. `Worker(` does not match `AudioWorklet`.

## Next, already confirmed absent

`PublicKeyCredential`, `PaymentResponse`, `scheduler.yield`, `location.assign`, `CSS.highlights`, `navigator.serial`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
