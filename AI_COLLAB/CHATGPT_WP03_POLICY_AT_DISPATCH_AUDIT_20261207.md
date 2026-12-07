# WP-03 — Policy-at-dispatch contract and evidence gap audit

**Unit:** 124 | **Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Disposition:** SOURCE-REVIEW ONLY. D-05 remains BLOCKED. No boundary, provider, runtime, account, cost, policy authority, storage or transport was selected. No code/tests/CI/provider calls/workloads/device actions ran.

## Executive finding

The repository specifies a strong future policy-at-dispatch requirement, but the current coordinator/outbox/reconciliation composition does not implement or prove it. The fake coordinator records request fingerprints and dispatch intent; it does not capture an expected policy revision, perform an atomic policy-epoch condition at start, retain an authoritative applied-policy revision, or bind authenticated applied-policy evidence to the specific attempt. Fake models cannot establish a provider/runtime guarantee.

Keep three facts separate:
1. **Request semantics:** which canonical request/policy content was accepted and fingerprinted.
2. **Required policy:** which authoritative immutable policy revision was approved for this attempt.
3. **Applied policy:** which revision the actual execution boundary atomically applied to the started attempt, with trusted provenance.

A fingerprint can identify canonical inputs; it cannot prove the boundary ran those inputs. A revision label without authenticated linkage to the actual start is also insufficient.

## Contract crosswalk

The full PBR/PF falsification definitions are in `ADAPTER_BOUNDARY_DECISION_GATE_20261029.md` (blob `083123e764a35f761d6d8a779272b07b5a0c8d45`).

| Requirement | Specified expectation | Current evidence / gap |
|---|---|---|
| PBR-01 | Selected boundary offers immutable per-attempt policy binding or documented atomic/conditional start | **NOT ESTABLISHED.** No boundary is selected; no primitive/provider contract is implemented. |
| PBR-02 | Missing, stale, pending, unknown or mismatched revision rejects before start; dispatch count = 0 | **NOT IMPLEMENTED/TESTED.** No policy input or pre-start revision gate appears in fake coordinator/outbox. |
| PBR-03 | R1 captured, authoritative policy changes to R2 before start; actual conditional start rejects with zero starts | **NOT IMPLEMENTED/TESTED.** COORD-06 describes a future fake branch; no policy-aware dispatch composition or boundary race test exists. |
| PBR-04 | Revision/ETag changes despite equivalent content, including supported ABA changes | **NOT IMPLEMENTED/TESTED.** Dispatch models have no policy revision token/history. |
| PBR-05 | Missing/mismatched expected/applied revision; no PASS/release, reconcile/quarantine if start may have happened | **NOT IMPLEMENTED/TESTED.** No attempt-bound applied-policy evidence is represented in dispatch records/projection. |
| PBR-06 | Concurrent starts racing policy update each bind one allowed immutable revision or are rejected | **NOT IMPLEMENTED/TESTED.** In-memory lease/fence tests do not test policy-update concurrency or a real conditional-start primitive. |
| PBR-07 | Lost acknowledgement reconciles original attempt and applied policy; UNKNOWN neither redispatches nor proves application | **PARTIAL, NON-POLICY MODEL ONLY.** Ambiguous-dispatch logic holds UNKNOWN and matches request/attempt/provider fields, but cannot look up/validate applied policy. |
| PF-01 | Recursively validate policy JSON values/string keys; reject coercion collisions, unsupported values and non-finite numbers | **NOT IMPLEMENTED/TESTED** in inspected request/fingerprint/dispatch suites. |
| PF-02 | Versioned canonical policy fingerprint stable for equivalent maps and different for semantic changes | **NOT IMPLEMENTED/TESTED.** Existing request-fingerprint matching consumes a supplied string; it does not canonicalize effective policy. |
| PF-03 | Tenant/idempotency reuse with changed policy content, required revision, runtime/source/input semantics or schema version conflicts before second dispatch | **NOT IMPLEMENTED/TESTED.** Fake reservation compares supplied fingerprint/bytes, with no policy schema/revision fields or tenant scope. |
| PF-04 | Policy changes after fingerprinting but before start; real boundary atomically binds or rejects | **NOT IMPLEMENTED/TESTED.** No policy-aware check/start boundary exists. |
| PF-05 | Missing/mismatched applied revision remains UNKNOWN/BLOCKED; no PASS/release; never reconstruct from fingerprint | **NOT IMPLEMENTED/TESTED.** No applied-revision field or authenticated evidence reference exists in the model. |

## Source-pinned implementation trace

Pins were fetched from active branch HEAD `b2ee513e00613ff1f487360eb2c5215cbe53ecdc`.

