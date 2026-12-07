# G2 — dispatch-context idempotency-token validation audit

**Unit:** 149  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `34a81afd8bd2c4b09574b51e8db3714901af84c3`  
**Disposition:** exact-head source/test coverage audit only. No source/test edits, test execution or implementation authorization.

## Finding

The pure public helper `decide_ambiguous_dispatch(context, lookup, contract)` first validates the supplied `DispatchContext`. Its `_valid_context` guard allows `idempotency_token=None` (a supported tokenless provider path), or a nonblank string. A supplied empty/whitespace-only string or any non-string token makes the context invalid. The helper then returns `DispatchDecision(action="conflict", reason="dispatch_context_invalid", ...)` without evaluating provider lookup or idempotency contract.

The decision constructor preserves the effect/attempt/fingerprint reuse flags for a typed context, but sets `reuse_idempotency_token=False` unless a nonblank string token is present. This is a pure decision helper; it does not mutate a store or dispatch work.

**Exact source/test pins**
- `scripts/dispatch_reconciliation.py`: `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d`
- `scripts/test_dispatch_reconciliation.py`: `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9`

## Existing focused coverage

The test suite already proves:
- A normal non-empty token path using the shared `CTX`.
- `idempotency_token=None` can still adopt an exact authoritative lookup without claiming token reuse.
- A tokenless context cannot use a token-based idempotency contract.
- Invalid context object type and non-string `state` fail closed.

It does not directly exercise the token field's own invalid supplied values. The general invalid-context test empties `effect_id`; that does not cover `idempotency_token`. Existing tests in Units 142, 145 and 148 cover literal-boolean guards on different public inputs and are not duplicates of this optional-token validation.

## Proposed delta M149-01

Add a focused table-driven test that isolates `DispatchContext.idempotency_token`:

1. Start from the valid `CTX` values, changing only the token.
2. Exercise `""`, whitespace-only string, integer `1`, boolean `True` and an empty list. Each is a supplied but invalid token value under the current guard.
3. Assert the exact decision: `action == "conflict"` and `reason == "dispatch_context_invalid"`.
4. Assert `reuse_idempotency_token is False`; preserve the current effect/attempt/request-fingerprint reuse flags rather than inventing new semantics.
5. Retain two positive controls: the existing non-empty token context and the existing `None` token + exact authoritative lookup path. The latter must continue to return `adopt_existing` with token reuse false.
6. Keep lookup and contract otherwise fixed/absent so invalid context short-circuit precedence is isolated.

Do not treat `None` as malformed: tokenless reconciliation is an explicitly tested supported path. Do not test arbitrary exotic objects or infer broader primitive-type rules for other context fields.

## Boundaries and status

- No changes to optional-token semantics, provider lookup authority, absence-finality, retry/idempotency policy, decision identity reuse flags, state transitions or provider behavior.
- The helper's fail-closed return is a pure model decision, not authentication, durable dispatch, provider evidence or cross-process safety.
- Source/tests unchanged. Tests, CI, browser, runtime, provider and device checks **NOT RUN**.
- G2 remains design-only and implementation unauthorized. WP-09 remains blocked. Issue #1 remains OPEN with seven unchecked acceptance criteria.

**Unit 149 result:** one distinct exact-head public-helper coverage gap is source-pinned. M149-01 covers invalid *supplied* idempotency tokens while explicitly preserving the valid tokenless path. Next: Unit 150 exact-head inventory, avoiding M135–M149 duplication.
