# Issue #1 — owner response packet: interoperability decisions

**Date:** 2026-12-04  
**Status:** Prepared for owner review. D-INT-01..05 remain OPEN; no choice or authorization is inferred.  
**Purpose:** Obtain semantic decisions needed to unblock the smallest safe model-test slice. No architecture selection or implementation, test execution, migration, host/provider/runtime/storage/transport work, live proof or spend is authorized.

## How to answer

Choose an option for each decision or write **UNKNOWN / defer**. Deferred answers leave dependent work BLOCKED. If none fits, state the intended rule. Silence is not consent.

## A. Decisions requiring owner judgment

### 1. D-INT-01 — What makes two requests semantically identical?

**Choose the manifest identity scope:**

- **A — Source/input only:** source bytes plus ordered named input bytes. Entrypoint, runtime and effective policy are excluded and must not be implied by the digest.
- **B — Execution context:** source/input plus entrypoint, selected runtime identity/version and effective resource/policy revision. Define unavailable-field representation and whether dispatch is allowed.
- **C — Other:** owner supplies exact semantic fields.

Also confirm canonical encoding/serialization version; input-order significance; logical-name normalization, case and duplicate policy; empty source/input policy; and legacy-version interpretation. These cannot be inferred from current hashing.

**Consequences:** A authorizes source/input-only T1 vectors and explicit exclusion wording. B authorizes vectors for selected context and unavailable-field rules. C requires a field list first. Preserve old receipt fingerprints unless migration is separately approved.

**Unblocks:** T1, then manifest identity portions of T2/T6 and changed-request comparisons in T3/T4.

### 2. D-INT-02 — Who authorizes a new attempt, and what is a correction?

**Choose logical lineage:**

- **A — Same command/effect:** explicit rerun/correction creates a new DispatchAttemptId under the same CommandId/EffectId and links correction to predecessor attempt.
- **B — New command/effect:** correction creates new CommandId and EffectId linked explicitly to prior command/effect.
- **C — Other:** owner defines cardinality and correction linkage.

For every option, confirm transport redelivery after lost acknowledgement reuses the reserved attempt and exact immutable request; an explicitly user-authorized new execution gets a distinct attempt even for identical bytes. Identify who records authorization and allocates identities. A provider task ID is not that authority.

**Consequences:** A preserves effect scope; B creates a new effect/idempotency boundary; C needs a transition table. decide_ambiguous_dispatch remains a same-attempt reconciliation helper, never an allocator. Receipt predecessors remain same-effect/same-attempt only.

**Unblocks:** T2 reservation, T3 redelivery versus rerun, T4 correction lineage, then T6 receipt binding.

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

**Consequences:** A allows a read-only format-1 golden baseline, not publication changes. B requires a migration/dual-version plan before implementation. Clipboard request, host-reported success, selectable fallback and receiver acknowledgement are distinct; copy does not prove delivery or AI consumption.

**Unblocks:** T7 after payload/key rules; T8 compatibility baseline and format assertions. Verdict precedence and CASE-04 remain unchanged absent separate approval.

### 5. D-INT-05 — What establishes artifact producer provenance?

**Choose trusted evidence boundary:**

- **A — Authenticated runner manifest:** trusted runner/coordinator authenticates a manifest binding ExecutionId, DispatchAttemptId, object version, length and digest.
- **B — Coordinator-observed stream:** coordinator binds bytes received over authenticated execution channel to execution/attempt and computes digest/length.
- **C — Other / defer:** specify trust anchor/evidence chain. Without a trusted source, provenance stays UNKNOWN and release cannot claim producer attribution.

Also decide who performs read-back verification, partial-write/quarantine/object-version behavior, and fresh authorization required at release.

**Consequences:** A requires authenticated runner identity and manifest integrity. B requires authenticated channel and coordinator measurement. Neither is proved by caller-supplied digest/model association. C/defer blocks provenance tests and host acceptance. Preserve existing integrity, membership, quarantine and release tests.

**Unblocks:** only a narrow T9 provenance extension after the boundary is defined. Real producer-origin and durable release proof remain adapter/host evidence.

## B. Decisions that can be grouped

- **Identity before execution — D-01 + D-02:** manifest defines the request reserved; attempt authority defines who reserves and when a new execution is allowed. T2 needs both.
- **History and correction — D-02 + D-03:** answer together for coherent lineage/currentness. A new attempt does not automatically become current unless selected.
- **Evidence and presentation — D-04 + D-05:** may be considered together, but report identity is not artifact provenance. A report can describe UNKNOWN provenance; it cannot manufacture it.

## C. Source-verifiable facts — no owner choice needed

Current-source descriptions, not future rules:

1. RequestManifest hashes source bytes and ordered named inputs; it lacks schema/canonicalization version, entrypoint, runtime and policy revision, and does not retain source bytes.
2. Receipt manifest digest is optional; omission preserves legacy fingerprints.
3. decide_ambiguous_dispatch reconciles an existing attempt; it does not allocate a new authorized attempt.
4. Receipt revisions are append-only in-memory; predecessors must belong to the same effect and attempt.
5. Projection helpers reject stale/mismatched expected attempts/fences; no global cross-attempt current pointer/promotion rule exists.
6. format_report emits format 1 from a caller mapping. publish_report records caller-supplied outcome/time; exact rendered bytes and receiver acknowledgement are not bound.
7. Artifact model tests cover digest/length, object version, receipt membership, attempt association, quarantine and release constraints. Caller metadata/digest does not authenticate producer process.
8. Models are in-memory; they do not prove durable atomic reservation, authenticated host identity, provider behavior or external containment.

Correct factual statements by pointing to contrary source/evidence; they are not product-policy choices.

## D. What an answer authorizes — and what it does not

After answers, the next desk step is to update the conceptual contract/register with selected semantics and compatibility implications, then refine minimal tests in dependency order. A choice alone does **not** authorize code/test edits or execution, schema freeze, migration, adapter/host work, device probes, provider/runtime/storage/transport selection, accounts, deployment or spend. Seek separate approval.

Until then preserve current behavior, mark dependent tests BLOCKED/UNKNOWN, retain format 1 and legacy receipt omission, and keep Issue #1 OPEN. Model tests cannot establish producer authentication, durable storage, actual process termination, external containment, clipboard behavior or receiver acknowledgement.

## E. Owner reply template

- D-INT-01: A / B / C / UNKNOWN; canonicalization:
- D-INT-02: A / B / C / UNKNOWN; authorization/identity authority:
- D-INT-03: A / B / C / UNKNOWN; failure/concurrency:
- D-INT-04: A / B / C / UNKNOWN; report rules; acknowledgement out of scope / in scope:
- D-INT-05: A / B / C / UNKNOWN; trusted source/read-back/release:
- Grouped clarifications:
- Separate authorization requested: none unless explicitly named.

**Disposition:** decision aid only; no choices or permission granted. D-INT-01..05 and Issue #1 remain OPEN; C0 BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.
