# STATE: PocketCode

Updated: 2026-12-27 after U880–U887. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U880 blur `0a99de962670d4d46df830e5e5c3fdb116934927`; U881 getElementsByTagName `1a0472349565d19864d3e25234e4e75779fc2e8a`; U882 matches `51e34475c67068becb376bab3df241fcd73e3e8e`; U883 contains `e6d7879c616a9b4749d23c380a20808856883381`; U884 window.frameElement `93157268a6839fcf16ea1d9e866b503dc34aeaa5`; U885 addEventListener `20b9b0577b79f5aa012f8db27d9dd0af937d1c3b`; U886 Range `e08585fc4cbb363b7698531ac1a07e467ef1f796`; U887 getElementsByClassName `bd5590b709b0799c208e968113a42cb649640012`. Prior batches U694–U879 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M880-01 through M887-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
