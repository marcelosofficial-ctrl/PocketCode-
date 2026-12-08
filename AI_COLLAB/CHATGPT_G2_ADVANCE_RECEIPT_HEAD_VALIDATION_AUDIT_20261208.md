# Unit 168 — advance_receipt_head validation coverage audit

Date: 2026-12-08  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `5fcddd8ad21a972e1f2f3eaf771fdb181cebcc75`  
Status: DONE — exact-head source/test inventory only.

## Scope

Audit the public `ReleaseGrantContractModel.advance_receipt_head()` helper for directly exercised input guards, without repeating Unit 160's `seed_head()` identity-ordering audit or changing the receipt-head CAS contract.

## Exact pins

| File | Blob SHA |
|---|---|
| `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` |
| `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` |

Both were fetched at the audited branch head. No source/test file was changed.

## Current source behavior

The helper applies these checks in order:

1. Six identity inputs — `effect_id`, `attempt_id`, `expected_receipt_id`, `successor_receipt_id`, `artifact_id`, and `object_version` — must each be a nonblank string. Otherwise it raises `ValueError("receipt-head identity values must be non-empty strings")`.
2. `expected_revision` must be a positive integer and must not be bool. Otherwise it raises `ValueError("expected_revision must be a positive integer")`.
3. It looks up the current head by effect/attempt; missing head raises `ContractConflict("receipt head does not exist")`.
4. Expected receipt ID and revision must exactly match the current head; otherwise CAS fails with `ContractConflict("receipt head compare-and-swap failed")`.
5. The successor receipt ID must be new and non-empty; equality with current receipt ID or empty value raises `ValueError("successor receipt identity must be new and non-empty")`. The empty case is already caught by step 1, so the post-CAS empty branch is defensive/redundant for ordinary inputs.
6. `artifact_length` must be a nonnegative integer and not bool; otherwise it raises `ValueError("artifact_length must be a non-negative integer")`.
7. Only then does it construct and store the successor head at revision +1.

The helper therefore validates identity and expected revision before lookup, while artifact length is validated only after the requested head has been found and the CAS predecessor has matched. This ordering is recorded as observed behavior, not classified as a defect or changed here.

## Existing test coverage

The focused test module exercises:
- a successful successor transition;
- stale predecessor/CAS rejection;
- competing successors from the same predecessor;
- release grants pinned to the predecessor head across successor advancement.

There are no direct test invocations of `advance_receipt_head()` with malformed identity values, malformed expected revisions, an unchanged successor receipt ID, or malformed artifact lengths. The helper is invoked through the `successor()` test wrapper, whose defaults are all valid. Existing tests for `seed_head()` do not cover this separate helper.

## Proposed test delta (owner-gated)

**M168-01 — validation matrix and no-mutation checks for `advance_receipt_head()`**

Add focused direct-call tests using the existing seeded head and exact current predecessor:

- For each of the six identity parameters, independently reject representative non-string, empty-string and whitespace-only values with the documented ValueError; include an unhashable value for effect/attempt to verify the guard runs before dictionary lookup.
- Reject `expected_revision` values `True`, `False`, zero, negative integer, float, string and `None` with the documented ValueError.
- Reject successor receipt ID equal to the current receipt ID with the documented ValueError.
- For a valid matching predecessor, reject `artifact_length` values `True`, `False`, negative integer, float, string and `None` with the documented ValueError.
- After each rejection, assert the original head remains the same object/value and no other head key is added.
- Retain valid transition and stale-CAS tests as controls.

Use the existing deterministic fixture; do not introduce new identity normalization, numeric coercion, revision semantics, or error policy. Because artifact-length validation occurs after lookup/CAS, malformed-length cases should deliberately use a valid current predecessor so the test targets the documented guard rather than precedence against stale/missing-head errors.

This is separate from Unit 160's `seed_head()` guard ordering and from prior release-grant state/collection audits.

## Authorization and boundaries

- M168-01 is a proposed test delta, **not authorization** to edit source or tests.
- No claim is made that every malformed-input precedence is a product contract beyond the exact current implementation and exception messages.
- Do not move validation earlier/later, alter exception types/messages, normalize values, or change CAS semantics without owner authorization.
- G2 implementation remains unauthorized. Slice 1 approval does not authorize these changes.
- Issue #1 remains OPEN with seven unchecked criteria. This helper audit supplies no execution-host, provider, device, runtime, security, or canonical acceptance evidence.

## Verification

- Branch HEAD: VERIFIED — `5fcddd8ad21a972e1f2f3eaf771fdb181cebcc75`.
- Source/test blob pins: VERIFIED by GitHub fetch.
- Direct helper calls in focused tests: VERIFIED — only through valid-default `successor()` wrapper; no malformed-input matrix.
- Proposed tests: NOT IMPLEMENTED.
- Tests/CI: NOT RUN.
- Source/test changes: NONE.
- Browser/runtime/provider/device/host/deployment/canonical acceptance: NOT RUN.

## Resume

Unit 168 complete. Next: Unit 169, continue exact-head public-helper inventory without duplicating M135–M168. Refresh live branch and queue before selecting the next distinct uncovered behavior.
