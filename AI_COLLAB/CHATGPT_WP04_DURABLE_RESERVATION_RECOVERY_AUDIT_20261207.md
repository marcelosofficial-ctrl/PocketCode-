# WP-04 — Durable reservation and dispatch-recovery evidence audit

**Unit:** 125 | **Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Disposition:** SOURCE-REVIEW ONLY. D-06 remains proposed/owner-review required; WP-04 remains BLOCKED. No store, provider, runtime, account, cost, tenant identity authority or persistence design was selected. No source/test edits, tests, CI, provider calls, workloads or device actions ran.

## Executive finding

The active branch contains a useful sequential in-memory outbox model and a fail-closed ambiguous-dispatch decision helper. It does **not** contain durable tenant-scoped reservation, cross-process transactionality/fencing, restart recovery, authenticated provider lookup, or a provider-enforced idempotent-start guarantee. The DR-01..DR-12 checklist correctly demands those proof layers; none is closed by the fake model.

The most important boundary is the difference between:
- **Model branch behavior:** deterministic transitions under one Python object's control.
- **Durable coordinator behavior:** atomic uniqueness, lease/fence and crash recovery across processes/restarts.
- **External provider behavior:** actual idempotency-token scope/retention, lookup consistency and authoritative final absence.

The current code supports the first only. Exactly-once external execution is not established.

## DR-01..DR-12 crosswalk

| Case | Current source/test evidence | Disposition |
|---|---|---|
| DR-01 concurrent identical requests | `FakeOutboxStore.reserve()` uses an in-process dictionary keyed by (effect_id, attempt_id); no concurrency/unique-constraint test. | **NOT PROVEN**; no atomic cross-process reservation. |
| DR-02 same tenant/key, changed semantic fingerprint | Existing attempt identity rejects changed supplied fingerprint/bytes. No tenant/idempotency-key identity or canonical semantic fingerprint/schema-version binding. | **PARTIAL MODEL ONLY**; required semantic scope absent. |
| DR-03 same key in different tenants | No tenant field in Reservation/OutboxRecord or tenant-scoped store key. | **NOT IMPLEMENTED/TESTED**; isolation cannot be inferred. |
| DR-04 crash after reservation, before dispatch intent | `fail_before_commit` tests all-or-nothing mutation within one method call. It does not kill/reopen a process or test a durable transaction. Reservation and dispatch-intent naming/semantics also need precise mapping: the model creates a pending record atomically, while later `mark_dispatching()` records send intent. | **MODEL FAILPOINT ONLY**. |
| DR-05 crash after intent, before provider call | `mark_dispatching()` precedes the conceptual external call; expired dispatching state becomes reconciling and cannot be claimed. No provider call ordering/crash injection or durable recovery. | **PARTIAL MODEL ONLY**. |
| DR-06 provider accepts, acknowledgement lost | Pure `dispatch_reconciliation` helper can adopt an exact caller-supplied found result; no real provider, stable token persistence in FakeOutbox reservation, or external single-job proof. | **PURE DECISION ONLY**. |
| DR-07 lookup unknown/unavailable | Fake outbox holds the reconciling state when identity/authority is false or lookup is non-final; pure helper also returns hold_unknown. No persistence/restart evidence. | **MODEL BRANCH COVERED; durability NOT PROVEN**. |
| DR-08 authoritative final absence | Same-attempt retry branch exists when caller supplies exact identity, authority and finality booleans. The helper/model do not authenticate those claims or prove provider consistency/finality. | **MODEL BRANCH ONLY**; provider guarantee UNKNOWN. |
| DR-09 lease expires while first worker is blocked in dispatch | Sequential tests cover expiry/fencing and prohibit claim after dispatch intent. No two-worker/process race with first worker blocked in an external call. | **PARTIAL MODEL ONLY**. |
| DR-10 restart after provider acceptance before provider ID persistence | No persistent store, process restart/reopen, provider token lookup or recovered provider-ID test. | **NOT IMPLEMENTED/TESTED**. |
| DR-11 foreign tenant/job/attempt or changed fingerprint/policy terminal evidence | Outbox has no tenant or policy binding and no trusted terminal-event ingress; separate journal models do not compose this dispatch reservation with authenticated provider evidence. | **NOT IMPLEMENTED/TESTED**. |
| DR-12 tombstone/retry retention and expiry | No tombstone, retention deadline, expiry policy, or clock-controlled retention test in FakeOutbox. | **NOT IMPLEMENTED/TESTED**. |

## Source-pinned trace

Pins were fetched from active branch HEAD `1f71fd1767dd773da26068d481f7fa82ae165c6d`.

