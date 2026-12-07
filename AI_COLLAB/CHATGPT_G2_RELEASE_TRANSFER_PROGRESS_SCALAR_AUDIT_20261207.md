# G2 — result-receipt release-transfer progress scalar audit

**Unit:** 147  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `4a34cfe012f17614023a969995168f8ce7242e3b`  
**Disposition:** exact-head source/test coverage audit only. No source/test edits, test execution or implementation authorization.

## Finding

The public `ResultReceiptStore.record_release_progress(grant_id, *, bytes_transferred, now_ms)` checks `bytes_transferred` before timestamp validation or grant lookup. It rejects booleans, non-integers and negative integers with the existing `ReceiptConflict("transferred byte count must be a non-negative integer")`. Only after those scalar checks does it inspect grant state, artifact length, monotonicity and time, then potentially append a progress event and replace the grant aggregate.

**Exact source/test pins**
- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

## Existing focused coverage

The suite tests a valid positive progress value, idempotent same-value replay, backwards progress and artifact-length overshoot. It does not directly exercise the leading scalar guard for `bytes_transferred`. Unit 140's `release_grant_conformance.ReleaseGrantContractModel.record_progress` is a different public method/model; its proposed M140-01 does not cover this `ResultReceiptStore` API.

The nearby `test_invalid_boolean_timestamps_and_digests_fail_closed` does not call `record_release_progress`. The transfer tests' current assertions do not establish malformed byte-count rejection or non-mutation for that guard.

## Proposed delta M147-01

Add a focused test using the existing fixture pattern:

1. Reserve a release grant for the staged artifact and start its transfer, so the test has a valid transferring grant and reaches the scalar guard independently of lifecycle preconditions.
2. Table-drive `True`, `False`, `1.0`, `"1"`, `None` and `-1` as `bytes_transferred`, with otherwise valid `grant_id` and `now_ms`.
3. Assert the exact existing `ReceiptConflict` type/message for every value.
4. Snapshot `store.release_grants` and `store.release_grant_events` before each invalid call and assert both are unchanged after rejection.
5. Retain the existing positive integer progress, replay, regression and overshoot controls; optionally include literal zero as a valid non-negative integer control only if it is consistent with the current grant state and existing no-op behavior.

Use a fresh reservation/transfer fixture per subtest if snapshots or event sequencing would otherwise make cases order-dependent. This is a current-behavior regression proposal, not a new byte-progress policy.

## Boundaries and status

- Does not alter progress monotonicity, event-time ordering, zero-progress no-op semantics, completion threshold, transfer digest verification, cancellation, grant identity, authorization or publication policy.
- Does not infer a separate `grant_id` type contract or malformed `now_ms` policy for this method; those are distinct inputs/guards and are not part of M147-01.
- Tuple snapshots establish only local in-memory aggregate/event non-mutation, not durable transactions, concurrency safety or provider transfer correctness.
- Source/tests unchanged. Tests, CI, browser, runtime, provider and device checks **NOT RUN**.
- G2 remains design-only and implementation unauthorized. WP-09 remains blocked. Issue #1 remains OPEN with seven unchecked acceptance criteria.

**Unit 147 result:** a distinct direct API gap is source-pinned; M147-01 is limited to the `ResultReceiptStore` byte-count scalar guard and cannot be merged conceptually with Unit 140's separate conformance-model helper. Next: Unit 148 exact-head inventory, avoiding M135–M147 duplication.
