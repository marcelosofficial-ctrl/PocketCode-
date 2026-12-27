# STATE: PocketCode

Updated: 2026-12-27 after U888–U895. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U888 click `db291421df9d047c37e768c797b7a20ea26a0e92`; U889 document.activeElement `4f9bb47b6892729b6d17932b12b5a906dfcf91b6`; U890 textContent `df169c8500d6406caceab5c6fb796874b58d70b4`; U891 document.createRange `2ae43de03c4baabaff4cf7d42cb798e91a9df819`; U892 window.frames `bd3d7e75f42c4cdce1a6ce78ad5173275ef7b670`; U893 nodeType `764ab561882da2bf4543f7536a9df200994ccb15`; U894 innerText `4245cdd7485897cb209d466f38d6eee09c0165c8`; U895 Selection `57e7efe50c8d4994522efcadcd2470abd8841772`. Prior batches U694–U887 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M888-01 through M895-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
