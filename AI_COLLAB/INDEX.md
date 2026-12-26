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

U244–U381 list: INDEX blob `6caaafbf67fe2219f57765b39c324196a9b25d36` at commit `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d`. U382–U387: index commit `6f641b0a136d561ae61ad28e2226a5e64466a31c`. U388–U393: index commit `370c3f3c9513e674fec89a2aa117eee28fc4c9b1`. Do not redo those units.

- U394 Periodic Background Sync — `5b0b5606f30e0080f833a38ca3043f5af1f1498b`. serviceWorker ban is not this coverage. M394-01 gated.
- U395 document.forms — `531a6c03808b16565308f6ef0efef3c239cc5431`. M395-01 gated.
- U396 window chrome bars — `770ce80f2fd4b855138290bc3e887d6078a26b57`. Not U381. M396-01 gated.
- U397 requestVideoFrameCallback — `dc5f38baa9c4915121731ecf3fb09c02c57c365b`. Not U384. M397-01 gated.
- U398 scheduler.yield — `b7b9c05309238b8d506c509a4cc0e8a8946d0f33`. Not a U270 ban. M398-01 gated.
- U399 getSelection — `87ef048334b2adda5197914a298c94ed3fe6f237`. selectionStart not this unit. M399-01 gated.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: location.reload, location.replace, getComputedStyle, matchMedia, visualViewport, setHTMLUnsafe, deviceMemory, or originAgentCluster.
