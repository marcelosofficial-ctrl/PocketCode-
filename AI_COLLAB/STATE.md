# STATE: PocketCode

Updated: 2026-12-27 after U904–U911. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U904 parentNode `faca1f030146d240540b3c7c5ef5fd77385e45a2`; U905 parentElement `b306f660cbf32bb4155cc59bdd14e819c895540f`; U906 nextSibling `7a00ee124e61aba9535e3f0bb8ee16110c51e57b`; U907 previousSibling `23e20d466b9b6237dfbb42552b64c05b36716ab5`; U908 firstChild `dcb13a31e71850edb996481a4c4d57e62ad1c92d`; U909 lastChild `fc3052309bd6a262103c2d113a9c3ffd28d70d76`; U910 childNodes `2d717e0af363d870f6d0b079ecb9b58a6957973b`; U911 children `06881c263406bf9e2949624d83e4df479acdf2be`. Prior batches U694–U903 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M904-01 through M911-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
