# STATE: PocketCode

Updated: 2027-01-01 after U1012–U1017. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1012 getBattery `9074da086cce2455d52fc5e3293b5e327b2b007c`; U1013 navigator.connection `a2429411ff42258e912c0320b38077d121204c20`; U1014 wakeLock `9183dfbcf8d6d8f9a62d41b68c899fe6fd24f8d9`; U1015 navigator.keyboard `1a9c568a7000e8486ae8c191ef581cf2536555d1`; U1016 credentials `0d185ca95867213e962b2dddb58c25509c5095fa`; U1017 PaymentRequest `5e6c549b54d4254f16c088d4bed11ab05673ec5e`. Prior batches through U1011 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1012-01 through M1017-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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

## 2026-12-28 v1 web app
Built in `docs/` (D-V1 in DECISIONS.md). Desktop Chromium only; phones NOT RUN; not published. Handoff: `docs/HANDOFF.md`.
