# Unit 58 — T8 historical/current compatibility wording audit

**Scope:** Source-only cross-check of the pinned T8 format-1 inventory against the current-branch conformance inventory, decision/evidence matrix, conceptual contract, decision register and owner response packet.

## Verified distinction

The T8 source inventory pins formatter, test and specification blobs at historical commit `1b0e8fa422a290a62989d60bfeb610ec8a788d4b`. Unit 57 verified those exact blobs in that commit and verified that all three paths have since drifted on the active branch. The current formatter still emits format 1, with the `Request manifest:` display line added at `06497fc`; the active specification crosswalk was added at `7273c6a`.

The source inventory records historical source behavior and Git blob identities. It does not contain a formatter execution, exact rendered Unicode/UTF-8 bytes, output length/digest, golden fixture, consumer-compatibility result or owner-approved compatibility target. The current-branch source delta is separately described in the inventory and decision matrix.

## Exact stale or ambiguous claims found

1. **Baseline, lines 5 and 34:** “current formatter contract” and “implementation currently uses” can be read as describing the active branch. The pinned source is historical and the active formatter has since changed. Clarified both statements as behavior observed at the pinned historical revision.
2. **Conformance inventory, T8 row and disposition:** “READ-ONLY BASELINE ... NOT CAPTURED” / “baseline ... not captured” conflated the already-recorded historical source inventory with the still-uncaptured rendered bytes. Reworded to say the historical source inventory is recorded and exact rendered bytes remain NOT CAPTURED.
3. **Decision/evidence matrix, recommendation 4 and disposition:** “existing format-1 bytes can be captured ... now” / “baseline can be captured” was imprecise after the source inventory was created and risked treating source pins as output bytes. Reworded to identify the recorded historical source inventory and keep rendered bytes explicitly NOT CAPTURED.
4. **Conceptual contract, T8 disposition:** “read-only ... baseline ... not captured” was stale/ambiguous. Reworded to distinguish the recorded historical source inventory from uncaptured rendered bytes.
5. **Deterministic test specification, T8 source guard and execution order:** “baseline capture ... before formatter changes” was stale as a current-source instruction. It now preserves historical pins and requires owner approval plus separate authorization for rendered-byte fixtures.
5. **Deterministic test specification, T8 source guard:** “Capture baseline from current source before snapshot” no longer described the present state. Replaced it with the already-recorded historical source-pin status and the continuing rendered-byte/golden-approval gate.

## Cross-document checks that remain aligned

- Decision register D-INT-04: a read-only source baseline is independent; golden assertions require an owner-approved compatibility target.
- Owner response packet: source capture and rendered-byte/golden approval are distinct; format choice remains owner-owned.
- Active inventory and matrix: the current digest-line source delta is documented; it is not a recomputed digest, receipt binding or compatibility proof.
- T7 remains blocked on receipt projection, serialization, byte bounds and publication-key scope.
- T8 exact rendered bytes remain NOT CAPTURED; golden acceptance remains BLOCKED pending owner approval.
- D-INT-01..05 remain OPEN. No report format, verdict precedence, migration, owner choice or acceptance gate changed.

## Disposition

Wording corrections are documentary only. Historical blob pins remain unchanged. No formatter or test was executed; no rendered bytes or golden fixture were created. No code, tests, workflows, issues or PRs changed. CI/device/host NOT RUN.
