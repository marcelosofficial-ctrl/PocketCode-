# G2 — release-grant public-view snapshot audit

**Unit:** 165  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `66f3a87e90012a46e0b93c993247a212400bbdaa`  
**Disposition:** exact-head source/test inventory only. No source/test edits, test execution or implementation authorization.

## Scope and result

This pass continued the G2 public-helper inventory without repeating M135–M164. It inspected the public read-only properties and release-grant lookup on `ResultReceiptStore`, then cross-checked existing tests before selecting a candidate.

The apparent `get_release_grant()` latest-state gap is **already covered**: `test_end_to_end_release_recovery_survives_receipt_successor` captures partial transfer state, creates a successor receipt, directly retrieves the grant through `get_release_grant()`, and asserts that the returned value is the updated partial-progress aggregate. It also checks that an idempotent reservation replay returns that same state. U141 separately audited the lookup identity guard; U161/U162 cover other adjacent release operations. No duplicate proposal is made for that path.

## Exact pins and observed behavior

- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`.
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`.

The public tuple properties return fresh tuples:
- `receipts`: tuple of frozen `ResultReceipt` records.
- `artifacts`: tuple of frozen `ArtifactManifestEntry` records, not artifact bytes.
- `publication_attempts`: tuple of frozen `PublicationAttempt` records.
- `release_grants`: tuple of frozen `ReleaseGrant` records from the current grant map.
- `release_grant_events`: tuple of frozen `ReleaseGrantEvent` records from the append-only event list.

Current tests inspect lengths and current values of `release_grants` and `release_grant_events`, including transition history and final state. They do not retain an earlier returned tuple across a later grant transition and directly assert that the earlier view remains a stable snapshot while a fresh view reflects the new aggregate/event.

## Proposed delta — M165-01

**Classification:** deterministic current public-view behavior; candidate for later explicitly authorized test-only change.  
**Target:** `ResultReceiptTests` in `scripts/test_result_receipts.py`; no production change proposed.

Add a focused snapshot-isolation test:
1. Reserve one release grant; capture `grants_before = store.release_grants` and `events_before = store.release_grant_events`.
2. Start transfer and record a positive partial progress update.
3. Assert the captured grant tuple still contains the original `reserved` record with zero transferred bytes, and the captured event tuple still contains only the original `reserved` event.
4. Assert fresh property reads contain the current `transferring` grant with the new byte count and the appended `transfer_started` / `progress_recorded` events.
5. Assert tuple values remain immutable records; do not attempt mutation or introduce a new copy/serialization contract.

Keep the fixture's transfer times monotonic and progress within artifact length. Do not assert thread safety, cross-process snapshots, durable history, serialization stability or transaction isolation.

## Duplicate and policy exclusions

- No duplicate of U141: lookup identity validation is not the target.
- No duplicate of U158/U162: journal-drift receipt replay and release operation allowlisting are separate.
- No duplicate of U161: consumer identity guards are separate.
- No duplicate of U164: report check-list normalization/cap is separate.
- No change to grant lifecycle, event ordering, idempotency keys, fingerprints, authorization, timestamps, expiry or release semantics.
- This is only an in-memory public-view snapshot assertion, not production durability or concurrency proof.

## Evidence and disposition

- **VERIFIED (source inspection):** exact source/test blob pins and property implementations; existing test for direct latest-state lookup; existing grant/event transition assertions.
- **INFERRED:** absence of a retained-prior-tuple assertion from the fetched focused test file.
- **NOT RUN:** all tests, CI, browser/runtime, provider/store/API, device and canonical acceptance checks.
- **NOT AUTHORIZED:** source/test implementation; M165-01 is a proposal only.

**Unit 165 result:** the existing lookup behavior was confirmed covered and not redundantly proposed; one distinct, bounded public-view snapshot test candidate was recorded. G2 remains design-only, WP-09 BLOCKED, and Issue #1 OPEN with seven unchecked criteria.
