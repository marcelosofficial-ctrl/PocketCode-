# G2 — pure-helper test-only delta matrix

**Units:** 135–136  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `f1f2f62fb1d13858b3aa2199b7eadb3321bcf2a1`  
**Disposition:** design inventory only, refined by Unit 136's exact-branch review. No source/test edits, test execution or implementation authorization.

## Purpose and boundary

This matrix narrows Unit 134's candidate gaps to small, deterministic test additions for behavior already expressed by current pure helpers. It deliberately excludes tests that would choose an unresolved product/schema policy. Each proposed test name is a design label, not an existing test and not evidence that a test ran.

G2 permits design/test inventory; implementation still requires explicit owner authorization naming helper(s), behavior, branch and test scope. Do not infer authority from this matrix or the older unapproved G-01/G-02/G-03/G-07/G-08 patch proposals. Gate G2 is distinct from patch-gap label G-02.

## Current-head source/test pins

All pins below were re-fetched from the active branch for this unit. They match the Unit 134 audit's recorded helper/test blobs.

| Helper area | Source blob | Test blob |
|---|---|---|
| Request manifest | `scripts/request_manifest.py` `134546e1927d8e3c356f29ccc7351f81a9872cc4` | `scripts/test_request_manifest.py` `e58becceed4445ae8ab973346a58f4829f7e8daa` |
| Report formatter | `scripts/report_contract.py` `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` | `scripts/test_report_contract.py` `94769a987c4981e20f423b400e01b3eeae8dde78` |
| Report manifest field | `scripts/request_manifest.py` same pin | `scripts/test_report_fields.py` `645ccc22d9f399bdba776dcbae68bc3079ddb8b7` |
| Typed execution projection | `scripts/execution_projection.py` `f32237c8c5ee5d62b0416b3dd867515ce567c21b` | `scripts/test_execution_projection.py` `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1` |
| Event journal | `scripts/event_journal.py` `e64d18be2821a595fa417c1d61a15e6d7674cb8b` | `scripts/test_event_journal.py` `d30d95e2b9ea0e994f286903777f9bde17d07300` |
| Receipts / release model | `scripts/result_receipts.py` `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | `scripts/test_result_receipts.py` `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| Dispatch reconciliation | `scripts/dispatch_reconciliation.py` `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d` | `scripts/test_dispatch_reconciliation.py` `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9` |

## Proposed test-only deltas

### M135-01 — execution projection integer and text boundaries

**Classification:** settled helper behavior; candidate for later authorized tests.  
**Target:** `execution_projection.py` `_valid_text`, `_valid_sequence`, `_valid_code`, `project_verdict`; `test_execution_projection.py`.

Existing coverage already includes an empty expected attempt ID, boolean child exit code, boolean sequence and literal-boolean failure confirmation. Do not duplicate those tests.

- Proposed `test_whitespace_only_observation_fields_are_rejected`: whitespace-only lifecycle attempt ID, producer/status, exit attempt ID/producer/kind and failure attempt ID/producer; assert exact existing branch reasons. Existing `test_empty_attempt_id_is_rejected` already covers whitespace-only expected attempt ID; do not duplicate.
- Proposed `test_sequence_requires_positive_non_boolean_integer`: table-drive 0, -1, 1.0, `"1"` and `True` through lifecycle, exit and program-failure sequence fields; assert the three corresponding `*_sequence_invalid` reasons. Positive integer controls retain current behavior.
- Proposed `test_child_exit_code_rejects_non_integer_scalars`: table-drive 1.0 and `"1"` against natural-child exit; assert `natural_exit_fields_invalid`. Existing `test_bool_is_not_a_valid_child_exit_code` already covers booleans. Integer 0/1 controls remain valid in otherwise valid PASS/FAIL fixtures.

Keep expected reasons tied to the exact branch under test; do not infer producer authentication or change verdict precedence. The existing bool-only tests remain useful and may be retained rather than rewritten.

### M135-02 — dispatch literal-boolean guards

**Classification:** settled helper behavior; candidate for later authorized tests.  
**Target:** `dispatch_reconciliation.py` `_contract_matches` and `decide_ambiguous_dispatch`; `test_dispatch_reconciliation.py`.

The helper explicitly uses identity checks against `True` for lookup authority, final absence and all affirmative idempotency-contract flags. Existing tests cover false values and positive valid fixtures, but do not explicitly pin truthy non-booleans.

- Proposed `test_lookup_authority_requires_literal_true`: for complete `found(...)` and `authoritative_not_found(...)` fixtures, vary `authoritative` across 1, `"true"` and a nonempty list. Each returns `hold_unknown` / `provider_lookup_not_authoritative`. Existing false-value coverage is not repeated.
- Proposed `test_final_absence_requires_literal_true`: on matching authoritative not-found fixtures, vary `absence_final` across 1, `"true"` and a nonempty list. Each returns `hold_unknown` / `provider_absence_not_proven_final_under_consistency_contract`. Existing `False` coverage is not repeated.
- Proposed `test_idempotency_contract_flags_require_literal_true`: independently set `documented`, `retention_active`, `same_request_replay_deduplicated` and `changed_parameters_rejected` to 1 or `"true"`; each returns `hold_unknown` / `lookup_unknown_and_no_exact_idempotency_contract`. Existing false-value cases for retention and changed-parameters are not repeated.

