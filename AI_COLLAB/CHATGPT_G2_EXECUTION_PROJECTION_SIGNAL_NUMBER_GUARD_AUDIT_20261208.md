# Unit 181 — execution-projection signal-number guard audit

Date: 2026-12-08  
Repository: marcelosofficial-ctrl/PocketCode-  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited source HEAD: `754d9f9d1e4cde2ca9b2f57335fef55aef3e33ea`

## Exact source and test pins

- `scripts/execution_projection.py`: `f32237c8c5ee5d62b0416b3dd867515ce567c21b`
- `scripts/test_execution_projection.py`: `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1`

## Scope

This is a narrow exact-head review of the public `project_verdict()` helper's `signal_terminated` input validation. It does not select a runner, platform, signal namespace, or execution-host contract.

## Verified current behavior

- A `signal_terminated` observation must come from `direct_child_wait` or `provider_child_wait`.
- Its `exit_code` must be `None`; its `signal_number` is validated by `_valid_sequence()`, which accepts positive integers and explicitly excludes booleans.
- Invalid signal fields return `INCOMPLETE` with reason `signal_fields_invalid`; the helper does not convert the signal number into a child exit code.
- Existing tests cover a valid signal number (9) with timeout and with coordinator `program_failed`; they assert that the projected `child_exit_code` remains `None`.
- The suite has a boolean-sequence rejection test, but no direct malformed-`signal_number` matrix and no explicit test that a non-None exit code invalidates a signal observation.

## Coverage gap and bounded proposal

The shared predicate is clear in source, but the signal-specific public branch lacks direct boundary regressions. This is a test-coverage gap; no implementation defect is established.

**M181-01 — owner-gated test proposal**

1. Table-drive `signal_number` values `None`, `0`, `-1`, `True`, a float, and a string. With otherwise valid attempt, producer, sequence, and `exit_code=None`, assert `INCOMPLETE`, reason `signal_fields_invalid`, and no child exit code.
2. Supply a positive integer signal together with a non-None `exit_code`; assert the same fail-closed projection.
3. Retain the existing positive-integer signal case as the acceptance control.

Do not add a platform-specific upper bound, normalize signal identifiers, or change the current positive-integer predicate without an owner decision. Do not infer that a signal proves process termination beyond the observation's stated source/type.

## Authorization and evidence boundary

- No source, test, runner, preview, or contract changes.
- No Python tests, checker, CI, browser, device, provider, host, integration, or runtime validation run.
- M181-01 is a proposed test delta only; G2 implementation remains unauthorized.
- Issue #1 remains OPEN; its seven acceptance criteria remain unchecked.
