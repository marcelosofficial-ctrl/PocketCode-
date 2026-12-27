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

Through U693: INDEX blob `58eb65ec3ed0dbf1e7053ed811a24519d3ea5950`. Do not redo U244–U773. getComputedStyle, setPointerCapture, and moveBefore files already exist. U697, U700, and U701 were not issued. releasePointerCapture, elementFromPoint, location.reload, element.getHTML, setHTMLUnsafe, and parseHTMLUnsafe already have older units.

(Full prior list U694–U951 preserved in history; see prior commits for complete rows.)

- U944 getAttributeNode — `ed3daadb52837da6330430655e7aa58a5e953753`. Not U899. M944-01 gated.
- U945 setAttributeNode — `32ab97f8dae75121e340470ec9daf968cb8bd221`. Not U900/U944. M945-01 gated.
- U946 removeAttributeNode — `af3a02e0ac71e549c3b86aa613d15dfcf0f8847a`. Not U901/U945. M946-01 gated.
- U947 getAttributeNodeNS — `9a2e96e14a4d2614d678877d6f3e5cf602fcd2b7`. Not U920/U944. M947-01 gated.
- U948 setAttributeNodeNS — `bca800890d9be52a3126d04b4a0dbf712696855e`. Not U921/U945/U947. M948-01 gated.
- U949 lookupNamespaceURI — `51346d30b0ab184e89db39c22813bcb0105574aa`. Not U942/U925. M949-01 gated.
- U950 isDefaultNamespace — `c77a152c42c3162c52c45cfe85af73fc4a28bd28`. Not U949/U925. M950-01 gated.
- U951 createEvent — `8bc4d7adb380ee1a827a5fb4c98f6c4e07606a84`. Not prior event-listener units. M951-01 gated.
- U952 importNode — `480b768032ce3d8cb50ccf1e0eaf8f423cb96e95`. Not prior clone/createElement. M952-01 gated.
- U953 adoptNode — `e08dc24bfbc2ccaaecc5e3c54a566d31f6d22eb7`. Not U952. M953-01 gated.
- U954 createDocumentFragment — `aea7b9d95e07e8495709b4ac017cc38e48694752`. Not prior createElement. M954-01 gated.
- U955 normalize — `c141097e863e55b8ab941580252aa4377d18c170`. Not U924. M955-01 gated.
- U956 createComment — `ef1d879febc463ed71b85bf973df8d07335cf896`. Not U838. M956-01 gated.
- U957 createCDATASection — `512bd75132d2696e08bd197f898cdb0ff5db3c06`. Not U956. M957-01 gated.
- U958 createProcessingInstruction — `51cb7d03ff701ef23df9122f7c1349d0bad60eed`. Not U956/U957. M958-01 gated.
- U959 getElementsByName — `c9f019f027f331a8c5159ef80a4986989aceb349`. Not prior getElementsBy*. M959-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: re-scan for further absent APIs not previously unitized.
