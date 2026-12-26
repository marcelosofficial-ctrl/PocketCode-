# STATE: PocketCode

Updated: 2026-12-25 after U400–U405 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U405 are documentation-only G2 audits. Latest: U400 location.reload `fe4ea855e4c6cc27e6d7d7da299f1775141eceda`; U401 location.replace `94078d0aee77ba245e2762dca016c4507886a25d`; U402 getComputedStyle `43a7144a6f351e9cca046c2e3b74f21d18152e01`; U403 matchMedia `3097c14b9474831762e9f4fc31004e9dd9498534`; U404 visualViewport `f074fda602050e8f78a65eb479a3d5fb907b043b`; U405 setHTMLUnsafe `23cebc9967ad66d38fee2b2f1d3aedc797b35aab`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M400-01–M405-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: deviceMemory, originAgentCluster, location.assign, getHTML, parseHTMLUnsafe, DOMParser, createContextualFragment, or document.open.

## Current gates
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. No host/runtime selected.
- G2 units are source-pinned audits; M-proposals owner-gated. Current tests NOT RUN.
- D-01..D-04 remain owner decisions. D-INT selections recorded.

## Product and hard constraints
- Phone-first, provider-neutral, $0 only. GitHub Pages is preview only.
- Explicit paste/import only. Untrusted code needs external constraint.
- Preserve distinct IDs. Unknown evidence never becomes PASS/FAIL by inference.
- PocketCode and RevDev remain separate. No secrets. Stay on this branch.

## Repository and CI
- Active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD.
- Latest known green static run: 51700581396 on 9230ee7 (549 tests OK). Does not execute user code. No current-tree execution evidence claimed.

## Owner research authorization
Public web research is pre-authorized when useful. It does not authorize spend or private-data disclosure. Owner authorized progression past the prior model-only stop and multi-unit documentation passes.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T9 complete. U244–U405 complete as audits. Next G2 boundary audit.
