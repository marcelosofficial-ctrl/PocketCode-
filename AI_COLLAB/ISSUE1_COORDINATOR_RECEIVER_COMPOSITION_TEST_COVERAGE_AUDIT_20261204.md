# Issue #1 — coordinator/receiver composition test-coverage audit

**Date:** 2026-12-04  
**Status:** Unit 32 source-only audit; NOT RUN. No owner decision or implementation/test authorization inferred.  
**Scope:** Exact-head review of coordinator reservation, fake receiver idempotency, and receipt-manifest digest composition. Map existing focused tests to D-INT-01/02 and T2/T3/T4/T6. Preserve current tests and behavior.

## 1. Pinned source and test set

Audited active branch HEAD `1741590f50038492310ad75a337c9ff2447cc93f`. Exact blob pins:

| File | Blob |
|---|---|
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |
| `scripts/test_fake_coordinator.py` | `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` |
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| `scripts/test_request_manifest_receipt.py` | `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7` |
| `scripts/request_manifest.py` | `d48941370cfce9d746fa74f0c41dde2b6d349e9b` |

The T2/T3/T4/T6 prerequisites were checked against the deterministic test spec and D-INT decision register at this same branch head.

## 2. Findings by seam

### A. New-attempt authorization through FakeCoordinator

**Source:** `FakeOutboxStore.reserve` accepts `new_attempt_authorized` (default false). If an effect already has an active attempt, the predecessor must be terminal and the argument must be literal `True`. `FakeCoordinator.reserve` has no corresponding parameter and calls the store with only effect, attempt, fingerprint, bytes and creation time. It therefore exposes no coordinator-level authorized-new-attempt path.

**Existing tests:**
- `test_fake_outbox.py::test_effect_id_new_attempt_requires_terminal_and_explicit_authorization` covers the lower-level store: nonterminal predecessor rejects; terminal predecessor without authorization rejects; literal true allows the new attempt.
- `test_fake_coordinator.py::test_reservation_records_outbox_and_journal`, `test_reservation_replay_is_idempotent`, `test_reservation_event_append_is_repaired_after_crash`, and `test_reservation_event_is_attempt_bound_and_reservation_replay_after_claim_is_safe` cover initial reservation, replay, repair and event identity.
- Coordinator retry tests such as `test_same_attempt_retry_uses_current_fence_for_projection` cover same-attempt transport recovery, not a user-authorized new attempt.

**Coverage conclusion:** Lower-level authorization and coordinator initial-reservation/replay are covered separately. No test exercises authorized new-attempt composition through the coordinator; the wrapper currently cannot accept that argument. Do not add a test that chooses how coordinator authorization should work. D-INT-02 must first define the authorizing user action, identity allocator/authority, command/effect cardinality, reservation authority and correction lineage. T2/T3/T4 remain BLOCKED; same-attempt retry coverage is retained.

### B. Receiver idempotency and AttemptId

**Source:** `FakeOutboxStore.consume(effect_id, request_fingerprint, provider_reference)` has no AttemptId parameter and stores one consumer receipt under EffectId. A repeat with the same fingerprint returns `duplicate`; a different fingerprint for that EffectId returns `conflict`.

**Existing tests:**
- `test_fake_outbox.py::test_duplicate_delivery_is_deduplicated` proves same-EffectId/same-fingerprint duplicate handling and preservation of the original provider reference.
- `test_fake_outbox.py::test_same_effect_with_changed_fingerprint_is_conflict` proves changed-fingerprint conflict under the same EffectId.
- The dispatch-reconciliation tests separately preserve same-attempt retry identity; they do not add AttemptId to receiver deduplication.

**Coverage conclusion:** The current EffectId+fingerprint receiver behavior is already directly tested; repeating those assertions would be duplicate coverage. There is no cross-attempt receiver test because the API has no AttemptId input. Whether a correction/new execution reuses EffectId or creates a new EffectId is an owner decision under D-INT-02. Under same-effect/new-attempt semantics, the present receiver key cannot distinguish attempts; under new-effect semantics, it naturally sees a different key. Neither rule may be selected by a test author. Defer cross-attempt assertions until D-INT-02 settles identity scope and redelivery-versus-rerun authority. T3/T4 remain BLOCKED.

