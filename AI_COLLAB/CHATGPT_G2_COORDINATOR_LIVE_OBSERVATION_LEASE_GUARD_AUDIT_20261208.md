# G2 — live-observation lease guard and entry-point coverage audit

**Unit:** 186  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `6740db31735e2052871f5cd056c04f60f3d3d7d1`  
**Disposition:** exact-head source/test audit only. G2 implementation remains unauthorized; no source/test edits or tests were run.

## Scope and exact pins

This audit isolates the coordinator's shared precondition for accepting worker observations. It does not revisit the already-audited execution-projection signal/provenance guards, journal fencing identity, dispatch authority flags, or outbox acknowledgement lease checks.

| File | Reviewed blob |
|---|---|
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |
| `scripts/test_fake_coordinator.py` | `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` |
| `scripts/fake_outbox.py` (lookup dependency) | `bc31c2c241ce898374cbb145963e9fd12150c194` |

The reviewed source/test blobs are unchanged at the current branch HEAD. The helper under review is `FakeCoordinator._require_live_observation_lease(effect_id, attempt_id, fence, now)`.

## Verified current behavior

The helper first calls `store.get(effect_id, attempt_id)`. A missing reservation/attempt `KeyError` is translated to `OutboxConflict("observation has no matching reserved attempt")`. For a found record it rejects, before the caller can append an observation, if any of these conditions holds:

1. `fence` is a bool, not an int, nonpositive, or unequal to the record's current fence.
2. The outbox state is not `dispatching` or `acknowledged`.
3. Either lease-claim or lease-expiry timestamp is absent.
4. `now` is a bool or not an int.
5. `now` is earlier than lease claim or at/after lease expiry.

All such cases raise `OutboxConflict` with the current-lease requirement message. A successful guard returns normally; it does not mutate the outbox or journal.

Five public observation methods call this same guard before appending: lifecycle, exit, program-failure, collection and cleanup observation. Collection and cleanup methods then apply their own state allowlists. The guard therefore protects the common append boundary, while the individual observation payload/state contracts remain separate.

## Existing test coverage and precise gap

The focused coordinator suite has broad positive-path integration coverage for lifecycle and child-exit observations, collection and cleanup observations, receipt projection, stale-fence projection, and recovery. In particular:

- `test_expired_lease_cannot_append_terminal_observation_before_new_fence` uses the lifecycle route after recovery and verifies that no lifecycle event is appended.
- `test_old_fence_terminal_observations_force_incomplete_after_authorized_retry` proves that already-accepted earlier-fence observations remain visible to projection after a later retry; it does **not** exercise rejection of a stale fence at the append guard.
- Positive workflows call lifecycle, exit, collection and cleanup observation routes under a current lease.
- The focused suite contains no call to `record_program_failure_observation()`.

The expired-lease test is a single lifecycle-route case. The suite does not directly pin the helper's malformed-fence matrix (bool, zero, negative, non-integer, or a positive but mismatched fence), malformed `now` types (bool, float or string), missing-attempt translation, or rejection while the record is not yet dispatching/acknowledged. It also does not assert a full before/after journal and outbox snapshot for these rejected observations.

This is a bounded test-coverage gap, not evidence that the guard is defective. Source inspection shows the predicates and early raise are present. The existing test's exact-expiry rejection is recorded as current model behavior; this audit does not promote it into a new trusted-clock or product expiry policy.

## Proposed test-only delta (owner-gated)

**M186-01 — direct live-observation lease guard rejection matrix.**

If G2 test changes are later authorized, add focused coordinator tests using a real reserved/claimed/dispatching fixture and the public lifecycle observation method:

- Table-drive invalid fences: `True`, `0`, `-1`, `1.0`, `"1"`, and a positive integer different from the active fence.
- Table-drive invalid `now` values: `True`, `1.0`, and `"21"`, with the fixture's valid lease interval otherwise unchanged.
- Separately exercise a missing attempt and an attempt still in the `leased` state before dispatch intent.
- For every rejected case, assert `OutboxConflict` and that journal accepted events/conflicts and the outbox record are unchanged.
- Retain one valid in-lease control to show the same public route still appends its expected event.

Do not change exception classes/messages, coerce values, add new timestamp policy, or infer trusted time. Do not use these tests to settle equality/expiry semantics, lease duration limits, worker authentication, or provider behavior. A separate small coverage candidate is a direct test of the currently uncalled `record_program_failure_observation()` route, asserting only its model payload/append behavior and not producer authenticity.

## Disposition

- **VERIFIED (source inspection):** shared lease guard predicates, KeyError translation, and five guarded public observation routes at the exact reviewed blobs.
- **VERIFIED (test inspection):** lifecycle expired-lease rejection and multiple valid observation workflows exist; the old-fence projection test is not a stale-append rejection test.
- **INFERRED:** direct malformed-guard matrix and no-mutation assertions are useful additions; the program-failure observation method lacks direct test invocation.
- **OPEN / OWNER-GATED:** M186-01 and the optional program-failure route test require explicit G2 test-change authorization. Slice 1 approval does not authorize G2 changes.
- **NOT RUN:** all Python tests, CI, browser/runtime, provider, host, integration and device checks.
- **UNCHANGED:** Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED. No runtime, provider, storage, transport, origin or execution-profile decision is made.

**Unit 186 complete:** exact-head coordinator observation-lease guard inventory recorded without duplicating prior lease, journal-fence or projection audits. Next: Unit 187, refresh the queue and select the next distinct exact-head public-helper/checker gap.
