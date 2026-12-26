# STATE: PocketCode

Updated: 2026-12-26 after U610 and U615–U617. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U610 navigator.userActivation `7bd7535369081d490aac09f0105888052a3552ff`; U615 navigator.wakeLock `59e6a7e42a4c950578539d55abd42086583ff01d`; U616 queryLocalFonts `99aabc8a5d553633a0809c37c064230260540463`; U617 navigator.canShare `55ea8e96b4b10e85035c44ea429d632a6abeacad`. U611–U614 were not issued because userAgentData, crossOriginIsolated, isSecureContext, and navigator.storage files already exist. U604–U609 were left unused. An onLine file already exists. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. The `fetch(` ban does not spell `canShare`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M610-01 and M615-01 through M617-01 remain owner-gated. Issue #1 OPEN. Next: getHighEntropyValues, SharedArrayBuffer, document.hasStorageAccess, navigator.setAppBadge, speechSynthesis, or window.getScreenDetails.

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
