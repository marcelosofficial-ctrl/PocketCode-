# STATE: PocketCode

Updated: 2026-12-25 after U418–U423 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U423 are documentation-only G2 audits. Latest: U418 fullscreenElement `c49af191c1378e0a9a141e1d545e3883588265b9`; U419 pointerLockElement `6ec00651ff91ff1f8a4026a2612571c712234360`; U420 document.wasDiscarded `a0bee4a1551031c9c2317dc4f5e7d7cea9eb2ae1`; U421 document.close `1692ee43ded5114af39804f2e6d26f308bcbd5e9`; U422 innerText `55caa0aefe843f25dd73912c77721df9afdc543f`; U423 pictureInPictureElement `4d29a603d28b0eb984378ca5166fc5c4fd93d53c`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M418-01–M423-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: requestFullscreen, requestPointerLock, document.visibilityState, or document.exitFullscreen.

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
T1–T9 complete. U244–U423 complete as audits. Next G2 boundary audit.
