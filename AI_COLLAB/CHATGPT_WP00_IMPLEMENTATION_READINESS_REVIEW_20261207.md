# WP-00 — ChatGPT implementation-readiness review

**Date:** 2026-12-07  
**Repository / branch:** marcelosofficial-ctrl/PocketCode- / pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed HEAD:** 600f2aed6ba3b5f74eab0d78ff7f7eb77fce79d5  
**Review type:** Source-grounded ChatGPT review pass; read-only. No code, tests, CI, provider, account, workload, device, deployment or spend action.  
**Reviewer boundary:** No Claude/Gemini responses were requested or received. This is not independent multi-review consensus and does not claim their review tasks were performed.

## Executive result

The design backlog has a sound evidence hierarchy: pure tests prove deterministic logic, fakes prove scripted coordination, and actual provider/store/API/device boundaries are required for real guarantees. The D-06/D-07/D-08 invariants are mutually compatible at the specification level; no direct contradiction was found in the original cross-decision audit. However, the active branch still contains only in-memory models and a static mobile simulation. Several important identity and trust boundaries remain intentionally external to those models. They must stay BLOCKED/UNKNOWN rather than be promoted by model coverage.

The October 29 review checklist's D-01..D-04 owner-open and D-05 blocked labels remain consistent with the owner decision register. The later OD-01..OD-13 decisions (2026-11-11) resolve policy defaults but explicitly do not authorize implementation or prove conformance. They are a distinct namespace from D-01..D-08 and D-INT-01..05. The December 4 interoperability register still marks D-INT-01..05 OPEN; T1–T7 remain blocked, T8 golden bytes remain uncaptured/blocked, and T9 provenance extension remains blocked. Do not merge these registers or infer owner choices.

## Findings

### F-01 — Tenant scope is not first-class across the reference models
**Severity:** Critical for multi-tenant claims; model-only gap.  
The fake outbox keys reservations by (effect_id, attempt_id), with its active-attempt index keyed by effect_id. EventJournal keys producer event identity by (source, event_id); tenant is not part of that namespace. ResultReceipt and ArtifactManifestEntry carry effect/attempt but no tenant. ReleaseAuthorization has tenant_id, but the synchronous release predicate has no resource-side tenant field against which to compare it. A same-source event-ID collision across tenants therefore cannot be treated as two independently scoped identities by this model.  
**Required:** keep tenant/principal authentication and tenant-scoped idempotency/event/artifact identity explicit in the eventual trusted boundary. Add cross-tenant same-key and same-event-ID isolation tests only after D-INT-01 identity semantics are approved. Do not retrofit an assumed schema now.

### F-02 — Applied-policy proof is absent from the fake dispatch composition
**Severity:** Critical; D-05 / OD-05 / OD-09 boundary.  
FakeCoordinator persists a request fingerprint and dispatch intent, but does not perform an atomic policy-epoch check or retain trusted evidence of the policy actually applied to the specific attempt. A policy revision inside a fingerprint would still not prove the dispatch used that revision. The proposed COORD-06 fake race test is useful but is not present as an actual policy/dispatch boundary in this composition.  
**Required:** after a separately selected and authorized boundary exists, prove zero dispatch on stale/missing policy and capture trusted attempt-bound applied-policy evidence. A read-then-dispatch check or fake ETag alone is insufficient.

### F-03 — Reconciliation authority is an adapter assertion, not authenticated evidence
**Severity:** Critical for safe retry; D-06.  
FakeCoordinator.reconcile passes exact_identity_match, authoritative and absence_final booleans into the fake store. The store docstring explicitly says caller trust is not verified. This is appropriate for a scripted model, but no model result proves provider lookup consistency, token scope/retention, or definitive non-acceptance.  
**Required:** provider-specific contract and integration evidence for same-token start, concurrent retries, lookup consistency and final absence. Until then, UNKNOWN means no automatic redispatch. Lease expiry is not evidence of non-acceptance.

### F-04 — Outbox and event-journal writes have repairable gaps, not a shared transaction
**Severity:** Critical for durability claims; D-06/D-08.  
FakeCoordinator commits reservation/claim/dispatch-intent/acknowledgement/reconciliation state to FakeOutboxStore and then appends a separate EventJournal event. Crash hooks and repair methods cover several store-committed/event-missing windows. They do not establish a transaction spanning both stores, durable replay after process loss, or safe recovery if the repair authority itself is unavailable.  
**Required:** selected persistence must either atomically commit state plus outbox, or define a durable reconciliation protocol with stable operation IDs, idempotent repair, fencing and crash injection at every boundary.

### F-05 — Time, sequence and fence high-waters are not authoritative or restore-safe
**Severity:** Critical before lease/retention guarantees.  
FakeCoordinator accepts caller-supplied now/at_ms values; EventJournal and FakeOutboxStore maintain in-memory sequence/fence counters. OD-06 requires adapter/coordinator-owned authoritative time; OD-07 requires globally unique identities and durable restore-safe high-waters.  
**Required:** specify trusted time source, monotonicity/clock rollback behavior, and restore/collision recovery before selecting storage. Test expiry boundaries, backup restore and counter rollback at the real adapter/store boundary.

