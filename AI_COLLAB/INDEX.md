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

- U261 document.cookie — `87c0744acd3b41b1edc25011554923af8540cfc6`.
- U262 Background Fetch — `8e94884cde2aa4e0cdd0d55405adff57262ce46e`.
- U263 EditContext — `16e26ca8a6a481a60674fe919ad049aa7574fb9a`.
- U264 Sanitizer API — `f94f5e4df23a5a1db4fda8cdd6ceb12530927d21`.
- U265 Trusted Types — `846170dc5eb1778c98647dd986eba255c7f55494`.
- U266 Window Controls Overlay — `309c92a770efcd20abadef67cf7c2a8219a49cab`.
- U267 Shared Storage — `6b20f57ccded322b978b29f3891a0a162f16432e`. M267-01 gated.
- U268 Protected Audience — `fe355cb6faa4f53056f4b143f77b80eec72301c6`. M268-01 gated.
- U269 Storage Buckets — `2105614e15025d0eaddb1a3c03f24c512e5f39cc`. indexedDB ban is not bucket coverage. M269-01 gated.
- U270 scheduler.postTask — `524dedfb85efcb348d98e16473b3c35de08b2b8d`. M270-01 gated.
- U271 document.domain — `60b018d90403ac2ba7012e39a8522f4829a2cb95`. M271-01 gated.
- U272 contenteditable — `cd56882811d8f885e7dc6759fe29da41ad210dc6`. `designMode` not scanned. M272-01 gated.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: `titlebar-area`, `fencedframe`, `browsingTopics`, `attributionSrc`, `popover`, or `requestIdleCallback`.
