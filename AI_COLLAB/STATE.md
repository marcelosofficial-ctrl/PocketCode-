# STATE: PocketCode

Updated: 2026-12-25 after U273–U278 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U278 are documentation-only G2 audits. Latest: U273 titlebar-area CSS `f0309042c062bfab552f883bce9196d51f4287fb`; U274 Fenced Frames `5cec8a5f985d7e573b121ca6380a8875731b9f8b`; U275 Topics `0dad90650c021ee3a2a9d0abadbb9556117c5499`; U276 Attribution Reporting `e163f067e0372d98e1fae9dcecd0910d1c231a89`; U277 Popover `7b8beae14f02d20aaf725fe9a30329246d57a86d`; U278 requestIdleCallback `676cb4b6643bedf5cfc57b9ff9cb77b4a0e35a86`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M273-01–M278-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: `designMode`, dialog / `showModal`, `window.open`, `createImageBitmap`, `OffscreenCanvas`, `adoptedStyleSheets`, or `registerProperty`.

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
T1–T9 complete. U244–U278 complete as audits. Next G2 boundary audit.
