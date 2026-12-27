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

(Full prior list U694–U959 preserved in history; see prior commits for complete rows.)

- U952 importNode — `480b768032ce3d8cb50ccf1e0eaf8f423cb96e95`. Not prior clone/createElement. M952-01 gated.
- U953 adoptNode — `e08dc24bfbc2ccaaecc5e3c54a566d31f6d22eb7`. Not U952. M953-01 gated.
- U954 createDocumentFragment — `aea7b9d95e07e8495709b4ac017cc38e48694752`. Not prior createElement. M954-01 gated.
- U955 normalize — `c141097e863e55b8ab941580252aa4377d18c170`. Not U924. M955-01 gated.
- U956 createComment — `ef1d879febc463ed71b85bf973df8d07335cf896`. Not U838. M956-01 gated.
- U957 createCDATASection — `512bd75132d2696e08bd197f898cdb0ff5db3c06`. Not U956. M957-01 gated.
- U958 createProcessingInstruction — `51cb7d03ff701ef23df9122f7c1349d0bad60eed`. Not U956/U957. M958-01 gated.
- U959 getElementsByName — `c9f019f027f331a8c5159ef80a4986989aceb349`. Not prior getElementsBy*. M959-01 gated.
- U960 isConnected — `4b73dcb091af4e2fc3afd2186e80f32876db0617`. Not U927. M960-01 gated.
- U961 specified — `acf6bfea1dbb3b418e159d55bbc6cd1901d40e30`. Not U944. M961-01 gated.
- U962 getElementsByTagNameNS — `6d3664978e1fe9964820c75a0555842bd38c5750`. Not prior getElementsByTagName. M962-01 gated.
- U963 createAttribute — `2d56712853269fbf3cf1f74450c5350bb851dbff`. Not U945. M963-01 gated.
- U964 createAttributeNS — `fa4ef226b3b02767bcfd7275d129541040ab6550`. Not U963/U948. M964-01 gated.
- U965 toggleAttribute — `0ea2815a74a5750e3df7a4c61602bb18b2cf971e`. Not U900/U901. M965-01 gated.
- U966 getAttributeNames — `0dc34390dd631dd4d00e5b7e06f996b7aa96c1dd`. Not U899. M966-01 gated.
- U967 hasAttributes — `3a6b4e9b693135d559adcf6153b689aea3976e8e`. Not U902. M967-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: re-scan for further absent APIs not previously unitized.
