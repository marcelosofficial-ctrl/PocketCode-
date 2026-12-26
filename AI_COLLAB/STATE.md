# STATE: PocketCode

Updated: 2026-12-25 after U373–U375 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U375 are documentation-only G2 audits. Latest: U373 navigator.mimeTypes `41bbc5ea3009a80b93f20834a12351498e821e6a`; U374 document.implementation `cdad8abca7428acc46b8df3f32af2ea28a60cc13`; U375 window.screen `c7da03ffc72ec5555a8966b488e0bdee34497f3b`. scheduler.postTask was already U270. WebAuthn was U227; PaymentRequest was U217; Battery was U241; Vibration was U219; Gamepad was U220; visibilityState was U320; pushState was U294; userAgentData was U289; designMode was U279. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M373-01–M375-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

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
T1–T9 complete. U244–U375 complete as audits. Next G2 boundary audit.
