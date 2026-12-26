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

Through U423: INDEX blob `a1cfc3e069cbef4f40f31d44ec3ba51097699a0b`. `window.opener` is U353, not a new unit. U422 covered `innerText` after U415. Do not redo U244–U423 or U353.

- U424 document.hasFocus — `b0bc11e5530520214e2aa66fb9d47e0581cd9fad`. M424-01 gated.
- U425 window.print — `13ed0d3888394b51fbe07d03f6b9b0337fae9f8b`. M425-01 gated.
- U426 window.find — `48fd32d3569d42a75f90bf60ab17d59e32238481`. M426-01 gated.
- U427 requestFullscreen — `653917ea85d75422954a4ba8db41da36810aef1a`. Not U418. M427-01 gated.
- U428 showOpenFilePicker — `e5a0723c03cfc3fd595c64f3ca0453a9371dfc7d`. M428-01 gated.
- U429 showSaveFilePicker — `1f124ca2fc54f91fb89cdfb3281a0ca6da9eea58`. Not U428. M429-01 gated.
- U430 requestPointerLock — `df16e4092dcfd72a0807b2b65eb9fdf27d934e6c`. Not U419. M430-01 gated.
- U431 exitFullscreen — `6909cb332382e459ff25e0f1744d9d35aadd941d`. Not U418. M431-01 gated.
- U432 document.visibilityState — `a17ecc4934e12a05257df7eba4dcf7881a62e1d3`. M432-01 gated.
- U433 requestPictureInPicture — `93a3924cd67ec5a2246e5f2812b820af056ac426`. Not U423. M433-01 gated.
- U434 document.hidden — `2a0a2036eadccdcb39038de6182a4f99a84c1506`. Not U432. M434-01 gated.
- U435 showDirectoryPicker — `634dbf423c6b808e621bdd5e92c9d5fe78b04f41`. Not U428/U429. M435-01 gated.
- U436 exitPointerLock — `43c7025350f7ee9145da4bfc5844bf3c9b981675`. Not U430. M436-01 gated.
- U437 visibilitychange — `628e4c349e5cf39bf45f41f879dc5cbe1fa0071b`. Not U432. M437-01 gated.
- U438 createWritable — `423005cf18ec6256d04b5eb88a48b061e67e4545`. Not U429. M438-01 gated.
- U439 getFile — `fdb98a8de97783f1841f5fade0e7ac5f5a18debb`. Not U428. M439-01 gated.
- U440 exitPictureInPicture — `b11c734a23b14e1ec76fe3c90518ded4f3406a01`. Not U433. M440-01 gated.
- U441 hasStorageAccess — `8a4f990553f8604e594122575d7a5426ccf202ae`. M441-01 gated.

`replaceChildren` is used and required. Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: requestStorageAccess, or other File System Access handle methods.
