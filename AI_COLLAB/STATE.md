# STATE: PocketCode

Updated: 2026-12-27 after U976–U983. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U976 getRootNode `6894c962230b9f0a99ea28c86a675fba0c81e096`; U977 shadowRoot `e4f24f1b1a706ddb76ebba7d2c3c40e2d9550258`; U978 attachShadow `0e29df0dad1cc4dda6ff988991ac84c84a248e29`; U979 getElementById `201158b073d8c3474f3c51b3afe4c4c419bddd93`; U980 getElementsByClassName `622a99e4366b568e5abd83bf04751fa534dd1843`; U981 querySelector `85769823abd588e6a1ec99749475409e8f816bbe`; U982 querySelectorAll `99edf4ae8128c63fbddce971fa71e59d505c18e4`; U983 assignedNodes `8960048702461ae1228d5459445883fea14ba175`. Prior batches U694–U975 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M976-01 through M983-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
