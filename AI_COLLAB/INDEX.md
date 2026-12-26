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

Through U471: INDEX blob `ac01e2a0e96d0ac8f98888b385344b7c4a70bb99`. MessageChannel is U301. Do not redo U244–U471. U476 and U481 were not issued. Notification and requestIdleCallback files already exist. A designMode file already exists.

- U472 cookieStore — `037918bd32242ce993363f462cc71227a05ad7c7`. Not U470. M472-01 gated.
- U473 credentials.get — `a4281bcde05c1cae26817a3e2ab57561f195390b`. M473-01 gated.
- U474 getUserMedia — `bb75bb9e85fa21b4c76eecd43b9172b66d4bfafc`. M474-01 gated.
- U475 getDisplayMedia — `6b4751b432c80221eb0f5c6563a76b75e69b1016`. Not U474. M475-01 gated.
- U477 showPopover — `c17741abdda5f4b993f43c56f039554f57ed3d81`. M477-01 gated.
- U478 elementFromPoint — `7c43e3d1f543112a54ba32fc97df1c22c9f65ec0`. Not U469. M478-01 gated.
- U479 insertBefore — `42c7ed410138bee424aba5ade990c00d57581b58`. replaceChildren stays required. M479-01 gated.
- U480 adoptNode — `b062652c1e99b7f090e7c2b4cb91acdd78d839f1`. Not U456. M480-01 gated.
- U482 structuredClone — `e5f2444bde21156b097ce890fb874b8838db1a85`. Not U460. M482-01 gated.
- U483 navigator.webdriver — `a78c6db3d4995a90f57b2154c0f787be99ba5ef5`. M483-01 gated.
- U484 queryCommandState — `b84e75e750083d896ba7450fdef4024e3d88f955`. Not U471. M484-01 gated.
- U485 scheduler.postTask — `c562b6786a9a17c090f070cf74327ea61dd23f3f`. M485-01 gated.
- U486 navigator.userActivation — `c0381ebdadb550c09b0a2d00fd8219996f8e2216`. M486-01 gated.
- U487 isSecureContext — `a8d7fc74d85db490b656f92c6fdde562e260cd8f`. M487-01 gated.
- U488 hardwareConcurrency — `947b77bddb7d67d3aeb5ab79a51896465a7830c0`. M488-01 gated.
- U489 queryCommandEnabled — `86e786fbf7d911227b2e70fbe382451ed4848466`. Not U484. M489-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: queryCommandIndeterm, or other editing APIs. indexedDB is already forbidden.
