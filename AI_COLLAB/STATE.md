# STATE: PocketCode

Updated: 2026-12-25 after U406–U411 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U411 are documentation-only G2 audits. Latest: U406 deviceMemory `3edccdfd4534bb96271155310ddba9b0a895e416`; U407 originAgentCluster `2a1e802c0185ca7dcbae60021665c727f2a2029a`; U408 location.assign `226c480a2a746cdab984c4326c085430ac74d8b4`; U409 getHTML `94d5c1de2bd650024218a6ca2363e81ab566e009`; U410 parseHTMLUnsafe `dd3b3b4f67c1a6c2e5be793ab7f7ef172cb633b3`; U411 DOMParser `16bd309f977233167a0fee19f30961450a1a43a6`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M400-01–M411-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: createContextualFragment, document.open, document.evaluate, outerText, or document.prerendering.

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
T1–T9 complete. U244–U411 complete as audits. Next G2 boundary audit.
