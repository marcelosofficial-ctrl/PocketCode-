# STATE: PocketCode

Updated: 2027-01-01 after U1083–U1088. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1083 webgl `275e5c1b3ad9cfb3d815433c0db245f9e151b6eb`; U1084 webgl2 `e63b483f4db1badb033c5d19ee0e77534243e35e`; U1085 OffscreenCanvas `9020be95107b20b0b9fb118a5f3555d867f2b0d6`; U1086 createImageBitmap `de4298862b2e0eda904012bb266301916531a366`; U1087 transferControlToOffscreen `ca43f450222773dfc3e600b20c078c9fd77f3e16`; U1088 getImageData `00e0a8ce93e608d1ede6f6fed8631b72290b2a9b`. Prior batches through U1082 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1083-01 through M1088-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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

## 2026-12-28 v1 web app
Built in `docs/` (D-V1 in DECISIONS.md). Desktop Chromium only; phones NOT RUN; not published. Handoff: `docs/HANDOFF.md`.
