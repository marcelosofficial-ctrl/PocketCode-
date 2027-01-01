# STATE: PocketCode

Updated: 2027-01-01 after U1054–U1059. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1054 Gyroscope `483ecb4e8617409719539f04a102e9fd468353c5`; U1055 Accelerometer `5dce5971d8ffa5ee5f83071be304cb966f4c24cd`; U1056 AbsoluteOrientationSensor `250cc894f2a595bafb00b69f150f567b2bf89d0f`; U1057 RelativeOrientationSensor `e121713ae0243c85921ba53c06b717b82838a659`; U1058 LinearAccelerationSensor `7e5c613ac6c8e8d28c1eab500ed14eeb4b854d48`; U1059 GravitySensor `4d5caa6cb0b00196fb7a58a1cf13818ee4448531`. Prior batches through U1053 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1054-01 through M1059-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
