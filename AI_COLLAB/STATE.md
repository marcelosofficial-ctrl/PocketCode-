# STATE: PocketCode

Updated: 2026-12-25 after U448–U453 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U453 are documentation-only G2 audits. Latest: U448 leavepictureinpicture `6e48040bc04b38abaa1eea481966ec9f04e04a54`; U449 setPointerCapture `43ef1f025b83c8b973df52b7c1f299b17bd33020`; U450 releasePointerCapture `5c4027e595e03db1349ae722baaaf13be93eceda`; U451 requestStorageAccess `b882cda03b75974f7c90a0699e0138ce809e49d5`; U452 navigator.storage `d50477a0565c7f540d57a306a13735af87ae0ac5`; U453 launchQueue `e977db2e7c2fe0cf955235f74d0330e3c21a691a`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M448-01–M453-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: storage.estimate, storage.persist, importNode, moveBefore, or webkitdirectory.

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
T1–T9 complete. U244–U453 complete as audits. Next G2 boundary audit.
