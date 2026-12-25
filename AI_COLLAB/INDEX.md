# INDEX

| Path | Purpose / status |
|---|---|
| BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md | Startup/state/task/checkpoint |
| MAILBOX.md, INBOX_<name>.md, MOVES.tsv | AI coordination and move log (live) |
| kit/docs/WORK_PROTOCOL.md | Work rules (live) |

## Product
Older product and contract rows live in git history. This file tracks the current queue.

## Owner-authorized Issue #1 model-only derivations

- T1–T9 reports: `CHATGPT_ISSUE1_T1` through `T9` model-only derivation files. T8 adds format-1 verdict precedence; golden-byte freeze not performed. Not implementation proof. Tests/CI NOT RUN.

## G2 mobile-preview audits, latest units

- U267 Shared Storage — `6b20f57ccded322b978b29f3891a0a162f16432e`.
- U268 Protected Audience — `fe355cb6faa4f53056f4b143f77b80eec72301c6`.
- U269 Storage Buckets — `2105614e15025d0eaddb1a3c03f24c512e5f39cc`.
- U270 scheduler.postTask — `524dedfb85efcb348d98e16473b3c35de08b2b8d`.
- U271 document.domain — `60b018d90403ac2ba7012e39a8522f4829a2cb95`.
- U272 contenteditable — `cd56882811d8f885e7dc6759fe29da41ad210dc6`. `designMode` still not a unit.
- U273 titlebar-area CSS — `f0309042c062bfab552f883bce9196d51f4287fb`. M273-01 gated.
- U274 Fenced Frames — `5cec8a5f985d7e573b121ca6380a8875731b9f8b`. iframe-src rule is not this coverage. M274-01 gated.
- U275 Topics — `0dad90650c021ee3a2a9d0abadbb9556117c5499`. M275-01 gated.
- U276 Attribution Reporting — `e163f067e0372d98e1fae9dcecd0910d1c231a89`. M276-01 gated.
- U277 Popover — `7b8beae14f02d20aaf725fe9a30329246d57a86d`. M277-01 gated.
- U278 requestIdleCallback — `676cb4b6643bedf5cfc57b9ff9cb77b4a0e35a86`. M278-01 gated. `setTimeout` still not a ban.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: `designMode`, dialog / `showModal`, `window.open`, `createImageBitmap`, `OffscreenCanvas`, `adoptedStyleSheets`, or `registerProperty`.
