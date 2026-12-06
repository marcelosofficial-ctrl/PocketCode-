# Issue #1 — owner response packet: interoperability decisions

**Date:** 2026-12-04  
**Status:** Owner review pending. D-INT-01..05 OPEN; no choice or authorization inferred.  
**Purpose:** Gather owner semantics for model tests only; no implementation, migration, live proof or spend authorized.

## How to answer

Choose an option or **UNKNOWN / defer**; dependencies stay BLOCKED. If none fits, state the rule; silence is not consent.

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

Answer three **independent gates**; none implies another.

**4A. Compatibility baseline/output target:** A — historical format-1 source revision and expected rendered-byte contract (source pins are not output bytes); B — active formatter revision, including whether its `Request manifest:` line is in scope; C — other exact revision/contract; UNKNOWN/defer leaves T8 blocked.

**4B. Format-version policy:** A — freeze owner-selected format-1 bytes; incompatible additions need a new version. B — preserve defined legacy format 1 and place incompatible evolution in a new version with migration/dual-version rules. C — other; UNKNOWN/defer preserves current behavior without approval. Active source adds `Request manifest:` under `Report format: 1`; this does not decide whether that label is correct.

**4C. Separate golden-byte capture permission:** YES, only after 4A/4B, naming formatter revision, fixtures, environment, output location and limits; NO or DEFER/UNKNOWN leaves bytes NOT CAPTURED. Baseline/version answers are not capture authorization. Permission covers only that bounded capture, not implementation, migration, host/device work, deployment, accounts or spend.

Separately define immutable receipt fields, UTF-8/newline/escaping, bounds, exact-byte digest/length, publication-key scope and whether receiver acknowledgement is in scope with exact-digest evidence. T7 remains blocked on payload/key semantics; T8 requires all three gates. Copy is not delivery or AI consumption.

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
- **Evidence/report — D-INT-04 + D-INT-05:** distinct decisions. D-INT-04 gates T7 and T8 golden assertions, not the recorded historical inventory; rendered bytes remain NOT CAPTURED; D-INT-05 gates only T9 producer-provenance extension. A report may state UNKNOWN provenance but cannot manufacture it.

## C. Source-verifiable facts — no owner choice needed

1. Manifest digest covers source bytes and ordered inputs; no schema version, runtime/entrypoint/policy identity or retained source.
2. Outbox accepts caller IDs/fingerprint/request bytes; it does not recompute or bind a manifest. Store-level new-attempt authorization is literal `True`; coordinator cannot forward it. Reconciliation preserves the attempt; receiver duplicate scope is EffectId + fingerprint, not AttemptId.
3. Receipt manifest binding is optional; coordinator cannot forward/compare it. Receipt revisions stay within one effect/attempt; projection has no global current-attempt policy.
4. Formatter emits format 1 from arbitrary mappings; no production caller joins it to publication. Publication records receipt/destination/caller outcome/time/key, not report bytes, format, digest/length, revision or receiver evidence. Copy success is caller-supplied. Digest tests assert valid lowercase hex, missing-key unknown and one malformed invalid/non-echo case only.
5. Artifact bytes are caller supplied with effect/attempt, not authenticated execution provenance. Journal producer identity is caller supplied; credential verification is absent. Existing integrity, membership, quarantine, release and event tests do not join authenticated producer identity to staged bytes.

Cite contrary source for factual corrections; these are not policy choices.

## D. What an answer authorizes — and what it does not

After answers, update contract/register and derive tests in dependency order. Choices do **not** authorize implementation/execution, migration, adapter/host/device work, stack selection, accounts, deployment or spend; seek separate approval.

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
