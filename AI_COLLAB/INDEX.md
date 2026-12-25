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

- U255 File Handling — `81d7cd73a072e8843ec69c51ee390b2ce45d4e49`.
- U256 Installed Related Apps — `a59ee88d7dbb9a9cf58ea4dda3c0c39989f8d8cb`.
- U257 Virtual Keyboard — `44222e1e5cf225760a658c453e8be939456b299f`.
- U258 Device Posture — `2b27893b1f0c2e1491abbdcbe82bc6d107c764cf`.
- U259 File System Access pickers — `a5f0c890fe045d8d11c319b24c5b23560488eb7b`.
- U260 Cookie Store — `cd8d62abe4cb1938adf84f2c74322e4b58aea36f`.
- U261 document.cookie — `87c0744acd3b41b1edc25011554923af8540cfc6`. The word `cookie` is absent from the four pins. M261-01 gated.
- U262 Background Fetch — `8e94884cde2aa4e0cdd0d55405adff57262ce46e`. `fetch(` ban is not this policy. M262-01 gated.
- U263 EditContext — `16e26ca8a6a481a60674fe919ad049aa7574fb9a`. `contenteditable` not scanned. M263-01 gated.
- U264 Sanitizer API — `f94f5e4df23a5a1db4fda8cdd6ceb12530927d21`. M264-01 gated.
- U265 Trusted Types — `846170dc5eb1778c98647dd986eba255c7f55494`. M265-01 gated.
- U266 Window Controls Overlay — `309c92a770efcd20abadef67cf7c2a8219a49cab`. CSS `titlebar-area-*` not scanned. M266-01 gated.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: `sharedStorage`, `runAdAuction`, `storageBuckets`, `scheduler.postTask`, or `document.domain`.
