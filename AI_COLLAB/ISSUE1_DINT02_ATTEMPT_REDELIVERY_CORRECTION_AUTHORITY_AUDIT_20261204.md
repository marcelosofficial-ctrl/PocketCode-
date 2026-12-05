# Issue #1 — D-INT-02 attempt creation, redelivery and correction-authority source audit

**Date:** 2026-12-04  
**Status:** Source-only audit at exact branch HEAD; owner decision remains OPEN; NOT IMPLEMENTED / NOT RUN.  
**Audited HEAD:** `ca582347b799a69b728bd9fafcd76a56ad790e47`  
**Scope:** Supplied versus internally selected identities, reservation/replay, same-attempt transport retry, explicit new-attempt gate, correction lineage and manifest/effect binding.

## 1. Exact source baseline

| File | Blob at audited HEAD |
|---|---|
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |
| `scripts/test_fake_coordinator.py` | `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` |
| `scripts/dispatch_reconciliation.py` | `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d` |
| `scripts/test_dispatch_reconciliation.py` | `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9` |
| `scripts/request_manifest.py` | `d48941370cfce9d746fa74f0c41dde2b6d349e9b` |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |

Compared against D-INT-02 in `ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md`, T2/T3/T4/T6 in `ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`, the interoperability contract and decision/evidence traceability matrix. These documents explicitly leave identity ownership and correction semantics to the owner.

## 2. Reservation identities: supplied, not allocated

### 2.1 Fake outbox reservation

`FakeOutboxStore.reserve(effect_id, attempt_id, request_fingerprint, request_bytes, ...)` receives all four identity/request values from its caller. It validates that effect ID, attempt ID and fingerprint are non-empty strings, and that request bytes are non-empty immutable bytes. It does not allocate a CommandId, EffectId, DispatchAttemptId or request fingerprint; it does not recompute the supplied fingerprint from request bytes.

The record map is keyed by the pair `(effect_id, attempt_id)`. The active-attempt selector is keyed only by effect ID. Thus attempt uniqueness is enforced within an effect key, not globally across all effects. A global in-memory reservation sequence is assigned on first commit. The optional creation timestamp is caller-supplied.

For an existing pair, equal fingerprint **and** equal request bytes return the original reservation. A changed fingerprint or bytes conflict. An exact replay returns the original record even if the caller supplies a different creation timestamp; the original timestamp remains unchanged. This is idempotent reservation replay, not a newly allocated execution.

### 2.2 Coordinator wrapper

`FakeCoordinator.reserve` also receives effect ID, attempt ID, fingerprint and request bytes; it stores the reservation then appends an attempt-bound `effect_reserved` journal event. It handles a simulated crash between store commit and journal append, and the repair method reconstructs the missing event from persisted reservation fields.

Crucially, this wrapper does **not** expose the store's `new_attempt_authorized` argument. It invokes `store.reserve(..., created_at_ms=...)` with the default authorization value. Consequently, the coordinator's public model seam can reserve an initial effect/attempt and replay that exact reservation, but cannot reserve a second attempt under the same effect using the outbox's explicit new-attempt flag. The focused coordinator tests cover initial reservation, exact replay and crash repair; they do not cover an authorized correction/new attempt.

This is a concrete difference between the lower-level store model and its coordinator composition. It is not authorization to add a wrapper parameter: the owner must first define the authorization source and correction semantics.

## 3. New attempt versus same-attempt redelivery

### 3.1 Lower-level new-attempt gate

When a different attempt ID is supplied for an effect that already has an active attempt, `FakeOutboxStore.reserve` requires both:
1. the currently selected predecessor record has state exactly `terminal`; and
2. `new_attempt_authorized is True` (literal boolean identity check).

Only after the injected pre-commit crash point does it add the new record, move the active-attempt selector and advance the sequence. The focused test verifies that a nonterminal predecessor rejects, a terminal predecessor without the flag rejects, and the same request bytes can be reserved as a new attempt when the flag is true.

The boolean is a caller-provided model input. The store does not authenticate the user/action, persist an authorization record, identify who granted it, capture its scope/reason, or link a correction to a predecessor. `mark_terminal` itself accepts acknowledged, pending or retry-authorized records; the model call does not require a user cancellation/correction event or a terminal execution observation. Therefore neither the flag nor the terminal state is proof of product-level correction authority.

### 3.2 Same-attempt dispatch retry

The dispatch reconciliation helper accepts an explicit `DispatchContext` with effect ID, attempt ID, request fingerprint, endpoint/account/token/provider/version/region and state. It does not allocate identities or mutate state.

For an acknowledged/running attempt it returns `poll_existing`; for a terminal attempt it returns `do_not_replay` with the reason that a new attempt requires new authorization. After an ambiguous send, it can adopt an exact authoritative lookup or permit retry only for exact final non-acceptance, or a fully matching documented idempotency contract with active retention and changed-parameter rejection. The retry decision explicitly preserves effect ID, attempt ID, request fingerprint and any existing idempotency token. Unknown or non-authoritative evidence remains held.

