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

(Full prior list U694–U983 preserved in history; see prior commits for complete rows.)

- U976 getRootNode — `6894c962230b9f0a99ea28c86a675fba0c81e096`. Not U904/U927. M976-01 gated.
- U977 shadowRoot — `e4f24f1b1a706ddb76ebba7d2c3c40e2d9550258`. Not U976. M977-01 gated.
- U978 attachShadow — `0e29df0dad1cc4dda6ff988991ac84c84a248e29`. Not U977. M978-01 gated.
- U979 getElementById — `201158b073d8c3474f3c51b3afe4c4c419bddd93`. Not prior querySelector. M979-01 gated.
- U980 getElementsByClassName — `622a99e4366b568e5abd83bf04751fa534dd1843`. Not U962/U959. M980-01 gated.
- U981 querySelector — `85769823abd588e6a1ec99749475409e8f816bbe`. Not U882/U877. M981-01 gated.
- U982 querySelectorAll — `99edf4ae8128c63fbddce971fa71e59d505c18e4`. Not U981. M982-01 gated.
- U983 assignedNodes — `8960048702461ae1228d5459445883fea14ba175`. Not U977/U978. M983-01 gated.
- U984 host — `ab485f2d925884185b7ea30c467e3d6aab1c33d3`. Not U977. M984-01 gated.
- U985 assignedSlot — `a260650f2bf00809dc35be368bf11032977df50c`. Not U983. M985-01 gated.
- U986 mode — `5fbe15f7d1b6931f705bd486d25b929c5a409b1d`. Not U978. M986-01 gated.
- U987 cloneNode — `bec3dcfc058d7d16e2a141fa3f28f06613e3bc0d`. Not U952. M987-01 gated.
- U988 createRange — `b70a1886e2f8631e6bbe930ad734732caa7aa5e7`. Not prior selection. M988-01 gated.
- U989 getSelection — `095c7549bec682d337e08b14a7dff7915cd92efd`. Not U988. M989-01 gated.
- U990 remove — `5ca28f16da57c75e2c3dab166d13160f6d79fc84`. Not prior removeChild. M990-01 gated.
- U991 append — `ce61e68317781879932e1dace298449a9587320b`. Not U912. M991-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: re-scan for further absent APIs not previously unitized.
