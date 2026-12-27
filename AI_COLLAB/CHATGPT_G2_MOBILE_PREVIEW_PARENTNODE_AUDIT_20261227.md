# Unit 904 — parentNode boundary audit

**Date:** 2026-12-27  
**Status:** Documentation-only source-pinned audit. Not an implementation. Tests/CI NOT RUN.  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**HEAD at write:** e1b47d7fcf6c2b4576108f40560ab6ae81117604  

## Pins (unchanged)

| Artifact | Blob SHA |
|---|---|
| checker `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` |
| tests `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`) |
| preview `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| SECURITY.md | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Claim

**VERIFIED:** no `parentNode` guard appears in `FORBIDDEN_SCRIPT`.  
**VERIFIED:** code search for `parentNode` under `scripts/` returned 0 hits.  
**VERIFIED:** no prior unit file for parentNode exists.  

This is not U866 (`window.parent`), U872 (`window.top`), or U884 (`window.frameElement`). Those are window-level frame references. `parentNode` is a Node property that walks the parent in the node tree.

## Distinction

`parentNode` returns the parent Node (or null). It is a pure read of the tree structure. The checker already bans `innerHTML` / `outerHTML` / `insertAdjacentHTML(` / `document.write(`, but does not name `parentNode`.

## M-proposal (owner-gated)

**M904-01:** Consider whether a future static checker should flag unrestricted `parentNode` walks that could be combined with other DOM mutation to reach untrusted markup. Not authorized for implementation in this unit.

## Evidence labels

- Pin SHAs: VERIFIED (re-fetched this session)  
- Absence from FORBIDDEN_SCRIPT: VERIFIED (re-read this session)  
- Code search 0-hits: VERIFIED  
- Tests/CI: NOT RUN  
