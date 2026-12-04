# Issue #1 — D-INT-03 current-attempt projection and history source audit

**Date:** 2026-12-04  
**Status:** Source-only audit at exact branch HEAD; no owner decision inferred; NOT IMPLEMENTED / NOT RUN.  
**Audited HEAD:** d67b5d0c068fb4b39173cae79bc6154770fb38af  
**Scope:** Attempt selection, per-attempt projection, fencing, dispatch reconciliation, history/rebuild behavior and T5/T9 boundaries.

## 1. Exact source baseline

The following blobs were read from the audited HEAD:

| File | Blob |
|---|---|
| scripts/execution_projection.py | f32237c8c5ee5d62b0416b3dd867515ce567c21b |
| scripts/test_execution_projection.py | cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1 |
| scripts/fake_coordinator.py | 6d1b82b911a46963d571f1b78d5e64eaa816df72 |
| scripts/test_fake_coordinator.py | bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271 |
| scripts/fake_outbox.py | bc31c2c241ce898374cbb145963e9fd12150c194 |
| scripts/test_fake_outbox.py | a99bf56978931af92f8823b6301cdd1ca195cf00 |
| scripts/dispatch_reconciliation.py | 165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d |
| scripts/test_dispatch_reconciliation.py | 7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9 |

Decision and test prerequisites were compared with D-INT-03 in ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md, T5 in ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md, and the D-INT traceability matrix. Those documents explicitly leave currentness owner-defined and T5 blocked.

## 2. What the current source actually does

### 2.1 Pure verdict projection is explicitly attempt-scoped

project_verdict(expected_attempt_id, lifecycle, exit_observation, program_failure) requires every supplied observation to carry exactly the expected attempt ID. It validates positive integer sequence values (excluding booleans), producer classes, observation kinds and field combinations. It does not query a command/effect, select an attempt, read a journal, or compare observations across attempts.

The helper receives at most one lifecycle, one exit and one failure observation. It does not sort them or select a “latest” observation. Its docstring assigns authentication, attempt authorization, deduplication, policy validation and persistence to the caller. PASS/FAIL rules are fail-closed; wrapper/interpreter observations cannot be promoted to a direct-child exit. Sequence is validated as positive, not used as a global currentness order.

Existing focused tests explicitly reject a stale child-exit attempt and a stale lifecycle attempt. They also cover invalid producers, malformed sequences, unknown states and contradictory evidence. This is per-call identity validation, not a cross-attempt current-view rule.

### 2.2 Fake outbox has an internal active-attempt selector

FakeOutboxStore stores records by (effect_id, attempt_id) and keeps _active_attempt[effect_id]. get(effect_id) resolves through that in-memory selector; get(effect_id, attempt_id) can address a specific retained record.

A first reservation sets the selector. A new attempt for the same effect is accepted only if the previously selected record is terminal and new_attempt_authorized is True; successful reservation changes the selector to the new attempt. Existing attempt IDs are idempotent only for the same fingerprint and bytes; changed request under the same attempt conflicts. The test test_effect_id_new_attempt_requires_terminal_and_explicit_authorization covers this behavior and verifies that default lookup returns the newly reserved attempt.

This is a real internal model selection mechanism and must not be described as “no pointer exists.” But it is not, by itself, the D-INT-03 product decision: the selector is private, in-memory, scoped to an effect, and not a command-level/user-facing current-result or historical-view contract. The boolean authorization input is supplied to the model; the model does not establish who authorized it or whether the event represents a correction, rerun or other user action.

### 2.3 Fake coordinator projections require an explicit attempt

Observation recording and projection methods take both effect and attempt IDs. The live-observation guard loads that exact record and checks its fence, dispatch state, lease interval and observation time. The journal append binds effect, attempt and fence. It does not compare the supplied attempt to a command-level current attempt.

For verdict projection, the coordinator selects accepted journal events matching the requested effect and attempt, orders them by journal sequence, and checks terminal-evidence fences against that attempt record's current fence. A terminal observation carrying an older fence causes an INCOMPLETE projection requiring reconciliation. The focused test test_old_fence_terminal_observations_force_incomplete_after_authorized_retry covers that fail-closed path. The report-state projection excludes stale-fence collection/cleanup observations and records a reason; absent a unique valid observation, the projected state is unknown.

Within one attempt, lifecycle observations are checked in journal-sequence order: nonterminal states cannot regress, a terminal state cannot be followed by another lifecycle state, and multiple terminal observations require reconciliation. Multiple exit or failure observations also require reconciliation. This is accepted-event order within the selected attempt, not producer wall-clock ordering and not a comparison between attempts.

