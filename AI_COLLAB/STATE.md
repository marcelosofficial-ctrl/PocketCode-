# STATE: PocketCode

Updated: 2026-12-25 after U412–U417 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U417 are documentation-only G2 audits. Another chat finished U406–U411. Latest from this chat: U412 createContextualFragment `415d2f13b4c43b2e0e40dec997b17ad8cd407e3f`; U413 document.open `d4bfc77187ade9c18cfce6fe07ac8c384795dad4`; U414 document.evaluate `256e2b379faf0f0924cc47a31103fa9fde7c3a46`; U415 outerText `a83b351c44d8e94c699bdac8edffd183918856ff`; U416 document.prerendering `f6d75fa7273cd9f8bfc76afef13cb0f7c6d3183d`; U417 XMLSerializer `e88cdde34f9e8220491d02292d83e6fafa331339`. Canonical U411 is `16bd309f977233167a0fee19f30961450a1a43a6`. The DOM_PARSER filename is a pointer, not a unit. `replaceChildren` is required and used. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M412-01–M417-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: fullscreenElement, pointerLockElement, document.wasDiscarded, or document.close.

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
T1–T9 complete. U244–U417 complete as audits. Next G2 boundary audit.
