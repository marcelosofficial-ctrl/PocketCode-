# G2 — receipt replay after journal advancement audit

**Unit:** 158  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `f85603b4d8ed7d6b896caedd6fd40d2e644e150d`  
**Disposition:** exact-head source/test review only; no code changes or tests run.

## Scope and pins

Reviewed `ResultReceiptStore.create_receipt` where the caller supplies a live `EventJournal`. Distinct from Unit 156's direct `receipt_snapshot` identity validation and Unit 157's report-publication idempotency key.

- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

## Verified current behavior

1. With `journal=None`, receipt snapshot fields are zero/empty.
2. A non-None journal must be an `EventJournal`; the method calls `journal.receipt_snapshot(effect_id, attempt_id)` itself. Callers cannot pass detached snapshot fields through the public signature.
3. Snapshot observation high-water, accepted-event high-water and conflict sequences are copied into the receipt's canonical fingerprint and immutable receipt.
4. Revision-key lookup occurs **after** snapshot capture and fingerprint construction.
5. An existing revision key returns the original receipt only if the new fingerprint matches. Otherwise it raises `ReceiptConflict("revision key already binds a different immutable receipt")`.
6. Replaying the same arguments with unchanged journal state returns the original receipt. If the scoped journal advances, the snapshot changes the fingerprint and the same revision key conflicts. The original receipt remains unchanged; a successor revision can capture later observations when linked to the latest receipt.

## Existing tests

- `test_exact_receipt_replay_is_idempotent` covers replay without a journal.
- `test_receipt_uses_journal_derived_watermarks_and_conflicts` covers journal-derived snapshots.
- `test_late_journal_conflict_creates_immutable_successor_receipt` covers later evidence captured in a distinct successor revision.
- `test_journal_snapshot_is_immutable_and_conflicts_are_attempt_scoped` covers snapshot stability and later journal changes.
- No direct test combines same revision-key replay with an advanced journal snapshot.

## M158-01 — owner-gated contract test proposal

Add a narrow sequence using one journal and one revision key:
- create a receipt from a known journal snapshot;
- replay with unchanged journal state and assert the same receipt returns without append;
- append a later scoped observation/conflict;
- repeat the original revision key and assert the exact current conflict behavior, with receipt count and prior receipt unchanged;
- show the successor-revision path captures later evidence and links to the prior receipt.

This locks in current content-addressed revision behavior. **Owner confirmation is needed** that same-key retry after journal advancement is intentionally a changed immutable receipt (conflict), rather than a transport retry expected to recover the original receipt regardless of later journal state. Do not alter fingerprint contents, snapshot timing, replay ordering, revision lineage or journal semantics without that decision.

## Boundaries

- **VERIFIED:** source/test blob pins and method/test behavior above.
- **INFERRED:** direct combined replay-after-drift coverage is absent from the inspected suite.
- **NOT RUN:** tests, CI, runtime, provider, storage, browser, device or deployment.
- **UNCHANGED:** G2 implementation unauthorized; Issue #1 OPEN with seven unchecked criteria; WP-09 BLOCKED.

**Unit 158 result:** the journal-drift/revision-key interaction is documented as a contract gap; no source/test edits. Next Unit 159: continue exact-head helper inventory without duplicating M135–M158.