### F-06 — Release checks are useful model predicates, not current authorization or tenant proof
**Severity:** Critical for artifact-release claims; D-07 / OD-02 / OD-05 / OD-08.  
ResultReceiptStore checks receipt revision, attempt, object version, quarantine, digest and byte length against in-memory content. Its own docstring says authorization values are caller-supplied and a production adapter must bind current policy, immutable object version and release reservation before bytes flow. The synchronous authorization record's tenant value is not bound to a tenant-bearing resource record. The separate grant model does not turn these inputs into authenticated authority.  
**Required:** actual principal/tenant authentication, current-policy check at the release linearization point, immutable object-version read, exact-byte verification and quarantine/revocation race tests. OD-01 excludes live streaming in MVP; do not invent streaming requirements, but do not claim transfer/client acknowledgement.

### F-07 — Report formatting and publication are not one evidence-bound operation
**Severity:** High; D-08 / D-INT-04 / OD-13.  
format_report accepts a caller-supplied mapping and returns text. ResultReceiptStore.publish_report records a caller-supplied success boolean, destination and timestamp; the audited call sites do not pass rendered report bytes or a destination-generated acknowledgement. Thus the model records an attempt/disposition, not verified recipient receipt of exact bytes.  
**Required:** keep report bytes, digest/length, publication attempt, transport result, client-observed bytes and authenticated client acknowledgement distinct. D-INT-04 must settle format/baseline/key/ack scope before golden bytes or a recipient-ack claim.

### F-08 — Retention and expiry are requirements without an approved operational schedule
**Severity:** High; D-06/D-08 / OD-06/OD-07.  
The D-06 checklist correctly requires reservation, provider-token, tombstone, evidence, report and artifact horizons to be coordinated. The December retention review still finds no configured retention policy or selected provider/store contract.  
**Required:** define each horizon and post-expiry behavior together; prove a reservation cannot expire while a provider may still accept the original operation, and dependent reports/artifacts do not outlive required evidence/authorization. No numeric retention value should be invented from this review.

### F-09 — Producer identity values do not authenticate a producer
**Severity:** Critical for trusted-evidence claims.  
EventJournal validates an AuthenticatedProducer value's fields, audience and authorized source, but its module explicitly does not verify keys, signatures, certificates, sessions or credentials. Execution projection likewise requires callers to authenticate, authorize, deduplicate and persist observations first.  
**Required:** an authenticated ingress boundary must establish principal, tenant, source, attempt, policy and replay scope before accepting evidence. Model identity values are not cryptographic proof.

## Crash / ambiguity windows that remain material

| Window | Safe treatment |
|---|---|
| Reservation committed, reservation event absent | Repair same reservation/event identity; do not create a new attempt. |
| Dispatch intent committed, process dies before/during/after provider call | Reconcile the same attempt/token; do not infer whether start occurred. |
| Provider accepted, acknowledgement not persisted | Exact-scope lookup or provider idempotent-start contract; otherwise UNKNOWN. |
| Receipt/report commit may have succeeded but acknowledgement was lost | Reconcile the same append/publication operation identity; never create a new identity merely because the response was lost. |
| Policy/revocation or object revision changes before release reservation | Re-evaluate atomically at the release boundary; stale authorization must not release bytes. |

## Minimum sequence that avoids premature schema freeze

1. Keep D-01..D-04 and D-INT-01..05 OPEN. Preserve CASE-04 as INCOMPLETE/timed_out. Do not freeze verdict, manifest, event identity, current-attempt or report-byte schemas.
2. Finish source-pinned pure tests only for already-settled validation/immutability properties; mark tests whose expected semantics depend on open decisions BLOCKED.
3. Use COORD-01..12 as a fake-coordinator test inventory, with ordered event logs, explicit tenant/job/attempt scope, zero dispatch on stale policy, one dispatch on ambiguous acknowledgement, and no redispatch on UNKNOWN. Do not describe fake tests as provider proof.
4. Before durability claims, select/authorize a store and prove tenant-scoped uniqueness, atomic reservation/outbox, journal/receipt append, monotonic versions, restart/restore, concurrent writers, lost-ack repair and retention.
5. Only after explicit provider/boundary approval, test token scope/retention, authoritative lookup/final absence, applied-policy binding, termination and resource/egress enforcement.
6. Only after a real artifact store/API exists, test exact immutable bytes, current authorization, tenant non-disclosure, quarantine, object replacement/TOCTOU and bounded completed release. Keep client receipt acknowledgement separate.
7. Device and canonical LOOP/CASE acceptance follow an actual PocketCode host and supported target build; the static preview is not execution proof.

## Evidence and disposition

- **VERIFIED (source inspection):** the cited model structures and method contracts at the blob pins below; the active decision registers and Issue #1 evidence summaries.
- **INFERRED:** the findings above are the minimum missing trust/durability boundaries for the proposed guarantees.
- **UNKNOWN / BLOCKED:** provider semantics, authenticated ingress, tenant isolation, applied policy, authoritative time, durable cross-store transactions, real artifact release, client acknowledgement and actual PocketCode execution host.
- **NOT RUN:** all tests, CI, provider/device/API/store integration and workloads in this review.

**Source pins:** FakeCoordinator 6d1b82b; FakeOutboxStore bc31c2c; EventJournal e64d18b; ResultReceiptStore fb35c47; execution_projection f32237c; report_contract a897c2b; coordinator tests bbfb846; journal tests d30d95e; receipt tests 5ddf77b. Decision/evidence cross-checks: owner register e67b265; OD-01..13 a72a435; D-INT register d22a3f0; D-INT-05 consistency audit fac3b28; report-publication call-site audit 173ed2f; retention/cost review 63bfa22 / fb9e79f.

**WP-00 status:** ChatGPT source-review pass recorded. No external reviewer responses or multi-review consensus are claimed. No owner decision, canonical LOOP/CASE ID, provider/store/runtime/host choice, implementation authorization or Issue #1 acceptance changed.
