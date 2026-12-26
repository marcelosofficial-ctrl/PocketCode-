# STATE: PocketCode

Updated: 2026-12-26 after U506, U507, and U510–U514. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U506 watchPosition `aec4d09e23343cb21dea775a367516f2f6f8cd51`; U507 crypto.getRandomValues `fed55cc624b20b9a5f90ec5e42e03bdad51f1a8d`; U510 document.activeElement `71395ec58ab35535da5cdd96d1a70ba1781d71f3`; U511 checkVisibility `9d53d50e13d828e07ed629956f2b749fa6767edd`; U512 reportError `2afa7afa461ea7b64593c574fb01d4f0ec96a13f`; U513 navigator.userAgent `f407cde0dbf26240d0839a76f4a727df041a659e`; U514 getBattery `9d3424888e4b9a1d9100a2e0ba3d1de6527771b3`. U508, U509, and U515 were not issued because serial, HID, and screen.orientation files already exist. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M506-01, M507-01, and M510-01 through M514-01 remain owner-gated. Issue #1 OPEN. Next: crypto.randomUUID, navigator.keyboard, navigator.vibrate, document.fullscreenElement, document.pointerLockElement, or performance.now.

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
