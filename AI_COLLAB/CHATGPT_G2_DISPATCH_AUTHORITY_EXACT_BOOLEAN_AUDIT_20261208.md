# G2 — ambiguous-dispatch authority flag exact-boolean audit

Date: 2026-12-08  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `da314190f8f76b1f72b6e8cc714ca3a019ec9ae9`  
Status: DONE — exact-head source/test inventory only.

## Scope and exact pins

Unit 175 examines the literal-boolean trust gates in `decide_ambiguous_dispatch(context, lookup, contract)`. It is distinct from Unit 149's optional idempotency-token validation and Units 142, 145 and 148, which audited exact-boolean guards in other helpers.

| File | Blob SHA |
|---|---|
| `scripts/dispatch_reconciliation.py` | `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d` |
| `scripts/test_dispatch_reconciliation.py` | `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9` |

## Current source behavior

For a `found` or `not_found` lookup, `lookup.authoritative` must be the literal boolean `True`; otherwise the decision is `hold_unknown`. An authoritative `not_found` lookup must also have `absence_final is True` before same-attempt retry is allowed.

The idempotency-contract path is accepted only when all of these are literal `True`: `documented`, `retention_active`, `same_request_replay_deduplicated`, and `changed_parameters_rejected`. Other scope fields must exactly match the dispatch context, and a provider idempotency token must exist.

The use of `is True` deliberately distinguishes the boolean singleton from merely truthy values such as integer `1` or nonempty strings. This is a source-level observation; no runtime experiment was performed.

## Existing focused coverage

The 34-method focused suite covers:
- `authoritative=False` for a found lookup and a non-authoritative not-found result.
- `absence_final=False` for an eventually consistent not-found result.
- `retention_active=False` and `changed_parameters_rejected=False` in contract cases.
- Positive paths with the helper constructors' literal-True defaults.
- Scope mismatches, invalid lookup outcome type, optional token behavior, and context state/type failures.

The suite does not directly establish rejection of truthy non-boolean values for the authority flags or every exact-True contract flag. In particular, it lacks focused cases for `authoritative=1`, `absence_final=1`, and truthy non-booleans in the four contract gates. The existing false-value cases do not prove that integer/string truthiness is rejected.

## Proposed delta — M175-01 (owner-gated)

Add compact table-driven tests that change one flag at a time while keeping all other inputs at valid controls:

1. For an otherwise matching `found` lookup, supply `authoritative=1` and a nonempty string; assert `hold_unknown`, never `adopt_existing`.
2. For an otherwise matching authoritative `not_found` lookup, supply `absence_final=1` and a nonempty string; assert `hold_unknown`, never `retry_same_attempt`.
3. For the idempotency contract, independently vary `documented`, `retention_active`, `same_request_replay_deduplicated` and `changed_parameters_rejected` to truthy non-boolean values (at minimum integer `1` and a nonempty string across the matrix). Assert `hold_unknown`.
4. Retain the existing literal-True positive controls and existing false-value controls.

Keep this a regression test for the exact boolean semantics already implemented. Do not broaden it into type policy for unrelated fields, change provider-authority definitions, infer actual provider consistency guarantees, or alter retry/idempotency behavior. No implementation changes are authorized by this audit.

## Verification and boundaries

- **VERIFIED:** active branch HEAD and exact source/test blob pins fetched from GitHub.
- **VERIFIED:** full helper and focused test module inspected; 34 test methods counted statically.
- **INFERRED:** the truthy non-boolean cases bypass existing explicit test coverage; source uses identity-to-True predicates.
- **PROPOSED / OWNER-GATED:** M175-01.
- **NOT RUN:** Python tests, CI, provider calls, JavaScript, browser, runtime, integration, host or device checks.
- **NONE:** source/test edits; G2 implementation remains unauthorized.

The pure decision model is not provider authentication, a durable outbox, or evidence that any provider offers final absence or idempotency guarantees. Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments. WP-09 remains BLOCKED.

## Resume

Unit 175 DONE. Next: Unit 176, continue exact-head public-helper inventory without duplicating M135–M175. Refresh branch, continuity documents and Issue #1 before selecting a distinct uncovered gap.
