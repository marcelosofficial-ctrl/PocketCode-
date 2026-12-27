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

(Full prior list U694–U919 preserved in history; see prior commits for complete rows.)

- U912 appendChild — `95a5b32a2296058bc3c79080c156e8e257ad62fa`. Not U910/U911. M912-01 gated.
- U913 removeChild — `006f4a1bac85f565717a2d9648b4563a1e5fda82`. Not U912. M913-01 gated.
- U914 replaceChild — `beabc62eef2d811ed9b01202aa8fa3c1c4e283a7`. Not U912/U913. M914-01 gated.
- U915 insertBefore — `6c3973ab00c3fe2ebc1f46cd3916d95b92f4b51c`. Not U912. M915-01 gated.
- U916 hasChildNodes — `a0f1c66c9ac84a0cf2a897c847a1f0c64c1cd392`. Not U910/U911 or U912–U915. M916-01 gated.
- U917 isEqualNode — `af52e8234ac59eb08d868f7f783a38f1042a6cbd`. Not U918. M917-01 gated.
- U918 isSameNode — `f7c875a2c948dfcb157a1d1e71d4dea3bbd0706a`. Not U917. M918-01 gated.
- U919 compareDocumentPosition — `b568921f7392c63e79171bd72c8939a29bdb0f35`. Not U917/U918. M919-01 gated.
- U920 getAttributeNS — `dc63f4764ad00e12681ca50bc8db12cd16f0f28f`. Not U899. M920-01 gated.
- U921 setAttributeNS — `bce5ec72d540bc07b72a5995bc017a162cd5e3fe`. Not U900/U920. M921-01 gated.
- U922 removeAttributeNS — `ce30e6e15f324f5a57c6a7530bab230d6255a0f2`. Not U901/U921. M922-01 gated.
- U923 hasAttributeNS — `86690425fa5e1805f089db5f21b771fb1d26fde0`. Not U902 or U920–U922. M923-01 gated.
- U924 nodeValue — `400135dcaefb7c641f43820b58cf57eccbbc37cf`. Not U890/U894. M924-01 gated.
- U925 namespaceURI — `b1847f8c382a1284a0aa818dfcf221f2be8bbeb7`. Not U867/U838. M925-01 gated.
- U926 localName — `94f9ee2f2b785749b55952babc773af75de37fec`. Not U897/U898. M926-01 gated.
- U927 ownerDocument — `69a464ba95d2ea240bb8146468341107764c908a`. Not U812/U860. M927-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: re-scan for further absent APIs not previously unitized.
