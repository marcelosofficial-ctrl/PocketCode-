# G2 — fake-outbox new-attempt authorization guard audit

**Unit:** 142  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `2f5409560d59eaa2c73f327511e4d0558149641c`  
**Disposition:** source-pinned test-coverage design only; no source/test edits or execution.

## Exact source and test pins

| File | Blob |
|---|---|
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |

## Finding

**VERIFIED (source):** `FakeOutboxStore.reserve` permits a new attempt only after the previous attempt is `terminal` and `new_attempt_authorized is True`. Any value other than the literal boolean `True` raises `OutboxConflict("new attempt requires prior terminal state and explicit authorization")` before the reservation, active-attempt pointer or sequence is mutated.

**VERIFIED (tests):** `test_effect_id_new_attempt_requires_terminal_and_explicit_authorization` covers an attempted new attempt before terminal state, the default `False` authorization after terminal state, and literal `True` success. It does not directly distinguish truthy non-boolean values from literal `True`.

## Proposed M142-01

Add one table-driven test to `FakeOutboxTests`:

1. Reserve attempt 1 and mark it terminal.
2. Independently supply truthy non-boolean `new_attempt_authorized` values `1`, `"true"` and a non-empty list while requesting attempt 2.
3. Assert the existing `OutboxConflict` and exact current message for every value.
4. Assert the public records snapshot and active attempt remain unchanged after every rejection.
5. Then pass literal `True`; assert attempt 2 is created and its reservation sequence is 2, proving rejected requests did not consume the sequence.

Retain existing default/False and literal-True coverage. Do not change production code or the helper's contract.

## Boundaries and evidence

This is a narrow test of an existing literal-boolean guard in an in-memory fake outbox. It does not prove real authorization, caller identity, tenant isolation, durable atomicity, cross-process safety, or provider behavior. It does not authorize new-attempt policy changes or execution semantics.

- **VERIFIED:** exact branch HEAD and source/test blob pins; helper predicate and neighboring test fixtures inspected.
- **INFERRED:** the proposed truthy non-boolean cases are absent from the focused test.
- **NOT RUN:** tests, CI, runtime, browser, device, provider and integration checks.
- **NOT AUTHORIZED:** source/test implementation or test execution. G2 remains design-only; Issue #1 remains OPEN with seven unchecked acceptance criteria.
