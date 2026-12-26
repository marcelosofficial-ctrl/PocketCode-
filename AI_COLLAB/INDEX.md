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

U244–U411 rows remain in INDEX blob `716383d479eb119a7974ca57663cc8aa72ab5338` (through the other chat's U411). Canonical U411 DOMParser: `16bd309f977233167a0fee19f30961450a1a43a6`. `CHATGPT_G2_MOBILE_PREVIEW_DOM_PARSER_AUDIT_20261225.md` is a pointer, not a unit. Do not redo U244–U411.

- U412 createContextualFragment — `415d2f13b4c43b2e0e40dec997b17ad8cd407e3f`. M412-01 gated.
- U413 document.open — `d4bfc77187ade9c18cfce6fe07ac8c384795dad4`. document.write ban is not this coverage. M413-01 gated.
- U414 document.evaluate — `256e2b379faf0f0924cc47a31103fa9fde7c3a46`. M414-01 gated.
- U415 outerText — `a83b351c44d8e94c699bdac8edffd183918856ff`. innerText not scanned. M415-01 gated.
- U416 document.prerendering — `f6d75fa7273cd9f8bfc76afef13cb0f7c6d3183d`. M416-01 gated.
- U417 XMLSerializer — `e88cdde34f9e8220491d02292d83e6fafa331339`. M417-01 gated.
- U418 fullscreenElement — `c49af191c1378e0a9a141e1d545e3883588265b9`. M418-01 gated.
- U419 pointerLockElement — `6ec00651ff91ff1f8a4026a2612571c712234360`. M419-01 gated.
- U420 document.wasDiscarded — `a0bee4a1551031c9c2317dc4f5e7d7cea9eb2ae1`. M420-01 gated.
- U421 document.close — `1692ee43ded5114af39804f2e6d26f308bcbd5e9`. Not the document.write ban. M421-01 gated.
- U422 innerText — `55caa0aefe843f25dd73912c77721df9afdc543f`. Not U415. M422-01 gated.
- U423 pictureInPictureElement — `4d29a603d28b0eb984378ca5166fc5c4fd93d53c`. M423-01 gated.

`replaceChildren` is used and required. Do not audit it as absent. Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: requestFullscreen, requestPointerLock, document.visibilityState, or document.exitFullscreen.
