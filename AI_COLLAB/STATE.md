# STATE: PocketCode

Updated: 2026-12-25 after U394–U399 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U399 are documentation-only G2 audits. Latest: U394 Periodic Background Sync `5b0b5606f30e0080f833a38ca3043f5af1f1498b`; U395 document.forms `531a6c03808b16565308f6ef0efef3c239cc5431`; U396 window chrome bars `770ce80f2fd4b855138290bc3e887d6078a26b57`; U397 requestVideoFrameCallback `dc5f38baa9c4915121731ecf3fb09c02c57c365b`; U398 scheduler.yield `b7b9c05309238b8d506c509a4cc0e8a8946d0f33`; U399 getSelection `87ef048334b2adda5197914a298c94ed3fe6f237`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M394-01–M399-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: location.reload, location.replace, getComputedStyle, matchMedia, visualViewport, setHTMLUnsafe, deviceMemory, or originAgentCluster.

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
T1–T9 complete. U244–U399 complete as audits. Next G2 boundary audit.
