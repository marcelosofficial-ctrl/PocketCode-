# INDEX

| Path | Purpose / status |
|---|---|
| BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md | Startup/state/task/checkpoint |
| HANDOFF-NEXT-AI.md | Cross-AI resume note on this branch only |
| MAILBOX.md, INBOX_<name>.md, MOVES.tsv | AI coordination and move log (live) |
| kit/docs/WORK_PROTOCOL.md | Work rules (live) |

## Product
Older product and contract rows live in git history. This file tracks the current queue.

## Owner-authorized Issue #1 model-only derivations

- T1–T9 reports: `CHATGPT_ISSUE1_T1` through `T9` model-only derivation files. Not implementation proof. Tests/CI NOT RUN.

## G2 mobile-preview audits

Through U649: INDEX blob `aa0549af640964c068a8ff0d7f663358b178d021`. Do not redo U244–U649. postMessage, SpeechRecognition, captureStream, setHTMLUnsafe, getDisplayMedia, and requestVideoFrameCallback files already exist. U651, U655–U657, U659, and U664 were not issued.

- U650 offsetTop — `aff1af7e4e1aa75abf994ff50502725b82e38c05`. Not U645. M650-01 gated.
- U652 AudioContext — `e133bed783abc84ead060a82d07f657d4e4ed397`. Not U640. M652-01 gated.
- U653 clearResourceTimings — `7743e4a74f029ac8bdfd786ec8677730e0fae0b8`. Not U634. M653-01 gated.
- U654 window.navigation — `0ef4ccc6aa2324042d700033da105e0d540334ef`. M654-01 gated.
- U658 adoptedStyleSheets — `a411f0e4909d110435058ef5194eab32d03e0778`. M658-01 gated.
- U660 OfflineAudioContext — `0ae5928d40341e88ead8379d7be797523bc9ba29`. Not U652. M660-01 gated.
- U661 CSS.registerProperty — `8feee7548ab8191fc80b6a65009caff9e8a15a62`. Not U658. M661-01 gated.
- U662 pageTop — `57eb5a43007293a3b29735454294dce3abf4423e`. Not U650. M662-01 gated.
- U663 setResourceTimingBufferSize — `6f9f87e626a889e3319b7762776930e7c33899c2`. Not U653. M663-01 gated.
- U665 fetchLater — `03806d4139e3ee6c35f4bc897f423e7b6c31300c`. Not the `fetch(` ban. M665-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: visualViewport.pageLeft, AudioWorklet, cancelVideoFrameCallback, PaymentRequest, navigator.credentials, or history.pushState. Do not queue `sendBeacon`, `WebSocket`, `EventSource`, `RTCPeerConnection`, or `innerHTML`; those names are already forbidden.
