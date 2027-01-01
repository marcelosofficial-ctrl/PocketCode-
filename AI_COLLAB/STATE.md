# STATE: PocketCode

Updated: 2027-01-01 after U1124. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest G2 audits: U1119 getCurrentPosition `997a942635d6852a2c027648df9fc158e23d31c6`; U1120 watchPosition `e174cc845fb3df75494e164d855c6c3051a8370c`; U1121 clearWatch `59b9c8f625fa7bf4dec2e59daaccbf6fb4ba2ee2`; U1122 Position `d45dd1a8c4c3e943226c78229ffea1e5442d632a`; U1123 Coordinates `047b98a58efb57440e90f0451c7f310798f2c2dc`; U1124 MediaDevices.enumerateDevices report commit `46260d0812c22a8052d31cae280affaf6d347406`. Prior batches through U1117 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1119-01 through M1124-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
