# Unit 61 — T8 conformance inventory and decision-matrix wording audit

**Scope:** Source-only cross-check of the conformance gap/test inventory and decision/evidence matrix. Compared both against the historical T8 source pins, Units 57–60 wording audits, the owner packet and decision register.

## Findings

1. **Conformance inventory, dependency boundary:** The phrase “not a read-only format-1 baseline” was imprecise after the historical source inventory had already been recorded. It could be read as treating the inventory as a future activity rather than a completed source-only record. Replaced it with “not recording the already-established historical source inventory.” D-INT-04 continues to gate T7 and T8 golden compatibility assertions, not the historical source inventory itself.

2. **Conformance inventory, T8 row and status:** Already distinguishes the `06497fc` formatter source delta from the pinned historical source blobs, explicitly says exact rendered bytes are NOT CAPTURED, and keeps golden acceptance BLOCKED on the D-INT-04 compatibility target. It correctly limits the cited tests to display/placeholders and source-text non-echo; they do not establish golden bytes, receipt binding or consumer compatibility. No further edit required.

3. **Decision/evidence matrix, D-INT-04 row:** Correctly separates the current formatter/source delta and lexical digest display from publication payload identity, receipt binding and receiver acknowledgement. Its T8 clause keeps exact rendered bytes NOT CAPTURED and golden acceptance owner-gated. No conflation found.

4. **Decision/evidence matrix, dependency/order and disposition:** Explicitly states that the historical source inventory is already recorded independently, that source pins are not output bytes, and that rendered format-1 bytes remain NOT CAPTURED. T7 payload/key semantics remain a separate D-INT-04 prerequisite. The final disposition preserves the same distinction. No edit required.

## Reconciled status

- Historical T8 source inventory and blob pins: RECORDED; unchanged.
- Current formatter source delta: documented separately; not a rendered-output capture.
- Exact rendered format-1 bytes/golden snapshot: NOT CAPTURED.
- T8 golden compatibility acceptance: BLOCKED pending owner-approved compatibility target.
- D-INT-04 A/B/C: OPEN and unselected; T7 remains BLOCKED.
- Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

No owner choice, format, migration, payload contract, acknowledgement policy, verdict precedence or acceptance gate was inferred. No source pins were refreshed; formatter/tests, CI, device and host were NOT RUN. No code, tests, workflows, issues or PRs changed. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.