The fake outbox mirrors the distinction: final exact-scope absence transitions the existing record to `retry_authorized`, and the next lease retains the same attempt ID while increasing its fence. It does not create a new reservation. Existing tests cover lost-ack reconciliation, exact same-attempt retry, polling, terminal no-replay, mismatch conflict and eventual-consistency hold.

These are transport-delivery recovery semantics for an existing attempt. They do not specify whether a user correction, manual rerun or identical-byte rerun is a new command, a new effect or a new attempt.

## 4. Receiver idempotency and effect scope

The fake consumer's `consume(effect_id, request_fingerprint, provider_reference)` stores one receipt keyed only by EffectId. A repeated same-effect/same-fingerprint delivery is reported as duplicate and returns the original provider reference; a changed fingerprint under that EffectId is conflict. Attempt ID is not part of this consumer key.

This differs from the outbox's per-(effect, attempt) reservation records. In combination, the models express a one-effect receiver idempotency boundary alongside multiple possible attempt records for that effect. That may be suitable for one semantic effect with transport attempts, but it does not establish how a corrected execution with changed semantics should be represented. Do not infer that it must reuse or replace EffectId.

## 5. Correction lineage and manifest/effect binding

No CommandId or command-to-effect relationship appears in the reservation record or dispatch context. The outbox stores caller-supplied effect/attempt IDs, fingerprint and raw request bytes. The fingerprint is not checked against bytes or a `RequestManifest`. No manifest digest, correction parent, user-action ID, correction reason or original-attempt link is persisted in the reservation.

The receipt model binds each receipt to effect ID and attempt ID, and its artifact membership checks require the same pair. Receipt revision predecessors are stricter: the latest receipt chain must be extended without forking, and a predecessor must belong to the **same effect and same attempt**. This correctly preserves revision history within one attempt; it is not a cross-attempt correction-parent relation and must not be overloaded for that purpose. The optional receipt `request_manifest_sha256` is caller-supplied and syntax-checked, but it is not looked up from the outbox reservation. Existing receipt tests preserve optional omission compatibility.

Accordingly, the current source has attempt-bound evidence and same-attempt receipt revision lineage, but no end-to-end reservation-to-manifest binding or correction lineage between attempts.

## 6. Concrete coverage and non-duplicative gaps

**VERIFIED from source and focused test definitions**
- Reservation identities and request fingerprint/bytes are caller-supplied.
- Exact same (effect, attempt, fingerprint, bytes) reservation replay is idempotent; changed content under the same pair conflicts.
- A lower-level new attempt requires a terminal selected predecessor and literal `True` authorization; the selector moves only after commit.
- The coordinator wrapper does not expose that new-attempt authorization seam.
- Dispatch reconciliation preserves the existing attempt on safe retry and does not allocate a new one.
- Fake consumer idempotency is keyed by EffectId plus request fingerprint, not attempt ID.
- Receipt revisions form a latest-only chain within the same effect and attempt; no cross-attempt correction parent exists.
- Manifest digest is not validated against the reservation.

**Not established**
1. Who allocates each canonical ID, uniqueness scope, command/effect cardinality or durable high-water/recovery rules.
2. Which exact user action authorizes a new attempt, and whether a terminal state is sufficient or merely a prerequisite.
3. Whether same-byte manual rerun is a new command/effect/attempt versus a transport duplicate.
4. Whether changed request bytes/fingerprint create a new EffectId, new CommandId, or a correction-linked attempt.
5. The immutable correction-parent representation and whether it binds original manifest, receipt, artifacts and reason.
6. A coordinator-level authorized-new-attempt path or a persisted/authenticated authorization decision.
7. A reservation-to-manifest digest equality check and receipt binding to that reservation.

No new T2/T3/T4/T6 assertion is justified until these owner choices are made. Existing same-attempt retry, terminal no-replay, outbox idempotency and receipt same-attempt predecessor tests are complementary and should be preserved.

## 7. Safe disposition

D-INT-02 remains **OPEN**. T2 remains **BLOCKED** on identity ownership/reservation and D-INT-01 manifest semantics; T3/T4 remain **BLOCKED** on redelivery versus user-rerun/correction semantics; T6 remains **BLOCKED** on authoritative reservation-to-receipt manifest binding. T5 currentness remains separately blocked by D-INT-03. No allocator, authorization model, command/effect cardinality, correction relation or manifest-binding policy is inferred.

No code, tests, workflows, schemas, canonical IDs, receipt compatibility, PRs or runtime/provider/host/storage/transport choices changed. Tests, CI, device and host execution were **NOT RUN**. Issue #1 remains OPEN; C0 remains BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.
