# STATE: PocketCode

Updated: 2026-12-25 after U279–U284 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U284 are documentation-only G2 audits. Latest: U279 designMode `8f234807264ea50707f25f18e5f523fd71fcd35b`; U280 HTML dialog `142975f4aaa19d9927c4f665609a67c93fdc75a9`; U281 window.open `38558434c311a2cb3c0e16e4b80e61ebb77cc99c`; U282 createImageBitmap `a202300b35c122b728c0fffe7c5f1c6a52d8c4b0`; U283 OffscreenCanvas `7fbdd00c51e304c104741c184f06a0f947d426e5`; U284 adoptedStyleSheets `e08dbfca326e12557472359a24ca863bd78a308b`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M279-01–M284-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: `registerProperty`, `setTimeout`, `startViewTransition`, `requestStorageAccess`, `userAgentData`, `speculationrules`, `navigation.navigate`, or `CSS.highlights`.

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
T1–T9 complete. U244–U284 complete as audits. Next G2 boundary audit.
