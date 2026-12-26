# STATE: PocketCode

Updated: 2026-12-25 after U436–U441 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U441 are documentation-only G2 audits. Latest: U436 exitPointerLock `43c7025350f7ee9145da4bfc5844bf3c9b981675`; U437 visibilitychange `628e4c349e5cf39bf45f41f879dc5cbe1fa0071b`; U438 createWritable `423005cf18ec6256d04b5eb88a48b061e67e4545`; U439 getFile `fdb98a8de97783f1841f5fade0e7ac5f5a18debb`; U440 exitPictureInPicture `b11c734a23b14e1ec76fe3c90518ded4f3406a01`; U441 hasStorageAccess `8a4f990553f8604e594122575d7a5426ccf202ae`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M436-01–M441-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: requestStorageAccess, or other File System Access handle methods.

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
T1–T9 complete. U244–U441 complete as audits. Next G2 boundary audit.
