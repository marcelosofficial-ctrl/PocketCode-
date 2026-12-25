# STATE: PocketCode

Updated: 2026-12-25 after U289–U292 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U292 are documentation-only G2 audits. Latest: U289 userAgentData `646a6dbea6d2a4d892ac6f1247d50a9f2fac7744`; U290 speculationrules `b1ea627492689fd6b80a1227d4a91eaa4893556c`; U291 navigation.navigate `d15098f1ed37be09a6714fbd31b8900d517e3a91`; U292 CSS.highlights `4015c2fb29c7fe3be9a25e67132cb233a2cf5991`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M289-01–M292-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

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
T1–T9 complete. U244–U292 complete as audits. Next G2 boundary audit.
