# G2 M135 matrix — exact-branch and fixture review

**Unit:** 136  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `6d8e2b721fd056690b8702dcc055b6b1d255d9c0`  
**Scope:** exact helper predicates and current fixture coverage; design only.

## Corrections made

- Existing `test_empty_attempt_id_is_rejected` supplies a whitespace-only expected attempt ID; do not duplicate it.
- Existing `test_bool_is_not_a_valid_child_exit_code` covers bool exit codes; retain it and propose only float/string non-integer values.
- Dispatch tests already cover `authoritative=False`, `absence_final=False`, `retention_active=False` and `changed_parameters_rejected=False`. The refined matrix tests truthy non-booleans, which distinguishes literal `is True` from truthiness coercion.
- `test_report_contract.py` has no output-file size scalar case; M135-03 remains a non-duplicate candidate.
- Journal/receipt scalar additions remain excluded until a specific uncovered public entry point is identified.

## Exact fixture contracts

### M135-01 — execution projection

Pins: `execution_projection.py` `f32237c8c5ee5d62b0416b3dd867515ce567c21b`; `test_execution_projection.py` `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1`.

Reuse current `lifecycle(status, attempt=A, producer="coordinator", sequence=3)` and `child(code, attempt=A, producer="direct_child_wait", sequence=2)` factories.

| Field | Invalid fixture | Expected reason |
|---|---|---|
| Lifecycle attempt | `lifecycle("succeeded", attempt=" ")` | `lifecycle_attempt_mismatch` |
| Lifecycle producer | `lifecycle("succeeded", producer=" ")` | `lifecycle_producer_not_authoritative` |
| Lifecycle status | `lifecycle(" ")` | `lifecycle_status_unknown` |
| Exit attempt | `child(0, attempt=" ")` with valid lifecycle | `exit_attempt_mismatch` |
| Exit producer/kind | natural-exit observation with either field blank | `exit_provenance_fields_invalid` |
| Failure attempt | failure observation with blank attempt | `program_failure_attempt_mismatch` |
| Failure producer | failure observation with blank producer | `program_failure_source_not_authoritative` |

For each sequence field (lifecycle, exit, program-failure), vary one field over 0, -1, 1.0, `"1"` and `True`; assert its corresponding sequence-invalid reason. Use 1 as positive control. Do not add signal-number cases; that field has a separate predicate.

For natural-child exit code, test 1.0 and `"1"` -> `INCOMPLETE` / `natural_exit_fields_invalid`. Boolean is already covered. Valid controls: succeeded + child 0 -> PASS; child 1 without lifecycle -> FAIL. Negative integer codes are currently accepted by `_valid_code`; do not invent a nonnegative rule.

### M135-02 — dispatch reconciliation

Pins: `dispatch_reconciliation.py` `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d`; `test_dispatch_reconciliation.py` `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9`.

Reuse `CTX`, `found(**changes)`, `authoritative_not_found(**changes)` and `exact_contract(**changes)`. Change one field per subtest.

| Field | Truthy non-boolean values | Expected action / reason |
|---|---|---|
| `authoritative` | 1, `"true"`, nonempty list; both found/not_found | `hold_unknown` / `provider_lookup_not_authoritative` |
| `absence_final` | same; matching authoritative not_found | `hold_unknown` / `provider_absence_not_proven_final_under_consistency_contract` |
| `documented`, `retention_active`, `same_request_replay_deduplicated`, `changed_parameters_rejected` | 1, `"true"` each independently | `hold_unknown` / `lookup_unknown_and_no_exact_idempotency_contract` |

Use `ProviderLookup("unknown")` for contract-flag cases and keep every unrelated contract field exactly matched. Existing false-value cases are retained, not duplicated. These tests prove only the pure helper's guard, not provider authenticity or actual provider idempotency.

### M135-03 — report output-file size

Pins: `report_contract.py` `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`; `test_report_contract.py` `94769a987c4981e20f423b400e01b3eeae8dde78`.

Fixture: `format_report({"output_files": [{"name": "out.csv", "size_bytes": value}]})`. Values True, False, -1, 1.5 and `"1"` render `- out.csv (unknown bytes)`; controls 0 and 1 render exact sizes. Assert only this line. No artifact cap is implied.

## Evidence and disposition

The target functions are pure projections/formatting helpers; generic mutation snapshots add no value here. Reopen journal/receipt coverage only for a named missing public method.

**VERIFIED:** source/test pins match Unit 135; exact branches and test methods inspected.  
**INFERRED:** proposed cases are absent from cited test methods.  
**NOT RUN:** all tests and CI. No source/test edits or runtime work.  
**G2:** design only; implementation NOT AUTHORIZED. Issue #1 OPEN; seven criteria unchecked.
