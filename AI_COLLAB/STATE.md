# STATE: PocketCode

Updated: 2026-12-27 after U864–U871. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U864 history.state `a9b2adffc56dac7ef9aa13503d524c1305de6327`; U865 window.opener `6d35ec95702700277d339da2b0aa1463f8c86357`; U866 window.parent `ae626c2bf59cfad34c65880c77e1b8fedae015f5`; U867 document.createAttributeNS `91fc9566f93398c69c45fe92169631cb1ead8011`; U868 querySelector `e0a1d6683bccd768216fc5923eb8c6d642f18972`; U869 scrollIntoView `74bcc6134d115230824616e6904b6cb70a19813d`; U870 CustomEvent `17929e14440e6328c0f8eec9f4c0e10ed7e33470`; U871 dispatchEvent `d8aded43febf024b883b9d7e18aff41b4ecb4cac`. Prior batches U694–U863 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M864-01 through M871-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