- `scripts/fake_outbox.py` — `bc31c2c241ce898374cbb145963e9fd12150c194`. Module declares itself synchronous/in-memory. `Reservation` contains effect/attempt, supplied request fingerprint/bytes, sequence and optional creation time; `OutboxRecord` holds state, lease owner/expiry/fence, provider reference and timestamps. Internal maps are Python dictionaries; reservation key is (effect, attempt), active-attempt key is effect only. There is no tenant, normalized idempotency key, policy revision, durable commit, restart API or tombstone.
- `scripts/test_fake_outbox.py` — `a99bf56978931af92f8823b6301cdd1ca195cf00`. Tests cover synchronous reservation replay/conflict, simulated pre-commit failpoint, lease expiry/fence, dispatch-intent recovery, found/unknown/final-absence branches, timestamps and stale acknowledgement. These are useful deterministic model regressions, not persistence or process concurrency tests.
- `scripts/dispatch_reconciliation.py` — `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d`. `DispatchContext`, `ProviderLookup` and `IdempotencyContract` carry effect/attempt, fingerprint, endpoint, account, token, provider/API/region, authority/finality and retention flags. Its module doc explicitly delegates provider authentication, account/endpoint verification, original-request loading and real API enforcement to the caller. The boolean contract fields are assertions, not verified provider documentation or API responses.
- `scripts/test_dispatch_reconciliation.py` — `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9`. Covers pure helper decisions: exact identity adoption, mismatch conflict, non-authoritative/unknown hold, final-absence retry, token retention and changed-parameter contract rejection. No provider integration.
- `AI_COLLAB/IDEMPOTENCY_RECOVERY_FALSIFICATION_CHECKLIST_20261029.md` — `534ba2b67ee7227b3e02a7a27d74ff6b2ba9e158`. DR-01..12 explicitly require persistence-backed races, authenticated tenant isolation, crash/reopen, provider-specific lookup/idempotency, terminal binding and retention-clock evidence.
- `AI_COLLAB/DURABLE_ADAPTER_CONTRACT_20261106.md` — `413d866a2137cff01c0d35d0668fbd3420640755`. T1–T5 require atomic reservation/event/outbox, lease/fence, pre-I/O dispatch intent, authoritative reconciliation and trusted event append. It is an adapter-neutral proposed contract, not a selected-store implementation.
- `AI_COLLAB/FAKE_OUTBOX_MODEL_20261106.md` — `4010f1a40cc3247eca946354840e85ea3a134243`. Explicitly limits the model to deterministic in-memory behavior and caller-supplied reconciliation assertions.
- `AI_COLLAB/OWNER_DECISION_REGISTER_20261029.md` — `e67b2659cf2d71ef77d8e4619c91143e71062470`. D-06 is a proposed default requiring owner review; D-06..D-08 remain proposals. No exactly-once claim without provider semantics.

## Important correction: timestamp guard packet is stale

`OUTBOX_RECONCILIATION_TIMESTAMP_GUARD_20261120.md` (`642edbeb472fce309a49d5c5b5d208059427fd69`) still says `resolve_reconciliation()` accepts missing `now`. That statement does **not** match the active source/test blobs above: both the `found` and final `not_found` branches now reject missing, boolean, non-integer and negative timestamps before mutation. `test_reconciliation_requires_valid_timestamp_and_rejects_atomically` includes `None` and invalid values; positive observation-time tests also exist. Treat the older packet's gap as superseded by current source/test, not as a live defect. This correction verifies field validation only; supplied timestamps and caller authority booleans are not trusted provider evidence.

## Evidence still required before WP-04 can close

1. Resolve WP-01 tenant/principal/key identity semantics and D-06 owner review; define exact normalized key scope and semantic fingerprint version/content. Do not invent the tenant authority.
2. Resolve WP-03 D-05 policy-at-dispatch barrier. Required/applied policy identity must be bound into the exact attempt before dispatch claims can be made.
3. Owner explicitly selects and authorizes a $0-compatible store and provider boundary; pin exact engine/build, transaction and durability settings, provider/API/SDK version, account/region scope and documented idempotency/lookup semantics. No account/workload/provider call is authorized now.
4. For the selected store, prove unique tenant/key reservation under concurrent independent processes, same/different fingerprint outcomes, atomic reservation/event/outbox, monotonic fencing and stale-writer rejection, crash injection around every commit, process restart/reopen, backup/restore and clock-controlled tombstone retention.
5. For the selected provider, prove same-token concurrent start deduplication, token scope and retention, changed-parameter rejection, exact original-operation lookup, lookup consistency/finality, outage/unknown behavior and stable recovery after lost acknowledgement. If no authoritative lookup or provider idempotency exists, preserve UNKNOWN and forbid automatic redispatch.
6. Prove authenticated terminal ingress binds tenant/job/effect/attempt/request fingerprint/policy and trusted producer provenance; mismatches quarantine and cannot affect verdict/artifact release.
7. Keep model, durable-store and provider evidence as separate rows with exact revisions, raw outputs and environment details. Fake-only passes do not close DR-01..12 or establish exactly-once execution.

## Scope and handoff

D-06 remains proposed/owner-review required; D-05 and WP-04 remain BLOCKED. This audit does not choose a store/provider, settle D-01..D-04 or D-06..D-08, modify LOOP-01..14 / CASE-01..16, authorize implementation, tests, accounts, spending, workloads, Actions, deployment, PR changes or canonical acceptance. Issue #1 remains OPEN with seven unchecked criteria and zero comments. No tests, CI, provider calls, workloads or device actions ran for Unit 125.

**Next:** Unit 126 — WP-05 D-04/D-08, COORD-04/05/11/12 and RH-01..14 trusted evidence/report-history durability source and test inventory/audit only. WP-05 remains BLOCKED on owner identity decisions, authenticated producer boundary and selected store; do not claim durable report history.
