# STATE: PocketCode

Updated: 2026-12-27 after U843–U848. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U843 cancelIdleCallback `49a5cdb4a23fc778e7d41c8256999b95592db5a6`; U844 requestAnimationFrame `66189e28095eeae9c540e58070e677633f6c8e80`; U845 MutationObserver `ef2286c4d0e7354d4f8a873c9dbec47fed44d48e`; U846 IntersectionObserver `3e9817924f2f282afda1cbd016a038745fe525fe`; U847 crypto.randomUUID `a95c8477a0275bfeb9d7339b0f30932b09ef559c`; U848 TextEncoder `81d40543802d5a6c63bc479852b5a2ce9dee56e4`. Prior batches U694–U842 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M843-01 through M848-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
