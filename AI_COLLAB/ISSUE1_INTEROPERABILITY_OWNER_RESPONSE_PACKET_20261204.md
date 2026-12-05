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

**Unblocks:** T5 and cross-attempt T9 currentness only. T4/T6 remain D-INT-02/T2 dependencies; same-attempt stale-fence tests remain independent.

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

Also decide read-back, partial-write/quarantine/version behavior and release freshness; in-memory grant models differ on replay authorization and neither proves live policy authentication.

**Consequences:** A requires authenticated runner manifest; B authenticated channel and coordinator-measured bytes. Caller digests/model association prove neither; C/defer blocks provenance tests and host acceptance. Preserve existing integrity, membership, quarantine and release tests.

**Unblocks:** only T9 producer-provenance extension after trust boundary, measurement/read-back responsibility, partial-write/object-version behavior and release authorization are defined. Cross-attempt T9 currentness is separately gated by D-INT-03; real producer-origin and durable release proof remain adapter/host evidence.

## B. Decisions that can be grouped

- **Identity/reservation — D-INT-01 + D-INT-02:** T2 needs both; T6 additionally requires T2 reservation.
- **Attempt history/currentness — D-INT-02 + D-INT-03:** D-INT-02 governs T2/T3/T4 authority and correction; D-INT-03 governs T5 and cross-attempt T9 currentness. T4/T6 do not depend on D-INT-03; T6 requires D-INT-01/02 plus T2.
- **Evidence/report — D-INT-04 + D-INT-05:** distinct decisions. D-INT-04 gates T7 and T8 golden assertions, not T8's read-only baseline; D-INT-05 gates only T9 producer-provenance extension. A report may state UNKNOWN provenance but cannot manufacture it.

## C. Source-verifiable facts — no owner choice needed

Current-source descriptions, not future rules:

1. RequestManifest hashes source bytes and ordered named inputs; it has no schema/canonicalization version, entrypoint, runtime or policy revision, and retains no source bytes.
2. FakeOutboxStore.reserve receives caller-supplied EffectId, AttemptId, fingerprint and request bytes; exact tuple replay returns the original reservation. Fingerprint is not recomputed from bytes or bound to a manifest.
3. `FakeOutboxStore.reserve` requires a terminal predecessor and literal `True` for a new attempt (`test_effect_id_new_attempt_requires_terminal_and_explicit_authorization`). `FakeCoordinator.reserve` cannot accept/forward it; coordinator tests cover initial reserve/replay/repair only. The boolean is not authenticated user authorization.
4. `decide_ambiguous_dispatch` reconciles an existing attempt; transport retry preserves that attempt. Same-attempt retry coverage is not an explicit rerun/new-attempt test.
5. `FakeOutboxStore.consume` accepts EffectId, fingerprint and provider reference, not AttemptId. `test_duplicate_delivery_is_deduplicated` and `test_same_effect_with_changed_fingerprint_is_conflict` cover same-EffectId duplicate/conflict behavior.
6. Receipt `request_manifest_sha256` is optional; `test_omitted_digest_keeps_the_old_receipt_shape`, `test_manifest_digest_is_bound_and_source_text_is_absent`, `test_changed_source_changes_the_receipt` and `test_bad_digest_is_rejected` cover direct-store behavior. `FakeCoordinator.create_result_receipt` cannot forward it; no reservation-to-receipt comparison exists.
7. Receipt predecessor/fork tests (`test_revision_predecessor_must_match_effect_and_attempt`, `test_receipt_versions_must_extend_latest_without_forking`) enforce same-effect/same-attempt revision chains, not cross-attempt correction parentage. Projection helpers reject stale attempts/fences; no global currentness rule exists.
8. `format_report` emits format 1 from a caller mapping. `publish_report` records caller-supplied outcome/time; exact bytes and receiver acknowledgement are not bound.
9. `ArtifactInput` has bytes + EffectId/AttemptId but no ExecutionId/producer; `stage_artifact` hashes those supplied bytes. `EventJournal` separately accepts adapter-asserted `AuthenticatedProducer`; receipt journal snapshots carry only watermarks/conflict sequences. No source/test binds that producer to artifact bytes.
10. `_validate_producer` checks dataclass fields/audience/source, not credentials; `credential_fingerprint` is not persisted in `JournalEvent`. Models are in-memory; real host authentication, process binding and durable read-back remain unproved.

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