### C. Manifest digest through receipt creation

**Source:** `ResultReceiptStore.create_receipt` accepts optional `request_manifest_sha256`. When supplied it validates lowercase SHA-256 syntax and includes the value in the receipt fingerprint; when omitted it preserves the legacy canonical shape. It does not retrieve a reservation or compare the digest with a reserved manifest. `FakeCoordinator.create_result_receipt` neither accepts nor forwards this keyword; it forwards evidence, artifacts, projection and journal data only.

**Existing tests:**
- `test_request_manifest_receipt.py::test_omitted_digest_keeps_the_old_receipt_shape` protects legacy omission.
- `test_manifest_digest_is_bound_and_source_text_is_absent` proves direct-store digest inclusion and that source text is not placed in the receipt.
- `test_changed_source_changes_the_receipt` proves changed source produces a different manifest-bound receipt fingerprint.
- `test_bad_digest_is_rejected` proves malformed digest rejection.
- `test_result_receipts.py` covers receipt immutability, revisions and same-effect/same-attempt predecessor constraints.
- `test_fake_coordinator.py` exercises coordinator-created receipts from accepted attempt evidence, but no test passes a manifest digest through the coordinator.

**Coverage conclusion:** Optional digest behavior is covered at the direct receipt-store boundary. Coordinator forwarding is not covered and is not currently possible through its signature. No test verifies reservation-to-receipt digest equality, because the reservation model stores caller-supplied fingerprint/request bytes without a manifest object/version/digest source of truth. T6's exact binding test depends on T2 reservation semantics and D-INT-01 canonical manifest/legacy rules plus D-INT-02 authority. Preserve legacy omission; do not add a wrapper keyword or equality assertion ahead of those decisions.

## 3. T-case disposition and smallest safe delta

| Test case | Audit disposition |
|---|---|
| **T2** reservation binds exact manifest/effect | Existing reservation tests are adjacent only. Missing manifest-bound coordinator composition is real, but blocked on D-INT-01 and D-INT-02 identity/authority rules. |
| **T3** redelivery versus explicit rerun | Same-attempt redelivery/retry is covered. Authorized distinct rerun and receiver attempt scope are unresolved under D-INT-02; defer. |
| **T4** correction lineage | Same-attempt receipt predecessor and artifact/receipt association guards exist. No command/effect/attempt correction-parent model. Defer until D-INT-02 defines cardinality and parent relation; do not overload receipt predecessor. |
| **T6** receipt-manifest binding | Direct optional digest tests exist; coordinator forwarding and authoritative reservation comparison do not. Blocked on D-INT-01 + D-INT-02 and T2. |

**No new assertion is justified in this unit.** The uncovered coordinator seams are genuine composition gaps, but their correct behavior depends on unanswered owner policy. Existing lower-level and same-attempt tests should remain unchanged. Once decisions are complete and separate test-edit authorization exists, the smallest useful delta is: (1) coordinator reservation behavior for the selected authorization/identity rule; (2) receiver deduplication behavior for the selected EffectId/AttemptId scope; and (3) coordinator receipt creation forwarding plus comparison to the authoritative reservation manifest, including explicit legacy/missing-digest cases. Do not duplicate the direct-store digest tests or same-attempt retry tests.

## 4. Guardrails and disposition

D-INT-01 and D-INT-02 remain OPEN. T2/T3/T4/T6 remain BLOCKED. This audit does not change the contract, decision register, test specification, source, tests, canonical IDs or PRs. No owner answer, default policy or implementation authorization is inferred. No tests, CI, device or host execution occurred (**NOT RUN**). Issue #1 remains OPEN with seven unchecked acceptance criteria; C0 remains BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, the Pyodios artifact/no-rerun rule and owner-controlled PR #2/#3/#4.
