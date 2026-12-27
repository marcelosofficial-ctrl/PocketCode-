# Unit 900 — setAttribute boundary audit

**Date:** 2026-12-27  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**HEAD at start:** 6e85aabe7db1e637fa125721c223079d69702600  

## Pins (unchanged)

| Artifact | SHA |
|---|---|
| checker (`scripts/check_mobile_prototype.py`) | `83b20938a64f38693718e3d394eca012d9a3f59b` |
| tests (`scripts/test_check_mobile_prototype.py`) | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`) |
| preview (`prototypes/mobile-runner/index.html`) | `ea4715d92c53825e835a54dda21828206e8f2946` |
| SECURITY.md | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Finding

**VERIFIED:** no `setAttribute` guard in `FORBIDDEN_SCRIPT`. Code search for `setAttribute` in the repo returned 0 hits. No existing unit file for setAttribute.

setAttribute is a standard method to set attribute values. The checker itself uses setAttribute in the preview for role, but there is no ban on the API. Distinct from getAttribute (U899).

## Distinction

Not U899 (getAttribute).

## M-proposal (owner-gated)

**M900-01:** Consider whether a future checker extension should restrict setAttribute for attributes that could introduce scripts or navigation (e.g., onclick, src). No implementation authorized.

Tests/CI NOT RUN. Documentation only.
