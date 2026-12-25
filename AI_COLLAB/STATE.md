# STATE: PocketCode

Updated: 2026-12-25 after U322–U324 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U324 are documentation-only G2 audits. Latest: U322 navigator.presentation `884bfa8580da48e864e338e6b6858e67e5440495`; U323 caches `0a8edab1a42ff7b27eef3a483bf285151d178efe`; U324 navigator.wakeLock `73ec720e1344e19b3d8c1a779742013208353548`. scheduler.postTask was already U270. WebAuthn was U227; PaymentRequest was U217. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M322-01–M324-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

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
T1–T9 complete. U244–U324 complete as audits. Next G2 boundary audit.
