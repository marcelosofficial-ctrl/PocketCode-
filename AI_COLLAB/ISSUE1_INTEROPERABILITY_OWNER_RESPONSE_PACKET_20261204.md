# Issue #1 — owner response packet: interoperability decisions

**Date:** 2026-12-04  
**Status:** Prepared for owner review. D-INT-01..05 remain OPEN; no choice or authorization is inferred.  
**Purpose:** Obtain owner semantics for the smallest safe model-test slice; no implementation, execution, migration, architecture selection, live proof or spend is authorized.

## How to answer

Choose an option or write **UNKNOWN / defer**; deferred answers leave dependent work BLOCKED. If none fits, state the rule. Silence is not consent.

## A. Decisions requiring owner judgment

### 1. D-INT-01 — What makes two requests semantically identical?

**Choose the manifest identity scope:**

- **A — Source/input only:** source bytes plus ordered named input bytes. Entrypoint, runtime and effective policy are excluded and must not be implied by the digest.
- **B — Execution context:** source/input plus entrypoint, selected runtime identity/version and effective resource/policy revision. Define unavailable-field representation and whether dispatch is allowed.
- **C — Other:** owner supplies exact semantic fields.

Also confirm canonical encoding/serialization version; input-order significance; logical-name normalization, case and duplicate policy; empty source/input policy; and legacy-version interpretation. These cannot be inferred from current hashing.

**Consequences:** A/B selects only field scope; T1 remains BLOCKED until all canonicalization, version and legacy rules above form a versioned byte contract. C needs a complete field list. Preserve old receipt fingerprints absent separate migration approval.

**Unblocks:** T1, then manifest identity portions of T2/T6 and changed-request comparisons in T3/T4.

### 2. D-INT-02 — Who authorizes a new attempt, and what is a correction?

**Choose logical lineage:**

- **A — Same command/effect:** explicit rerun/correction creates a new DispatchAttemptId under the same CommandId/EffectId and links correction to predecessor attempt.
- **B — New command/effect:** correction creates new CommandId and EffectId linked explicitly to prior command/effect.
- **C — Other:** owner defines cardinality and correction linkage.

For every option, confirm transport redelivery after lost acknowledgement reuses the reserved attempt and exact immutable request; an explicitly user-authorized new execution gets a distinct attempt even for identical bytes. Specify command-to-effect cardinality (including whether one command can contain multiple effects), who records authorization and allocates each identity, and what durable reservation source is authoritative. A provider task ID is not that authority.

**Consequences:** A preserves effect scope; B creates a new idempotency boundary; C needs a transition table. Reconciliation remains same-attempt, never an allocator; receipt predecessors stay same-effect/same-attempt.

**Unblocks:** only after all identity/authority sub-questions are answered: T2 reservation, T3 redelivery versus rerun, T4 correction lineage, then T6 receipt binding. Choosing A/B without those details leaves the affected tests BLOCKED.

### 3. D-INT-03 — When does a new attempt become current?

**Choose currentness rule:**

- **A — Authorization order:** new attempt becomes current when its reservation commits, regardless of completion order.
- **B — Explicit selection:** it becomes current only after a separate accepted selection/promotion event.
- **C — Other:** owner defines currentness, including concurrent attempts.

Also decide how failure, timeout, cancellation or incomplete evidence affect currentness; how prior attempts remain queryable; and what happens when ordering evidence is missing or contradictory.

**Consequences:** A is deterministic but makes a pending attempt current immediately. B preserves prior currentness until promotion but requires promotion authority/event. C needs transition examples. Completion time, producer timestamps and last callback must not silently choose currentness.

**Unblocks:** T5 and cross-attempt T9. Same-attempt stale-fence tests remain independent.

### 4. D-INT-04 — What exact report is published?

**Choose compatibility policy:**

- **A — Freeze format 1:** preserve exact current bytes/semantics; no new fields. Richer payload needs a separately versioned format.
- **B — Versioned evolution:** retain format 1 for legacy receipts and define a new version for receipt-bound bytes, digest/length and publication metadata.
- **C — Other:** owner defines compatibility and migration policy.

For the chosen format specify reportable immutable receipt fields, deterministic UTF-8/newline/escaping rules, bounds, whether digest/length cover exact rendered bytes, and publication-key scope (receipt revision, destination, format, payload). Separately choose recipient acknowledgement: **out of scope**, or **in scope with receiver evidence bound to exact report digest**.

**Consequences:** A must name the source revision and exact golden vectors that define the frozen format-1 byte contract; the current formatter accepts arbitrary mappings, so “freeze current bytes” is not a complete fixture by itself. A read-only source capture may document the current output, but is not test authorization or an owner-approved compatibility assertion. B requires a migration/dual-version plan before implementation. Clipboard request, host-reported success, selectable fallback and receiver acknowledgement are distinct; copy does not prove delivery or AI consumption.

