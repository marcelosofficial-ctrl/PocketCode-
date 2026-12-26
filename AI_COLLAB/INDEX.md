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

Through U693: INDEX blob `58eb65ec3ed0dbf1e7053ed811a24519d3ea5950`. Do not redo U244–U703. getComputedStyle, setPointerCapture, and moveBefore files already exist. U697, U700, and U701 were not issued. releasePointerCapture, elementFromPoint, location.reload, and element.getHTML already have older units.

- U694 layoutWorklet — `78cd9fcb68e7c36300b4dc9464dd85600ae7c82a`. Not U688. Not the `Worker(` ban. M694-01 gated.
- U695 ViewTimeline — `ab88ed71dbf0cadc127ab9a565a715e91812e8ec`. Not U691. M695-01 gated.
- U696 orientation.unlock — `8b5e604ab2b8231a930bb3ea91a39ea673ceb08e`. Not U687. M696-01 gated.
- U698 history.back — `e601d662eb6b8d065530af4d9512c99d779b7d8e`. Not U693. M698-01 gated.
- U699 IdentityCredential — `7daec5d4fc6787bc7b9003c084895d6ce63e5d99`. Not U676 or U686. M699-01 gated.
- U702 elementsFromPoint — `bb3bff3db8ad4b18bceb5b7a842f865e5ddb5a0d`. M702-01 gated.
- U703 animationWorklet — `d2d090ecb09e30243fd6dcfbe833bd2e48276ec6`. Not U688. Not the `Worker(` ban. M703-01 gated.
- U704 history.forward — `c29ef715d2b3006deb3ec12dc109cf4f4a602842`. Not U698. M704-01 gated.
- U705 history.go — `f7f23035a7e2914f1b66ebf07838548718051663`. Not U698 or U704. M705-01 gated.
- U706 Sanitizer — `932644062b7656dfe4ed98891877f7b7c2cf0d4f`. Not U409. M706-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: re-scan for further absent APIs such as setHTMLUnsafe, location.href assignment, or others not previously unitized.
