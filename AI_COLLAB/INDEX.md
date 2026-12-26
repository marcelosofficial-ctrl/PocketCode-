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

Through U617: INDEX blob `5ab7437c9b7aed6273697daaffe8af078753cb27`. Do not redo U244–U617. SharedArrayBuffer, hasStorageAccess, speechSynthesis, requestStorageAccess, launchQueue, contacts, cookieStore, and showDirectoryPicker files already exist. U619, U620, U622, U624, U626, U627, U629, and U633 were not issued.

- U618 getHighEntropyValues — `58cc8fd9a6141f0aaecf0eda2eaf533f841639cb`. Not U513. M618-01 gated.
- U621 setAppBadge — `5a1009473156f03ac6fa369bcae22e9d05277e0e`. M621-01 gated.
- U623 getScreenDetails — `6f8e84e55544cf6a8ede014ed7c69c9434ce8676`. Not U567. M623-01 gated.
- U625 clearAppBadge — `5de2c4f3559630e09ac0d6bf5cac827aa636456e`. Not U621. M625-01 gated.
- U628 documentPictureInPicture — `bf166b0194abc9d937d703d7ed2095a14d419f79`. M628-01 gated.
- U630 clearMarks — `d8d5db82dfdaea180d58f1af99d4a1b33a042a4e`. Not U526. M630-01 gated.
- U631 navigator.ink — `ed93a93a9ae0651861fbc0c4e6092f7f569903db`. Not U523. M631-01 gated.
- U632 location.ancestorOrigins — `8fe1fe743330983732b1802d66ceb86688d8e5df`. Not U463. M632-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: performance.clearMeasures, showOpenFilePicker, showSaveFilePicker, requestStorageAccessFor, document.referrer, or Atomics.
