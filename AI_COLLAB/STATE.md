# STATE: PocketCode

Updated: 2026-12-25 after U442–U447 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U447 are documentation-only G2 audits. Latest from this chat: U442 fullscreenchange `47405cc20cda73461eecd11e40c8fecb19671d95`; U443 pointerlockchange `a4298ea0504889a3020cc77e0392fd10a911c220`; U444 pictureInPictureEnabled `ad298016464649a64fb32dacb29acd420fafa097`; U445 fullscreenerror `421472257cce645fd33ccb980c3659f8f6d270d9`; U446 pointerlockerror `f6819ca04981f82cd2358901bf89e51d423df171`; U447 enterpictureinpicture `5e54ebb0abb528c80afcb248a7a2f912336a8967`. Another chat finished U436–U441. The VISIBILITY_STATE filename is a pointer to canonical U432 `a17ecc49`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M442-01–M447-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: leavepictureinpicture, setPointerCapture, releasePointerCapture, requestStorageAccess, navigator.storage, or launchQueue.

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
T1–T9 complete. U244–U447 complete as audits. Next G2 boundary audit.
