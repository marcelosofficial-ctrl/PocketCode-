# Unit 924 — nodeValue boundary audit

**Date:** 2026-12-27  
**Status:** Documentation-only source-pinned audit. Not an implementation. Tests/CI NOT RUN.  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**HEAD at write:** 8ee4f611201e4ec29f5187383bba47d016f61a30  

## Pins (unchanged)

| Artifact | Blob SHA |
|---|---|
| checker `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` |
| tests `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`) |
| preview `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| SECURITY.md | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Claim

**VERIFIED:** no `nodeValue` guard appears in `FORBIDDEN_SCRIPT`.  
**VERIFIED:** code search for `nodeValue` under `scripts/` returned 0 hits.  
**VERIFIED:** no prior unit file for nodeValue exists.  

This is not U890 (`textContent`) or U894 (`innerText`). `nodeValue` is the raw Node value (text/comment/attribute); for Element nodes it is null.

## Distinction

Node-level value property. Distinct from Element textContent/innerText. The checker bans `innerHTML`/`outerHTML` but does not name `nodeValue`.

## M-proposal (owner-gated)

**M924-01:** Consider whether a future static checker should flag unrestricted `nodeValue` reads/writes of untrusted text. Not authorized for implementation in this unit.

## Evidence labels

- Pin SHAs: VERIFIED (re-fetched this session)  
- Absence from FORBIDDEN_SCRIPT: VERIFIED (re-read this session)  
- Code search 0-hits: VERIFIED  
- Tests/CI: NOT RUN  
