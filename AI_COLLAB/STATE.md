# STATE: PocketCode

Updated: 2026-12-26 after U496, U498, U501, U503, and U505. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U505 are documentation-only G2 audits, except the named gaps. Latest: U496 getCurrentPosition `e1beb4aa924b8592207bbbbab99eda62224f5a45`; U498 sendBeacon `abb7f77d14299a1dece1aa6d7118d721bbc1b3e7`; U501 crypto.subtle `b6c190d8a2de2a0957ba9de382260db18018d9d0`; U503 showModal `5729da0f2a3b3e145105e7106cff2ab27cc417c9`; U505 window.origin `ac61ebf0aa377701a17551532412df3620138bc5`. U497, U499, U500, U502, and U504 were not issued because those filenames already exist. U490–U495 were left unused so the prior handoff's editing names would not clash. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. The `fetch(` ban does not spell `sendBeacon`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M496-01, M498-01, M501-01, M503-01, and M505-01 remain owner-gated. Issue #1 OPEN. Next: watchPosition, crypto.getRandomValues, navigator.serial, navigator.hid, document.activeElement, or checkVisibility.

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
T1–T9 complete. U244–U505 complete as audits except the named gaps. Next G2 boundary audit.
