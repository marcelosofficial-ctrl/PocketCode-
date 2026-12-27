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

(Full prior list U694–U911 preserved in history; see prior commits for complete rows.)

- U904 parentNode — `faca1f030146d240540b3c7c5ef5fd77385e45a2`. Not U866/U872/U884. M904-01 gated.
- U905 parentElement — `b306f660cbf32bb4155cc59bdd14e819c895540f`. Not U904. M905-01 gated.
- U906 nextSibling — `7a00ee124e61aba9535e3f0bb8ee16110c51e57b`. Not U904/U905. M906-01 gated.
- U907 previousSibling — `23e20d466b9b6237dfbb42552b64c05b36716ab5`. Not U906. M907-01 gated.
- U908 firstChild — `dcb13a31e71850edb996481a4c4d57e62ad1c92d`. Not U904/U906/U907. M908-01 gated.
- U909 lastChild — `fc3052309bd6a262103c2d113a9c3ffd28d70d76`. Not U908. M909-01 gated.
- U910 childNodes — `2d717e0af363d870f6d0b079ecb9b58a6957973b`. Not U908/U909. M910-01 gated.
- U911 children — `06881c263406bf9e2949624d83e4df479acdf2be`. Not U910. M911-01 gated.
- U912 appendChild — `95a5b32a2296058bc3c79080c156e8e257ad62fa`. Not U910/U911. M912-01 gated.
- U913 removeChild — `006f4a1bac85f565717a2d9648b4563a1e5fda82`. Not U912. M913-01 gated.
- U914 replaceChild — `beabc62eef2d811ed9b01202aa8fa3c1c4e283a7`. Not U912/U913. M914-01 gated.
- U915 insertBefore — `6c3973ab00c3fe2ebc1f46cd3916d95b92f4b51c`. Not U912. M915-01 gated.
- U916 hasChildNodes — `a0f1c66c9ac84a0cf2a897c847a1f0c64c1cd392`. Not U910/U911 or U912–U915. M916-01 gated.
- U917 isEqualNode — `af52e8234ac59eb08d868f7f783a38f1042a6cbd`. Not U918. M917-01 gated.
- U918 isSameNode — `f7c875a2c948dfcb157a1d1e71d4dea3bbd0706a`. Not U917. M918-01 gated.
- U919 compareDocumentPosition — `b568921f7392c63e79171bd72c8939a29bdb0f35`. Not U917/U918. M919-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: re-scan for further absent APIs not previously unitized.
