# Unit 978 — attachShadow boundary audit

**Date:** 2026-12-27  
**Status:** Documentation-only source-pinned audit. Not an implementation. Tests/CI NOT RUN.  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**HEAD at write:** 04efc575dbdb9fbf401bbe14701a656e3cb3f526  

## Pins (unchanged)

| Artifact | Blob SHA |
|---|---|
| checker `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` |
| tests `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`) |
| preview `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| SECURITY.md | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Claim

**VERIFIED:** no `attachShadow` guard appears in `FORBIDDEN_SCRIPT`.  
**VERIFIED:** code search for `attachShadow` under `scripts/` returned 0 hits.  
**VERIFIED:** no prior unit file for attachShadow exists.  

This is not U977 (`shadowRoot`). `attachShadow` creates and attaches a shadow root.

## Distinction

Shadow root factory. Distinct from the property.

## M-proposal (owner-gated)

**M978-01:** Consider whether a future static checker should note unrestricted `attachShadow`. Not authorized for implementation in this unit.

## Evidence labels

- Pin SHAs: VERIFIED (re-fetched this session)  
- Absence from FORBIDDEN_SCRIPT: VERIFIED (re-read this session)  
- Code search 0-hits: VERIFIED  
- Tests/CI: NOT RUN  
