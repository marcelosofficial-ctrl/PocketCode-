# STATE: PocketCode

Updated: 2027-01-01 after U1048–U1053. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1048 geolocation `5932e409e38a96fe9e6388f67aeaeda174819f07`; U1049 deviceorientation `cd67bfe872a5060398046a57f772342ebefaf876`; U1050 devicemotion `89949de47da1fa532f7f74ab7f4571c38c8d7091`; U1051 AmbientLightSensor `4b652133a05f68cf56b74d8cd27401fba31a41d2`; U1052 ProximitySensor `ccf23f76840219de770ad8b7fdf4f5528713212d`; U1053 Magnetometer `530a8f73279559c53d1434819320957302ba1d8d`. Prior batches through U1047 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1048-01 through M1053-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
