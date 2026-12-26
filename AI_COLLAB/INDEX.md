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

Through U453: INDEX blob `1f7f2585668856475e9be66d41275cef74e145fe`. MessageChannel is U301. Do not redo U244–U453. U459 and U461–U464 were not issued.

- U454 storage.estimate — `529d5b914bd1dcb34b58e9eec08a921a865644e9`. Not the indexedDB ban. M454-01 gated.
- U455 storage.persist — `f7f0199ca5cae410e187c638102fa1f6745b99f9`. M455-01 gated.
- U456 importNode — `12d73835aa7423e9d78956afcc9254b3c494c809`. M456-01 gated.
- U457 moveBefore — `055d3213bfb668d3cece4a38b5c0edff1d2fffbb`. replaceChildren stays required. M457-01 gated.
- U458 webkitdirectory — `f81218655ae7de6ef018f57d70397ac0e2517c2f`. Not U435. M458-01 gated.
- U460 postMessage — `8540e459a4065c175e31e1ea1fe973d80e7db43a`. M460-01 gated.
- U465 contentWindow — `1a9cb0ec7fe92d73efd2570ed5834174ae53b1bd`. M465-01 gated.
- U466 startViewTransition — `14d32cd0cc180da6af938e976087d6bb27e6b987`. M466-01 gated.
- U467 getCoalescedEvents — `10e1b98a2a11b0b15a73b4102261871c37ceb98e`. M467-01 gated.
- U468 scrollIntoView — `f49c21c418296e0303f4fad8a969914ae415717f`. M468-01 gated.
- U469 getBoundingClientRect — `10b371639d757aecc6433807153924e8288f1611`. M469-01 gated.
- U470 document.cookie — `c01f987ea7a2e58d696e16b1158cf24e3f276c36`. M470-01 gated.
- U471 document.execCommand — `87240af17a05f9d2c61fc0bba7c41a5d9c9d18bd`. M471-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: document.designMode, or other editing APIs. indexedDB is already forbidden.
