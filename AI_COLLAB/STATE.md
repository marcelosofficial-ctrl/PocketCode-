# STATE: PocketCode

Updated: 2026-12-25 after U311–U316 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U316 are documentation-only G2 audits. Latest: U311 navigator.bluetooth `81db4c05dca0f3569e98e81a5b54359cd3a40173`; U312 navigator.usb `47a2c7abab1442f7636dd856df61416b87fec2f3`; U313 navigator.serial `03dc02a1871509c844fbe7495833d531fa69461f`; U314 speechSynthesis `d6be24a03bbc84d5b4977d0a53ca7d997b7cb7ba`; U315 document.hasFocus `50c5ed0e56c00827651e58efaadcc3b15c95539e`; U316 navigator.share `6eafecdd91309b57c9ee27d45ab684eb585a6102`. scheduler.postTask was already U270. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M311-01–M316-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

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
T1–T9 complete. U244–U316 complete as audits. Next G2 boundary audit.
