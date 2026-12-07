# G2 direct verdict projection sequence-validation audit

Date: 2026-12-07  
Unit: 144  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Exact reviewed head: `6289ee25284d0adac08d4b0ae811f409f5b2115f`

## Scope and source pins

Source/test coverage audit only; no verdict, ordering, trust, authentication, persistence or runtime changes.

- `scripts/execution_projection.py` — `f32237c8c5ee5d62b0416b3dd867515ce567c21b`
- `scripts/test_execution_projection.py` — `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1`

## Current behavior (VERIFIED by source review)

Public `project_verdict` validates each non-null observation's sequence through shared `_valid_sequence`: integer, not boolean, greater than zero. Invalid lifecycle, exit and program-failure sequences yield INCOMPLETE with respective reasons: `lifecycle_sequence_invalid`, `exit_sequence_invalid`, and `program_failure_sequence_invalid`.

Focused `ProjectionTests` directly checks a boolean sequence only for `LifecycleObservation`. It has no zero, negative, float or string sequence cases, and no invalid-sequence vectors for `ExitObservation` or `ProgramFailureObservation`. This finding is limited to the shared validator's direct entry-point coverage.

## Proposed test-only delta M144-01

Add table-driven direct `project_verdict` cases for each observation sequence:

1. Lifecycle: `0`, `-1`, `1.0`, `"1"`; retain the existing `True` test.
2. Exit: those four values plus `True`.
3. Program failure: those four values plus `True`.

Use otherwise valid observation fields and matching expected attempt ID. Assert INCOMPLETE and the exact reason above for each vector. Retain or add a valid positive-integer control for each observation type so fixtures are proven valid.

## Boundaries and exclusions

- Do not change `_valid_sequence`, sequence ordering/uniqueness, cross-observation monotonicity, deduplication or event-journal policy.
- Do not infer authentication, trusted producer identity, authoritative sequence allocation, durable ordering or cross-process safety from pure-helper tests.
- No D-01..D-04-dependent projection, lifecycle or policy expectations.
- Source/tests unchanged. Tests, CI, browser, device, provider and runtime checks NOT RUN.
- G2 remains design-only; source/test implementation unauthorized. Issue #1 remains OPEN with seven unchecked acceptance criteria.

## Resume

Unit 144 is DONE as an audit. Next: Unit 145, continue exact-head public-helper inventory, first refreshing source/test pins and avoiding M135–M144 duplicates.
