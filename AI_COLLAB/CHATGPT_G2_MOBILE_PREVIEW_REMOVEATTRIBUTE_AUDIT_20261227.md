# Unit 901 — removeAttribute boundary audit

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

**VERIFIED:** no `removeAttribute` guard in `FORBIDDEN_SCRIPT`. Code search for `removeAttribute` in the repo returned 0 hits. No existing unit file for removeAttribute.

removeAttribute is a standard method to remove an attribute. Distinct from setAttribute (U900) and getAttribute (U899).

## Distinction

Not U900 (setAttribute). Not U899 (getAttribute).

## M-proposal (owner-gated)

**M901-01:** Consider whether a future checker extension should monitor removeAttribute for integrity-related attributes. No implementation authorized.

Tests/CI NOT RUN. Documentation only.
