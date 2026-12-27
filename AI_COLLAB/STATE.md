# STATE: PocketCode

Updated: 2026-12-26 after U828–U832. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U828 performance.getEntriesByType `be7df89d7ef004c85666a6ff6b504f2848840c68`; U829 performance.getEntriesByName `20613f78e8435b169245217ed19e1bde19842744`; U830 navigator.permissions `0f52acd3f73030242baf8cf23ea0f4250a1fd60f`; U831 document.adoptNode `bccd4f10b457eaa9303998880398cd5ccc18db0a`; U832 structuredClone `0cfe48e504e54f243892be9efd3f766f6320e326`. Prior batches U694–U827 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M828-01 through M832-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