### 2.4 Rebuild and dispatch reconciliation do not define global history policy

rebuild_effect(effect_id) uses the outbox's default lookup, hence the internal active-attempt selector, then folds that attempt's matching journal events in sequence order. It surfaces missing claim/dispatch/acknowledgement/retry-authorization journal events rather than silently presenting an earlier state. It returns one rebuilt effect state and does not expose a list/query contract for all historical attempts or receipts.

decide_ambiguous_dispatch receives an explicit DispatchContext containing one effect ID and one attempt ID. It can poll an acknowledged/running attempt, refuse replay of a terminal attempt, adopt an exact authoritative lookup, retry the same attempt only after final exact-scope absence or a matching documented idempotency contract, or hold unknown. It never allocates a new attempt or decides which attempt is current. Its tests cover stale/mismatched lookup identity and same-attempt retry behavior.

## 3. Evidence coverage versus the D-INT-03 question

**VERIFIED from source and test definitions:**
- Explicit attempt mismatch is rejected by the pure projection helper.
- Fake coordinator observations are bound to effect, attempt and lease fence.
- Stale worker observations are rejected at append time; stale-fence terminal evidence is fail-closed at projection.
- Lifecycle progression and contradictory/multiple observations are checked in journal sequence order.
- The fake outbox retains per-attempt records and changes its private active-attempt selector only after a terminal predecessor and an explicit authorization flag.
- Dispatch reconciliation preserves the supplied attempt and does not mint one.

**Not established by these tests/models:**
- The authoritative product rule for when a newly authorized attempt becomes current, including cancellation, failure, concurrent authorization or a correction that races with another attempt.
- A command-level current-attempt relation spanning multiple effects.
- A user-facing query that returns current B while retaining A as explicitly historical, under B-first/A-late completion and alternate replay/rebuild orders.
- A guarantee that the private in-memory active selector is durable, authenticated, recoverable across processes or the canonical currentness source for receipts, artifacts and release authorization.
- An end-to-end cross-attempt history projection. Explicit lookup can retrieve a retained outbox record by attempt ID, but the coordinator's rebuild/projection APIs do not supply a unified history view.

The existing stale-attempt and stale-fence tests are necessary and should be preserved. They do not duplicate or satisfy T5. The new-attempt outbox test demonstrates an internal selector but does not test reverse completion, late A evidence, current B receipt/artifact selection or history query semantics.

## 4. Non-duplicative gaps and safe boundary

1. **Do not add a timestamp/arrival winner.** Current projection orders accepted journal records by sequence inside one attempt. No source supports choosing a global current attempt by producer time, completion time or last callback.
2. **Do not equate _active_attempt with the owner decision.** Record the internal selector as existing model behavior, while leaving the product-level currentness authority and its durability unresolved.
3. **Keep stale-evidence assertions scoped.** Per-attempt ID/fence rejection is independently useful and remains valid regardless of how D-INT-03 is answered.
4. **T5 needs owner semantics first.** Once D-INT-03 and the relevant D-INT-02 attempt-creation authority are answered, derive the smallest A/B reverse-completion and rebuild/history cases. Assert only the chosen current-view and historical-query behavior; retain current stale-ID/fence tests without restating them.
5. **Cross-attempt T9 remains blocked.** Artifact/receipt membership checks must not be expanded into a “current attempt” rule by inference. Preserve existing same-attempt receipt predecessor and release protections.

No source change or new test is justified in this unit. The key distinction is: **the model has an internal per-effect active-attempt selector and robust per-attempt fencing, but the owner-defined current-attempt/history contract remains OPEN.**

## 5. Canonical traceability and disposition

The existing D-INT-03 matrix maps this decision to LOOP-02, LOOP-03, LOOP-05, LOOP-07 and LOOP-09; CASE-04, CASE-05, CASE-06, CASE-11 and CASE-16; and relevant OD-09..OD-12 obligations. This audit preserves those identifiers and their existing status. It does not claim canonical acceptance or user-visible current-view proof.

D-INT-03 remains **OPEN**. T5 remains **BLOCKED**. Cross-attempt T9 remains **BLOCKED** pending D-INT-03 and D-INT-05 prerequisites. No owner answer is inferred. No code, tests, workflows, schemas, canonical IDs, PRs, runtime/provider/host/storage/transport decisions or release semantics changed. Tests, CI, device and host execution were **NOT RUN**. Issue #1 remains OPEN; C0 remains BLOCKED / INCOMPLETE. Preserve the Pyodios artifact/no-rerun rule and owner-controlled PR #2/#3/#4.
