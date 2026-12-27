# Unit 991 — append boundary audit

**Date:** 2026-12-27  
**Status:** Documentation-only source-pinned audit. Not an implementation. Tests/CI NOT RUN.  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**HEAD at write:** 6754594a097db22756bd7c72526b9be96d9c8236  

## Pins (unchanged)

| Artifact | Blob SHA |
|---|---|
| checker `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` |
| tests `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`) |
| preview `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| SECURITY.md | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Claim

**VERIFIED:** no ParentNode `append` guard appears in `FORBIDDEN_SCRIPT`.  
**VERIFIED:** code search for `append` under `scripts/` returned 0 hits.  
**VERIFIED:** no prior unit file for append exists.  

This is not U912 (`appendChild`). `append` inserts nodes or strings as the last children.

## Distinction

Modern last-child insert. Distinct from classic appendChild.

## M-proposal (owner-gated)

**M991-01:** Consider whether a future static checker should note unrestricted `append`. Not authorized for implementation in this unit.

## Evidence labels

- Pin SHAs: VERIFIED (re-fetched this session)  
- Absence from FORBIDDEN_SCRIPT: VERIFIED (re-read this session)  
- Code search 0-hits: VERIFIED  
- Tests/CI: NOT RUN  
