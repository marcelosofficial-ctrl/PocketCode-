# STATE: PocketCode

Updated: 2026-12-25 after U430–U435 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U435 are documentation-only G2 audits. Latest: U430 requestPointerLock `df16e4092dcfd72a0807b2b65eb9fdf27d934e6c`; U431 exitFullscreen `6909cb332382e459ff25e0f1744d9d35aadd941d`; U432 document.visibilityState `a17ecc4934e12a05257df7eba4dcf7881a62e1d3`; U433 requestPictureInPicture `93a3924cd67ec5a2246e5f2812b820af056ac426`; U434 document.hidden `2a0a2036eadccdcb39038de6182a4f99a84c1506`; U435 showDirectoryPicker `634dbf423c6b808e621bdd5e92c9d5fe78b04f41`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M430-01–M435-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: exitPointerLock, visibilitychange, or createWritable.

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
T1–T9 complete. U244–U435 complete as audits. Next G2 boundary audit.
