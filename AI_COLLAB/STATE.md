# STATE: PocketCode

Updated: 2027-01-01 after U1024–U1029. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1024 BarcodeDetector `c9dd79bdfba76228207c7ff3959d72ab10358414`; U1025 NDEFReader `6854a444ac2833351897c4b78352b0fc8ddf4f88`; U1026 IdleDetector `40893fecc411dcd2f65c4d30d607bc0d86b1fb7d`; U1027 showDirectoryPicker `19180d8ba966bab083a6630f7744d7c19d6118f2`; U1028 windowControlsOverlay `ca0d5470547d838c6f9090ee952b533d1f7a365e`; U1029 managed `792c4c769ce13cf29add8d669b34ef76b6b40c22`. Prior batches through U1023 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1024-01 through M1029-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
