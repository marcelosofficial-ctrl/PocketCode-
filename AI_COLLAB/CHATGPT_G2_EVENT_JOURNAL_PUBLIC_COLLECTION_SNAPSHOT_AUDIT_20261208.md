# G2 — EventJournal public collection snapshot audit

**Unit:** 166  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `268e0a2c9f2bdc75c79df9146377c115ad09ae4b`  
**Disposition:** exact-head source/test inventory only. No source/test edits, test execution or implementation authorization.

## Scope and result

This pass inspects the public collection views on `EventJournal`: `events` and `conflicts`. They are separate from U165's `ResultReceiptStore` release-grant collections and U156's derived `JournalReceiptSnapshot` identity validation. No M135–M165 target is repeated.

## Exact pins and observed behavior

- `scripts/event_journal.py`: `e64d18be2821a595fa417c1d61a15e6d7674cb8b`.
- `scripts/test_event_journal.py`: `d30d95e2b9ea0e994f286903777f9bde17d07300`.

At the reviewed head:
- `EventJournal.events` returns `tuple(self._events)`.
- `EventJournal.conflicts` returns `tuple(self._conflicts)`.
- `JournalEvent` and `QuarantinedConflict` are frozen dataclasses; event payloads are bytes.
- A newly accepted identity appends one event to `_events`; a conflicting replay increments observation sequence and appends one conflict to `_conflicts`, without replacing the accepted event. An exact duplicate appends neither.

Existing focused tests cover accepted events, duplicate replay, quarantine, preservation of the accepted event, conflict identity/high-waters, and derived receipt-snapshot immutability. However, they do not retain the tuple returned by either public property across a later accepted append or quarantine and assert that the earlier tuple remains unchanged.

## Proposed delta — M166-01

**Classification:** deterministic current public-view behavior; candidate for a later explicitly authorized test-only change.  
**Target:** `EventJournalTests` in `scripts/test_event_journal.py`; no production change proposed.

Add one focused collection-snapshot regression:
1. Capture empty `events_before` and `conflicts_before` tuples.
2. Append one accepted event; capture `events_after_accept` and `conflicts_after_accept`.
3. Append the same source/event identity with a changed payload, producing a quarantined conflict.
4. Assert the original empty tuples remain empty; the accepted-stage event tuple still contains exactly the accepted event and its conflict tuple remains empty.
5. Assert fresh reads contain the one original accepted event and one conflict, with their expected sequences and immutable record values.

Use the existing append helper and valid event inputs. Do not assert concurrency, cross-process consistency, durable storage, serialization guarantees or a new journal ordering contract. This proposal tests only the public tuple-view behavior already implemented by copying the internal lists to tuples.

## Duplicate and policy exclusions

- U165 covers `ResultReceiptStore` release-grant/event views, not `EventJournal` accepted-event/conflict views.
- U156 covers `receipt_snapshot(effect_id, attempt_id)` identity validation and its derived immutable value, not the collection properties.
- Existing append/quarantine behavior and conflict sequencing are not being redesigned.
- No authentication, fencing, deduplication, retention, payload schema or event lifecycle policy change.

## Evidence and disposition

- **VERIFIED (source inspection):** exact source/test blob pins; fresh tuple property implementations; frozen event/conflict record types; append/quarantine list mutation paths; relevant focused tests.
- **INFERRED:** no retained-prior-tuple assertion found in the fetched focused test file.
- **NOT RUN:** tests, CI, browser/runtime, provider/store/API, device and canonical acceptance checks.
- **NOT AUTHORIZED:** source/test implementation; M166-01 is proposal only.

**Unit 166 result:** one distinct EventJournal public collection snapshot-coverage candidate recorded. G2 remains design-only, WP-09 BLOCKED, and Issue #1 OPEN with seven unchecked criteria.