**Unblocks:** T7 only after receipt projection, serialization, bounds and key scope are all specified. A read-only format-1 source baseline can be recorded independently; T8 golden assertions require an owner-approved compatibility target and remain blocked until then. Verdict precedence and CASE-04 remain unchanged absent separate approval.

### 5. D-INT-05 — What establishes artifact producer provenance?

**Choose trusted evidence boundary:**

- **A — Authenticated runner manifest:** trusted runner/coordinator authenticates a manifest binding ExecutionId, DispatchAttemptId, object version, length and digest.
- **B — Coordinator-observed stream:** coordinator binds bytes received over authenticated execution channel to execution/attempt and computes digest/length.
- **C — Other / defer:** specify trust anchor/evidence chain. Without a trusted source, provenance stays UNKNOWN and release cannot claim producer attribution.

Also decide who performs read-back verification, partial-write/quarantine/object-version behavior, and fresh authorization required at release.

**Consequences:** A requires authenticated runner identity and manifest integrity. B requires authenticated channel and coordinator measurement. Neither is proved by caller-supplied digest/model association. C/defer blocks provenance tests and host acceptance. Preserve existing integrity, membership, quarantine and release tests.

**Unblocks:** only a narrow T9 provenance extension after the trust boundary, measurement/read-back responsibility, partial-write/object-version behavior and release authorization are defined. Real producer-origin and durable release proof remain adapter/host evidence.

## B. Decisions that can be grouped

- **Identity before execution — D-01 + D-02:** manifest defines the request reserved; attempt authority defines who reserves and when a new execution is allowed. T2 needs both.
- **History and correction — D-02 + D-03:** answer together for coherent lineage/currentness. A new attempt does not automatically become current unless selected.
- **Evidence and presentation — D-04 + D-05:** may be considered together, but report identity is not artifact provenance. A report can describe UNKNOWN provenance; it cannot manufacture it.

## C. Source-verifiable facts — no owner choice needed

Current-source descriptions, not future rules:

1. RequestManifest hashes source bytes and ordered named inputs; it has no schema/canonicalization version, entrypoint, runtime or policy revision, and retains no source bytes.
2. FakeOutboxStore.reserve receives caller-supplied EffectId, AttemptId, fingerprint and request bytes. Exact tuple replay returns the original reservation; the fingerprint is not recomputed from bytes or bound to a manifest.
3. The store's new-attempt path requires a terminal predecessor and literal `True`; FakeCoordinator.reserve does not expose/forward that flag. The boolean is a model input, not authenticated user authorization.
4. decide_ambiguous_dispatch reconciles an existing attempt; safe transport retry preserves its identity and does not allocate or authorize a new attempt.
5. FakeOutboxStore.consume accepts EffectId, fingerprint and provider reference, with no AttemptId. Its receiver receipt is keyed by EffectId: same fingerprint is duplicate; changed fingerprint conflicts.
6. Receipt `request_manifest_sha256` is optional; omission preserves legacy fingerprints. FakeCoordinator.create_result_receipt does not accept or forward this field, and no reservation-to-receipt digest comparison occurs.
7. Receipt revisions are append-only in-memory; predecessors must belong to the same effect and attempt. Projection helpers reject stale/mismatched expected attempts/fences; no global cross-attempt current pointer/promotion rule exists.
8. format_report emits format 1 from a caller mapping. publish_report records caller-supplied outcome/time; exact rendered bytes and receiver acknowledgement are not bound.
9. Artifact model tests cover digest/length, object version, receipt membership, attempt association, quarantine and release constraints. Caller metadata/digest does not authenticate the producer process.
10. Models are in-memory; they do not prove durable atomic reservation, authenticated host identity, provider behavior or external containment.

Correct factual statements by pointing to contrary source/evidence; they are not product-policy choices.

## D. What an answer authorizes — and what it does not

After answers, update the conceptual contract/register and refine tests in dependency order. Choices do **not** authorize code/test edits or execution, schema freeze, migration, adapter/host/device work, stack selection, accounts, deployment or spend; seek separate approval.

Until then preserve behavior, BLOCKED/UNKNOWN tests, format 1, legacy receipt omission and open Issue #1. Model tests cannot prove producer authentication, durable storage, process termination, containment, clipboard behavior or receiver acknowledgement.

## E. Owner reply template

- D-INT-01: A / B / C / UNKNOWN; canonicalization:
- D-INT-02: A / B / C / UNKNOWN; authorization/identity authority:
- D-INT-03: A / B / C / UNKNOWN; failure/concurrency:
- D-INT-04: A / B / C / UNKNOWN; report rules; acknowledgement out of scope / in scope:
- D-INT-05: A / B / C / UNKNOWN; trusted source/read-back/release:
- Grouped clarifications:
- Separate authorization requested: none unless explicitly named.

**Disposition:** decision aid only; no choices or permission granted. A/B alone is insufficient while sub-questions remain unanswered; dependent T-cases stay BLOCKED. D-INT-01..05 and Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.