Do not broaden this into provider lookup authenticity or retention proof; these remain caller-supplied model inputs.

### M135-03 — report output-file size scalar boundary

**Classification:** settled formatter behavior; candidate for later authorized tests.  
**Target:** `report_contract.py` output-file `size_bytes` rendering; `test_report_contract.py`.

- Proposed `test_output_file_size_requires_nonnegative_non_boolean_integer`: table-drive `True`, `False`, -1, 1.5 and `"1"`; each renders the size as `unknown`. Controls 0 and 1 render exact byte counts.
- Assert only the relevant output-file line, not unrelated report ordering or a broader format revision.

This records the existing explicit `int`/not-`bool`/nonnegative predicate; it does not establish an artifact-size cap or acceptance policy.

### M135-04 — journal and receipt scalar matrix deduplication

**Classification:** existing coverage review; no additional test proposed until a concrete uncovered public path is demonstrated.  
**Targets:** `event_journal.py` `_nonnegative_int`/`_positive_int`; `result_receipts.py` timestamp, sequence, byte-count and digest guards; corresponding journal/receipt suites.

Existing tests already cover journal timestamp rejection for bool, negative and non-integer values; journal fence/sequence ordering; receipt invalid boolean timestamps/digests; receipt digest pairing, duplicate references, malformed authorization and release-transfer progress/length/digest. Do not add another broad scalar test that repeats these assertions. If a later exact-head review finds a public entry point not exercised, add one fixture for that entry point and name it explicitly; preserve before/after state snapshots only where the method can mutate before rejecting.

## Explicitly excluded — unresolved contract or owner decision

| Topic | Why excluded | Required next step |
|---|---|---|
| `format_report` `simulated` and truncation metadata flags | Current `bool(...)` coercion makes strings such as `"false"` truthy; exact strict-boolean contract is not approved. | Owner decision / explicit contract before tests that freeze rejection or coercion. |
| Duration NaN/infinity | Non-finite float handling is not specified; current comparisons incidentally reject NaN but accept positive infinity. | Decide finite-number policy and compatibility before asserting it. |
| Manifest tuple/record shape, duplicate logical names, Unicode/case and filename normalization | Current iteration/unpacking behavior and digest identity are not a complete canonical schema. | Resolve schema and canonicalization choices; no guessed exception taxonomy. |
| Schema-version binding / digest serialization | A version field or serialization change changes request identity and compatibility. | Owner-approved migration/version contract. |
| Expiry equality and authoritative clock | Caller timestamps do not define trusted clock semantics or exact equality policy. | Owner decision and time-source boundary. |
| D-01..D-04 verdict, output, event identity, tenant/source and sequence semantics | Expected results depend on open owner choices. | Keep dependent assertions BLOCKED. |
| D-05..D-08 and D-INT external boundaries | Pure model tests cannot establish dispatch policy, persistence, provider, authentication, object-store, HTTP or durable history. | Separate boundary decisions and evidence; do not fold into G2. |

## Suggested order and acceptance discipline

1. If authorized later, implement M135-01 and M135-02 as independent pure-helper test changes; M135-03 is a small formatter-only addition.
2. Recheck exact source/test pins before patching; if any pin changes, inspect the changed helper and rebase the matrix rather than applying stale assumptions.
3. Avoid modifying `request_manifest.py`, `event_journal.py` or `result_receipts.py` solely to increase test count. M135-04 is deliberately a no-duplication guard.
4. Keep unresolved rows out of executable assertions until their semantics are approved.
5. For any authorized run, record exact command, interpreter/environment, full output summary, exit code and tested commit SHA. Until then all tests remain NOT RUN.

## Evidence and disposition

- **VERIFIED (source inspection):** branch HEAD `f1f2f62fb1d13858b3aa2199b7eadb3321bcf2a1`; source/test blob pins listed above.
- **INFERRED:** the four proposed deltas from comparing current predicates with current test names/fixtures.
- **OPEN:** strict report metadata booleans, finite durations, manifest canonicalization/schema version and expiry-clock semantics.
- **BLOCKED:** D-01..D-04-dependent expectations and external trust/durability/provider/store/HTTP claims.
- **NOT RUN:** every test, CI, integration, browser, runtime and device check.

**Unit 135–136 result:** bounded test-only design matrix prepared and audited against exact current helper branches. Unit 136 removed duplicate expected-attempt/boolean/false-value cases and added exact rejection reasons and fixture recipes. No source/test files changed; G2 remains NOT STARTED / NOT AUTHORIZED and tests NOT RUN. Issue #1 remains OPEN with seven unchecked acceptance criteria.
