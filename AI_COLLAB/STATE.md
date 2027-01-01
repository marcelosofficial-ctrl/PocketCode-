# STATE: PocketCode

Updated: 2027-01-01 after U1018–U1023. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1018 contacts `df9e25c7bd273e7dcf27fb263344730d580fdd35`; U1019 navigator.hid `f771ab05e94df66f0e78963e712eb659a5917fa5`; U1020 requestMIDIAccess `dda019585331ae9adae1b533cb7fec01d1d7e6f3`; U1021 getGamepads `92511c47062f5c8ab89eeb71f481209fcd0f6e3f`; U1022 PresentationRequest `ceb050fabc4fcdb0e23ef18ed1414659221e578c`; U1023 virtualKeyboard `85cab0870901cf2990f0a9eb5debd6a3928c9ff6`. Prior batches through U1017 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1018-01 through M1023-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
