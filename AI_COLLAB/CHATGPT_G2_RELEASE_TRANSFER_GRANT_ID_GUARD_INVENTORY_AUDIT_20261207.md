# G2 — release-transfer grant-ID guard inventory

**Unit:** 151  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `1a7c3efa29410533c9a3aa543355bcac1ee5de82`  
**Disposition:** exact-head source/test inventory and bounded hardening proposal only. No source/test edits, tests, CI, runtime or device actions; no implementation authorization.

## Scope and exact pins

This pass rechecked public release-transfer methods on the current branch and compared their guards with focused receipt-store tests. It excludes the already-audited cancellation-reason, transfer-progress scalar, grant lookup identity, artifact write-complete and release-authorization cases from Units 139–150.

- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

## Finding: inconsistent grant-ID input boundary

The public `start_release_transfer(grant_id, now_ms=...)` explicitly checks that `grant_id` is a non-empty string and raises `ReceiptConflict("release grant ID is required")` before dictionary lookup.

Three adjacent public methods do not make that check:

- `record_release_progress(grant_id, bytes_transferred=..., now_ms=...)`
- `complete_release_transfer(grant_id, observed_sha256=..., now_ms=...)`
- `cancel_release_transfer(grant_id, reason=..., now_ms=...)`

Each proceeds to `self._release_grants.get(grant_id)` after its own earlier parameter checks. A hashable unknown value reaches the existing `ReceiptConflict("unknown release grant")` path. An unhashable value (for example a list or dict) instead raises Python `TypeError` from dictionary lookup. The methods therefore do not consistently fail closed through the store's conflict type for malformed grant identifiers. This is a source-level control-flow conclusion; no runtime reproduction was performed.

Focused tests exercise valid grant IDs, lifecycle states, progress bounds, completion digest/length, cancellation and event-time behavior. They do not directly table-drive malformed grant IDs across these three public methods. M147 and M150 cover `bytes_transferred` and `reason`, not the shared `grant_id` parameter.

## Proposed delta M151-01 — owner-gated consistency hardening

If implementation is separately authorized, align the three methods with the existing `start_release_transfer` boundary:

1. Validate `grant_id` as a non-empty string before dictionary lookup.
2. Reuse `ReceiptConflict("release grant ID is required")` unless the owner approves a different shared message.
3. Add direct tests for `None`, an integer, a boolean, an empty string, whitespace-only text and an unhashable list/dict for each method. Keep other arguments valid so each test reaches the grant-ID guard.
4. Assert exact exception type/message and snapshot both `store.release_grants` and `store.release_grant_events` before/after every rejection.
5. Retain valid-grant controls for progress, completion and cancellation, plus existing unknown-grant/lifecycle controls.

Do not alter operation ordering beyond placing the identity guard before dictionary lookup. Preserve scalar/reason validation, timestamp ordering, progress monotonicity, completion digest/length checks, cancellation semantics, idempotency and event append behavior. Do not broaden this proposal to unrelated identifiers or infer a global validation policy.

## Coverage classification

| Surface | Current exact-head behavior | Coverage disposition |
|---|---|---|
| `start_release_transfer` | Explicit non-empty-string guard before lookup | Guard exists; malformed-ID matrix not identified in focused tests |
| `record_release_progress` | Byte-count/time guards, then dictionary lookup | Missing shared grant-ID guard and direct malformed-ID coverage |
| `complete_release_transfer` | Digest/time guards, then dictionary lookup | Missing shared grant-ID guard and direct malformed-ID coverage |
| `cancel_release_transfer` | Reason/time guards, then dictionary lookup | Missing shared grant-ID guard and direct malformed-ID coverage |

The proposal addresses deterministic in-memory API error behavior only. It does not establish durable transactionality, authentication, tenant isolation, concurrency safety, host-boundary cancellation or production release security.

## Status and next step

- Unit 151 complete as an audit/inventory deliverable.
- Source and tests unchanged; no test command, CI, browser, runtime, provider, host or device check was run.
- G2 remains design-only; implementation remains unauthorized.
- WP-09 remains blocked. Issue #1 remains OPEN with all seven acceptance criteria unchecked.
- Next: Unit 152, continue exact-head public-helper inventory without duplicating Units 135–151.
