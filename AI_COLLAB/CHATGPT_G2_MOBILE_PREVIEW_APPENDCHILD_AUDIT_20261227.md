# Unit 912 — appendChild boundary audit

**Date:** 2026-12-27  
**Status:** Documentation-only source-pinned audit. Not an implementation. Tests/CI NOT RUN.  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**HEAD at write:** 641ef886561ee96e16d6fb7de4bd1226a994a036  

## Pins (unchanged)

| Artifact | Blob SHA |
|---|---|
| checker `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` |
| tests `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`) |
| preview `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| SECURITY.md | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Claim

**VERIFIED:** no `appendChild` guard appears in `FORBIDDEN_SCRIPT`.  
**VERIFIED:** code search for `appendChild` under `scripts/` returned 0 hits.  
**VERIFIED:** no prior unit file for appendChild exists.  

This is not U910 (`childNodes`) or U911 (`children`). Those are reads of the child collection. `appendChild` mutates the tree by appending a node.

## Distinction

`appendChild` is a Node method that moves or inserts a node as the last child. The checker bans `innerHTML` / `outerHTML` / `insertAdjacentHTML(` / `document.write(` but does not name `appendChild`. Distinct from the Element `append()` convenience used in the preview (not audited here).

## M-proposal (owner-gated)

**M912-01:** Consider whether a future static checker should flag unrestricted `appendChild` of untrusted nodes. Not authorized for implementation in this unit.

## Evidence labels

- Pin SHAs: VERIFIED (re-fetched this session)  
- Absence from FORBIDDEN_SCRIPT: VERIFIED (re-read this session)  
- Code search 0-hits: VERIFIED  
- Tests/CI: NOT RUN  
