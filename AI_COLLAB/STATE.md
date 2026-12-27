# STATE: PocketCode

Updated: 2026-12-27 after U849–U855. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U849 cancelAnimationFrame `a4a9b45d0528307ad4daf5eb4953c011ec20d8b7`; U850 ResizeObserver `99396a9cc1bf41b86f2e3e70def37141c5ecf477`; U851 PerformanceObserver `78f3c0fc1b82b61d5ea6ef87bf636013c7280aa6`; U852 TextDecoder `43554f29377e4d9cc7082fec210ca10034b2e151`; U853 performance.memory `7325dab053083c9ee223c353b651d0e040717ae0`; U854 fetchLater `04f95610b02dfec2320985cd022f3726a14aaec2`; U855 DOMParser `6ed51430387659f6029f853df1d7972041b9ef88`. Prior batches U694–U848 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M849-01 through M855-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
T1–T9 complete. Next G2 boundary audit.
