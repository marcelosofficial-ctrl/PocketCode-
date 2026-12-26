# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 02:27 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U665, trust START_HERE.

## Just finished

U650, U652–U654, U658, and U660–U665. Do not redo U244–U665. Do not create another postMessage, SpeechRecognition, captureStream, setHTMLUnsafe, getDisplayMedia, or requestVideoFrameCallback file.

- U650 offsetTop — `aff1af7e4e1aa75abf994ff50502725b82e38c05` (not U645)
- U652 AudioContext — `e133bed783abc84ead060a82d07f657d4e4ed397` (not U640)
- U653 clearResourceTimings — `7743e4a74f029ac8bdfd786ec8677730e0fae0b8` (not U634)
- U654 window.navigation — `0ef4ccc6aa2324042d700033da105e0d540334ef`
- U658 adoptedStyleSheets — `a411f0e4909d110435058ef5194eab32d03e0778`
- U660 OfflineAudioContext — `0ae5928d40341e88ead8379d7be797523bc9ba29` (not U652)
- U661 CSS.registerProperty — `8feee7548ab8191fc80b6a65009caff9e8a15a62` (not U658)
- U662 pageTop — `57eb5a43007293a3b29735454294dce3abf4423e` (not U650)
- U663 setResourceTimingBufferSize — `6f9f87e626a889e3319b7762776930e7c33899c2` (not U653)
- U665 fetchLater — `03806d4139e3ee6c35f4bc897f423e7b6c31300c` (not the `fetch(` ban)

U651, U655–U657, U659, and U664 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M650-01, M652-01 through M654-01, M658-01, M660-01 through M663-01, and M665-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

`FORBIDDEN_SCRIPT` already names `fetch(`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `indexedDB`, `localStorage`, `sessionStorage`, `serviceWorker`, `eval(`, `new Function`, `importScripts(`, `Worker(`, `SharedWorker(`, `import(`, clipboard read, drop listeners, `sendBeacon(`, `WebTransport`, `RTCPeerConnection`, `FileReader`, `.arrayBuffer(`, `.stream(`, `.text(`, `innerHTML`, `outerHTML`, `insertAdjacentHTML(`, and `document.write(`. Do not write a new unit that only restates those bans.

## Next, already confirmed absent

`visualViewport.pageLeft`, `AudioWorklet`, `cancelVideoFrameCallback`, `PaymentRequest`, `navigator.credentials`, `history.pushState`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
