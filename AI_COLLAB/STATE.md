# STATE: PocketCode

Updated: 2026-12-27 after U896–U903. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U896 outerText `cff04e54ea2e955594ea5671da3270607fb37485`; U897 nodeName `7d534308de1259d3942881e12b640d90b36239f6`; U898 tagName `16f838706c647809c67eac3d1023c24f2d23124a`; U899 getAttribute `2f58cb2cfafc57529f60d1a4f2537f21148d2e0d`; U900 setAttribute `397701fed61c965bbeb066f2f7fcf62bb019371a`; U901 removeAttribute `7c4c2cf3eb82ee2cfc2c679c66ad147308760256`; U902 hasAttribute `1d21489335a2fc8a0d0b589e358c528183c201fe`; U903 className `c78b0372dc1bd4bd2c37a1bcc42459db5caf0ef6`. Prior batches U694–U895 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M896-01 through M903-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