- `scripts/fake_outbox.py` — `bc31c2c241ce898374cbb145963e9fd12150c194`. `Reservation` has effect/attempt IDs, request fingerprint/bytes, sequence and creation time; no tenant, expected/applied policy revision or policy evidence reference. `reserve()` accepts a caller-supplied fingerprint and boolean `new_attempt_authorized` (model input, not authenticated authorization). `claim()`/`mark_dispatching()` enforce in-memory lease/fence/state rules, not policy checks.
- `scripts/fake_coordinator.py` — `6d1b82b911a46963d571f1b78d5e64eaa816df72`. `reserve()` forwards fingerprint/bytes/time; `claim()` advances a journal fence; `mark_dispatching()` persists dispatch intent then appends a journal event. None receives or validates policy revision/evidence. Injected `AuthenticatedProducer` is model input, not cryptographic authentication.
- `scripts/dispatch_reconciliation.py` — `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d`. `DispatchContext`/`IdempotencyContract` compare effect/attempt, request fingerprint, endpoint, account, token, provider, API version and region. No expected/applied policy revision. Fail-closed UNKNOWN/replay behavior is useful but is not policy proof.
- `scripts/test_fake_coordinator.py` — `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`; `scripts/test_fake_outbox.py` — `a99bf56978931af92f8823b6301cdd1ca195cf00`; `scripts/test_dispatch_reconciliation.py` — `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9`. Source scan found no policy/revision/ETag/COORD-06 test. Existing cases test identity, leases/fences, ambiguous acknowledgement, provider lookup and request-fingerprint matching—not policy-at-dispatch.
- `AI_COLLAB/COORDINATOR_FAKE_ADAPTER_TEST_PLAN_20261029.md` — `214bb4aaffe002f95323be3dcab4c6cdd924f28c`. COORD-06 specifies R1→R2 rejection and zero dispatch as a future fake test, explicitly requiring an indivisible boundary primitive; test design only.
- `AI_COLLAB/OWNER_DECISION_REGISTER_20261029.md` — `e67b2659cf2d71ef77d8e4619c91143e71062470`. D-05 requires enforceable immutable per-attempt policy or atomic/conditional revision barrier; remains BLOCKED pending actual-boundary proof.
- `AI_COLLAB/P39_OWNER_DELEGATED_DECISIONS_20261111.md` — `a72a4351d97f3723f8aac0b1f66cd400532136cb`. OD-05 concerns a linearizable policy-epoch check at the **grant commit** boundary, not execution dispatch. OD-02 is a separate worker-claim authorization rule. Neither proves D-05.

## Evidence classification and exact gap

**VERIFIED (source inspection):** PBR/PF exist as specifications; COORD-06 is future test design; current fake composition lacks policy revision inputs and attempt-bound applied-policy evidence; reconciliation tests only caller-supplied request/provider context. The source files identify themselves as in-memory/fake models, not durable storage, dispatcher, provider adapter or security boundary.

**NOT ESTABLISHED:** authenticated authority for required revision; freshness/ABA semantics; atomicity between validation and actual start; trusted proof of applied revision; concurrent policy-update/start behavior; provider lookup of applied policy after lost acknowledgement.

**UNKNOWN / BLOCKED:** actual execution boundary, policy authority, provider/runtime API, conditional-start semantics, tenant/principal identity binding, and any cost/account required to test. No inference is permitted from OD decisions, a fingerprint, cached flag, two reads, fake ETag, in-memory lease/fence or program-reported value.

## Required evidence sequence after dependencies clear

1. Owner selects and explicitly authorizes a $0-compatible execution boundary and any necessary account/cost scope; record exact provider/runtime/API version and authoritative policy source. Until then no boundary test or workload.
2. Document whether the boundary offers immutable per-attempt policy configuration or atomic/conditional start. If neither is documented and enforceable, stop: D-05 remains BLOCKED; read-then-dispatch is not a substitute.
3. Define a bounded, versioned effective-policy schema/canonicalization contract before PF-01/02. Keep request fingerprint and applied-policy proof separate.
4. Add pure validation/fingerprint tests for PF-01/02, then coordinator model cases for PF-03/05 and PBR-02/05/07, binding expected/applied revision to attempt. Fake tests establish only coordinator branching.
5. At the selected boundary, test PBR-03/04/06 and PF-04 under real revision races/concurrency; assert exact zero starts for rejected cases. Capture authenticated evidence linking tenant/job/attempt, expected revision, applied revision, operation identity and acknowledgement/ambiguity.
6. Test PBR-07 after lost acknowledgement. If applied revision or operation identity is unavailable/ambiguous, preserve UNKNOWN/INCOMPLETE, do not redispatch, do not claim policy application, and do not release artifacts.
7. Keep D-05 blocked until source, test, race and integration evidence is pinned to exact revisions and actual boundary contract. No test count or model-only pass substitutes for this gate.

## Scope, gates and handoff

This audit does not settle D-01..D-04, D-05, D-06..D-08 or D-INT-01..05; change LOOP-01..14 or CASE-01..16; or authorize source/test edits, provider/runtime/store/host/transport selection, accounts, spending, workloads, Actions, deployment, PR changes or canonical acceptance. Issue #1 remains OPEN with seven unchecked criteria and zero comments. No tests, CI, provider calls, device actions or workloads ran for Unit 124.

**Next:** Unit 125 — WP-04 D-06 / DR-01..12 durable reservation and dispatch-recovery evidence/readiness audit only. WP-04 remains BLOCKED on owner identity semantics, selected store/provider and WP-03 policy barrier; do not implement or claim durability.
