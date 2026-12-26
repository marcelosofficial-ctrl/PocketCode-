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

U244–U381 commit list remains in INDEX blob `6caaafbf67fe2219f57765b39c324196a9b25d36` at commit `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d`. U382–U387 are in the previous INDEX commit `6f641b0a136d561ae61ad28e2226a5e64466a31c`. Do not redo those units.

- U388 SpeechRecognition — `8d5698d4cf410fe9a5e3c4ddcf50583a04b3b5df`. Not U314. M388-01 gated.
- U389 execCommand — `a75cbae47159cb579cbb1bf9c9d7f00abcafc88e`. Not the innerHTML ban. M389-01 gated.
- U390 WebGPU — `0177100b3351651927add190d1f3514f356f386e`. WebGL not scanned. M390-01 gated.
- U391 crossOriginIsolated — `fcaf972fa3a3fc15dceb4b4e0f4720e6ee770f8a`. M391-01 gated.
- U392 captureStream — `94bfa0b1304cd04a00e37c64d255d591d7532c12`. MediaRecorder not scanned. M392-01 gated.
- U393 history traversal — `dd24b6c20521933cffddb90c8f7f5e6e29522da9`. Not U294 or U345. M393-01 gated.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: periodicSync, document.forms, window.toolbar, requestVideoFrameCallback, scheduler.yield, getSelection, location.reload, or location.replace.
