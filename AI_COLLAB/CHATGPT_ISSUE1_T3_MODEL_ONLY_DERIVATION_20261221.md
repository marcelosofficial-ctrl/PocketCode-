# Issue #1 — T3 model-only derivation: dispatch redelivery, rerun and reconciliation

Date: 2026-12-21  
Status: COMPLETE at abstract/model level only  
Scope: Owner-authorized T3 derivation. No source/test edits; tests and CI NOT RUN.

## 1. Evidence boundary and source pins

The active branch was refreshed at HEAD `6f7f92fd829ad4bdec42ce247136465c0d875fac`. The following existing source/test blobs were reviewed in the preceding T3 investigation and retained as the exact evidence pins for this derivation:

| File | Blob SHA |
|---|---|
| `scripts/request_manifest.py` | `134546e1927d8e3c356f29ccc7351f81a9872cc4` |
| `scripts/test_request_manifest.py` | `e58becceed4445ae8ab973346a58f4829f7e8daa` |
| `scripts/dispatch_reconciliation.py` | `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d` |
| `scripts/test_dispatch_reconciliation.py` | `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9` |
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |
| `scripts/test_fake_coordinator.py` | `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` |

These pins identify the reviewed material; they do not imply durable production behavior, complete coverage, or execution in this continuation.

## 2. Derived assertions

| ID | Model assertion | Disposition |
|---|---|---|
| T3-A | Transport redelivery preserves the original command, effect, attempt and immutable request identity. | DERIVABLE |
| T3-B | Transport redelivery alone never allocates a new attempt. | DERIVABLE |
| T3-C | An explicitly authorized rerun preserves command/effect identity but receives a fresh coordinator-allocated attempt identity. | DERIVABLE under D-INT-02A |
| T3-D | Byte-identical requests may still represent distinct attempts when a valid explicit rerun authorization exists; byte equality alone does not establish redelivery. | DERIVABLE, bounded by D-INT-01 |
| T3-E | Retrying an ambiguously acknowledged dispatch under an exact idempotency contract reuses the same attempt and request identity. | EXISTING BEHAVIOR TO PRESERVE |
| T3-F | An authoritative provider lookup matching the exact existing attempt/request may be adopted without allocating another attempt. | EXISTING BEHAVIOR TO PRESERVE |
| T3-G | Missing, non-authoritative or inconsistent lookup evidence cannot justify a new attempt or unsafe replay. | EXISTING FAIL-CLOSED BEHAVIOR TO PRESERVE |
| T3-H | A terminal attempt must not be replayed as though it were a newly authorized rerun. | DERIVABLE |
| T3-I | Changed semantic request classification must not be inferred from invented manifest rules; it depends on the unresolved D-INT-01 specification. | BOUNDED / BLOCKED |
| T3-J | Reconciliation and provider retry logic must not become an implicit user-rerun or attempt-allocation mechanism. | DERIVABLE |

## 3. Existing helper behavior and coverage

The pure reconciliation helper operates on an existing attempt; it does not allocate identities or mutate durable state. Its decision model preserves effect, attempt and request identity on reuse. It reuses an idempotency token only when one is present.

- A reserved attempt with no lookup result can proceed as the first dispatch.
- Acknowledged/running attempts are polled rather than dispatched as new attempts.
- A terminal attempt is not replayed.
- An authoritative provider match for the exact identity can be adopted.
- An authoritative final non-acceptance matching the exact identity can permit retry of that same attempt.
- A narrowly defined exact idempotency contract can permit same-attempt retry.
- Non-authoritative or eventually consistent absence, unknown lookup without a contract, and mismatched identity lead to hold/conflict rather than speculative replay.

Existing tests exercise same-attempt retry, authoritative matching lookup, mismatched-attempt rejection, terminal no-replay and fail-closed ambiguous lookup paths. This is evidence about the current pure helper/test model only. It is not proof of provider semantics, a durable outbox, a production authorization contract, or atomic coordinator allocation.

## 4. Boundary between redelivery and rerun

D-INT-02A distinguishes two operations that must not be conflated:

1. **Transport redelivery/retry:** continuation of the same logical attempt, preserving its command/effect/attempt/request identity and using the exact idempotency/reconciliation conditions that apply.
2. **Explicit authorized rerun:** a new logical attempt under the same command/effect, with typed authorization scoped to that operation and fresh coordinator-allocated attempt identity.

A reconciliation retry is not user authorization. A provider lookup is not authorization. A changed payload is not authorization. A byte-identical payload is not proof of redelivery. The model must keep those distinctions even where the concrete representation remains unspecified.

## 5. Unresolved dependencies and limits

- D-INT-01B's exact manifest fields, canonical encoding, field order, normalization, missing-versus-UNAVAILABLE treatment, empty-input semantics and golden bytes remain unrecovered. Therefore no byte-level semantic equality or changed-request classifier is asserted here.
- D-INT-02A still lacks a concrete typed authorization schema, identifier grammar, replay/consumption and idempotency representation, and atomic allocation/storage/concurrency/crash-recovery contract.
- Cross-attempt current-result selection belongs to D-INT-03A/T5; T3 does not redefine it.
- Provider lookup authority and idempotency guarantees must be evidenced by a future concrete provider contract; helper branches alone do not establish them.

## 6. Execution and authorization record

**VERIFIED:** The branch HEAD and source pins listed above were recorded in the T3 investigation; the abstract distinctions are consistent with the selected D-INT-02A model and reviewed helper behavior.  
**INFERRED / DERIVABLE:** T3-A through T3-D, T3-H and T3-J at abstract model level.  
**UNKNOWN / BLOCKED:** Exact manifest semantics, authorization wire/schema and durable allocation/recovery details described above.  
**NOT RUN:** Tests, CI, provider calls, workloads, host operations and deployment. No source or test files were edited.

T3 is complete as a model-only derivation, not as implementation or Issue #1 acceptance evidence. **Next authorized unit: T4 model-only derivation.** T8 remains unauthorized; D-INT-04 4C remains deferred. Issue #1 remains OPEN with seven acceptance criteria unchecked.
