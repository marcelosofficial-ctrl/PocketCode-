# Unit 59 — T8 owner packet and decision-register wording audit

**Scope:** Source-only reconciliation of D-INT-04/T8 language in the owner response packet and decision register against the pinned T8 inventory, Unit 57 pin revalidation and Unit 58 wording audit.

## Findings and corrections

1. **Decision register, dependency map item 4:** “a read-only format-1 baseline is independent” did not state that the historical source inventory is already recorded. Clarified that it is recorded independently and exact rendered bytes remain NOT CAPTURED; golden assertions still await owner approval.
2. **Owner response packet, D-INT-04 consequences:** “A read-only source capture may document the current output” could conflate historical Git source pins with a formatter execution/current-branch output. Replaced it with the precise distinction: the T8 inventory pins historical source blobs; Unit 52 records the 06497fc source delta; neither captures rendered bytes or approves compatibility.
3. **Owner response packet, D-INT-04 unblocks:** “A read-only format-1 source baseline can be recorded” was stale because that inventory already exists. Updated it to say the historical source inventory is recorded, rendered bytes remain NOT CAPTURED and golden assertions remain BLOCKED pending an owner-approved target.
4. **Owner response packet, grouped evidence/report statement:** clarified that D-INT-04 gates T7 and T8 golden assertions, not the already-recorded historical source inventory; exact rendered bytes remain NOT CAPTURED.

## Reconciliation against owner choices

- D-INT-04 options A (freeze format 1), B (versioned evolution), C (other) remain unchanged and unselected.
- The owner still must specify immutable report projection, UTF-8/newline/escaping rules, bounds, exact-byte digest/length semantics, publication-key scope and whether recipient acknowledgement is out of scope or requires receiver evidence bound to the exact digest.
- T7 remains BLOCKED on receipt projection, serialization, bounds and key scope.
- T8 source inventory remains historical and read-only. Exact rendered bytes are NOT CAPTURED; golden acceptance remains BLOCKED pending owner approval.
- T3/T4 execution retry versus publication retry, verdict precedence and CASE-04 are unchanged.
- D-INT-01..05 remain OPEN. No compatibility policy, migration, owner choice or acceptance gate was inferred.

## Disposition

Documentary wording corrections only. Historical pins and source inventory were not refreshed. No formatter/tests were executed; no output bytes or golden fixture were created. No code, tests, workflows, Issue #1 or PRs changed. CI/device/host NOT RUN.
