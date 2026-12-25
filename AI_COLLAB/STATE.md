# STATE: PocketCode

Updated: 2026-12-25 after U294–U298 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U298 are documentation-only G2 audits. Latest: U294 history.pushState `cc2e68f25b2b811749fc5b6d972ba07e36c3cd11`; U295 IntersectionObserver `2840b6a069eea951aeb6db3eb7e95ed72f36d16b`; U296 ResizeObserver `be5bf5cb53d35d78ce1ec3f46691caf3e9760858`; U297 MutationObserver `68b01c536b2c03e14a3e0dc752daa1323bde5273`; U298 BroadcastChannel `3b5d11b5fe664655ce9ad3efc25919da9424dc04`. document.cookie was already U261. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M294-01–M298-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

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
T1–T9 complete. U244–U298 complete as audits. Next G2 boundary audit.
