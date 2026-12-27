# Unit 896 — outerText boundary audit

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

**VERIFIED:** no `outerText` guard in `FORBIDDEN_SCRIPT`. Code search for `outerText` in the repo returned 0 hits. No existing unit file for outerText.

outerText is a non-standard property historically related to text content of an element (similar to innerText but including the element's own markup in some implementations). It is distinct from the innerHTML/outerHTML bans and from the textContent/innerText units.

## Distinction

Not U890 (textContent). Not U894 (innerText). Not the innerHTML/outerHTML bans.

## M-proposal (owner-gated)

**M896-01:** Consider whether a future checker extension should treat `outerText` reads/writes as equivalent to textContent/innerText for untrusted filename or source rendering paths. No implementation authorized.

Tests/CI NOT RUN. Documentation only.
