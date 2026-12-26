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

Through U489: INDEX blob `bdacea4c068a41252b2f7977e56c3afc1ee44077`. Do not redo U244–U489. Share, bluetooth, usb, locks, and caches files already exist. Do not create another. U490–U495, U497, U499, U500, U502, and U504 were not issued.

- U496 getCurrentPosition — `e1beb4aa924b8592207bbbbab99eda62224f5a45`. `watchPosition` is not this unit. M496-01 gated.
- U498 sendBeacon — `abb7f77d14299a1dece1aa6d7118d721bbc1b3e7`. Not the `fetch(` ban. M498-01 gated.
- U501 crypto.subtle — `b6c190d8a2de2a0957ba9de382260db18018d9d0`. `getRandomValues` is not this unit. M501-01 gated.
- U503 showModal — `5729da0f2a3b3e145105e7106cff2ab27cc417c9`. Not U477. M503-01 gated.
- U505 window.origin — `ac61ebf0aa377701a17551532412df3620138bc5`. Not U487. M505-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: watchPosition, crypto.getRandomValues, navigator.serial, navigator.hid, document.activeElement, or checkVisibility. indexedDB is already forbidden.
