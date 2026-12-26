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

U244–U381 list: INDEX blob `6caaafbf67fe2219f57765b39c324196a9b25d36` at commit `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d`. U382–U387: `6f641b0a136d561ae61ad28e2226a5e64466a31c`. U388–U393: `370c3f3c9513e674fec89a2aa117eee28fc4c9b1`. U394–U399: `6050371eb4150e85535c061507d3ac8d178ceb06`. Do not redo those units.

- U400 location.reload — `fe4ea855e4c6cc27e6d7d7da299f1775141eceda`. Not the fetch ban. M400-01 gated.
- U401 location.replace — `94078d0aee77ba245e2762dca016c4507886a25d`. Not U400. M401-01 gated.
- U402 getComputedStyle — `43a7144a6f351e9cca046c2e3b74f21d18152e01`. M402-01 gated.
- U403 matchMedia — `3097c14b9474831762e9f4fc31004e9dd9498534`. Static 560px CSS is not this API. M403-01 gated.
- U404 visualViewport — `f074fda602050e8f78a65eb479a3d5fb907b043b`. M404-01 gated.
- U405 setHTMLUnsafe — `23cebc9967ad66d38fee2b2f1d3aedc797b35aab`. innerHTML ban does not spell this method. M405-01 gated.
- U406 deviceMemory — `3edccdfd4534bb96271155310ddba9b0a895e416`. M406-01 gated.
- U407 originAgentCluster — `2a1e802c0185ca7dcbae60021665c727f2a2029a`. M407-01 gated.
- U408 location.assign — `226c480a2a746cdab984c4326c085430ac74d8b4`. Not U400/U401. M408-01 gated.
- U409 getHTML — `94d5c1de2bd650024218a6ca2363e81ab566e009`. Not U405. M409-01 gated.
- U410 parseHTMLUnsafe — `dd3b3b4f67c1a6c2e5be793ab7f7ef172cb633b3`. Not U405. M410-01 gated.
- U411 DOMParser — `16bd309f977233167a0fee19f30961450a1a43a6`. Not U405/U410. M411-01 gated.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: createContextualFragment, document.open, document.evaluate, outerText, or document.prerendering.
