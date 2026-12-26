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

U244–U381 commit list remains in INDEX blob `6caaafbf67fe2219f57765b39c324196a9b25d36` at commit `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d`. Do not redo those units. Notable earlier covers: setTimeout U286, requestIdleCallback U278, scheduler.postTask U270, WebAuthn U227, window.open U281.

- U379 navigator.taintEnabled — `bb3e5ece18515465b5fe9224b03a0be1699834a4`.
- U380 document.doctype — `abc684a52db1ef59d561c58fb23262d930a6277f`.
- U381 window.statusbar — `874be216fe6531e1ac5847304f8db55a8514137b`.
- U382 setInterval — `754b35ab8cba4cafc182a9f222755bd4821f1113`. Not U286. M382-01 gated.
- U383 queueMicrotask — `966a6209ef68777752e53dbe93cd8a9a8a539d65`. M383-01 gated.
- U384 requestAnimationFrame — `adf7677872b5ae03eb9132d51e8d0f46ddd351f3`. Not U278. M384-01 gated.
- U385 customElements — `13b5279fcb3ba750a256aceeb559087aeccb4408`. M385-01 gated.
- U386 attachShadow — `d2832c9351359f1fff2eeba4c773fd4530d13ba8`. Not U385. M386-01 gated.
- U387 WebAssembly — `c42072af60a934e0d2ddebbb6fe8efa1677f28cb`. eval ban is not this coverage. M387-01 gated.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: SpeechRecognition, execCommand, navigator.gpu, crossOriginIsolated, captureStream, history.back, periodicSync, document.forms, or window.toolbar.
