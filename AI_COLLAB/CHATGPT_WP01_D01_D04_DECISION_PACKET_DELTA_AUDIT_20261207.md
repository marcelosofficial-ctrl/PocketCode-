# WP-01 — D-01..D-04 owner-decision packet delta audit

**Date:** 2026-12-07  
**Repository / branch:** marcelosofficial-ctrl/PocketCode- / pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed HEAD:** 2a6492c8a62a449f66619aa5cd9eb366bc217d35  
**Review type:** Source-grounded documentation audit only. No owner choice, schema freeze, code/test edit or execution, CI, provider/device action, account, workload, deployment or spend.

## Executive result

The 2026-10-29 D-01..D-04 packet remains a decision aid, not an approved decision record. The owner register still marks all four OPEN; D-02/D-03 working defaults are not approvals. The 2026-12-04 Issue #1 owner packet concerns proof target, proof claim, candidate availability and finite-action authorization. It is a separate scope packet, not a replacement for D-01..D-04.

No owner choice can be inferred. The audit identifies a D-01 wording hazard, a D-03 case/output matrix gap and a D-04 identity/trust dependency. D-02 is substantively aligned across sources. All four remain OPEN; dependent schema/test expectations remain blocked.

## Authority and freshness

- Canonical semantics: `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` on `main`, blob `c6714c27db52b2962fe8d1c7e6a16829d46a8338`.
- Current proposal/status register: `OWNER_DECISION_REGISTER_20261029.md`, blob `e67b2659cf2d71ef77d8e4619c91143e71062470`.
- Original compact packet: `OWNER_DECISION_PACKET_D01_D04_20261029.md`, blob `ac8b815443b43766ab473a5a1ac893a28797cfa1`.
- Separate Issue #1 owner packet: `ISSUE1_OWNER_DECISION_PACKET_20261204.md`, blob `6df30c912581283e7542ff73f9036cb4d1dfa97f`.
- Separate interoperability register: `ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md`, blob `d22a3f0bd879724f279df0d76f914ca617229a21`; D-INT-01..05 are all OPEN.
- OD-01..13 were adopted 2026-11-11, but are policy decisions, not closure of D-01..D-04, implementation authorization or adapter proof.

## Decision-by-decision delta

### D-01 — confirmed execution limit verdict

**Canonical anchor:** LOOP-03..05; CASE-04. PASS requires trusted completion and exit 0; FAIL requires non-zero exit or confirmed program/runtime failure; INCOMPLETE covers timeout, cancellation, rejection, infrastructure failure and missing/ambiguous terminal evidence. CASE-04 explicitly requires INCOMPLETE / timed_out when trusted execution control confirms timeout.

**Current working default:** the register makes CASE-04 explicit: confirmed deadline/timeout termination remains INCOMPLETE / timed_out, with limit cause/disposition recorded separately (candidate LIMIT_EXCEEDED). Collector-only truncation with independently confirmed exit zero and display-only truncation are distinct observations and do not themselves establish runtime failure.

**Delta / unresolved:** the packet summary's “limit-caused termination” phrasing can be misread as allowing timeout -> FAIL. Keep CASE-04 prominent. Whether a *non-timeout* enforced resource limit can constitute confirmed program/runtime failure, and what evidence distinguishes runtime termination from collector/display truncation, remains open. A different timeout mapping requires a deliberate canonical acceptance change.

**Counterexamples:** trusted timeout -> INCOMPLETE/timed_out; exit zero plus collector cap -> preserve exit zero and collection state; display truncation -> preserve execution verdict; ambiguous enforcement -> INCOMPLETE.

**Affected:** LOOP-03..05, LOOP-07; CASE-04, CASE-07, CASE-09, CASE-10, CASE-12.

### D-02 — provider failure without child exit evidence

**Canonical anchor:** LOOP-05; CASE-06, CASE-11, CASE-13. Infrastructure uncertainty cannot become success; browser disconnect is not completion; ambiguous retry does not justify duplicate execution.

**Current working default:** verdict INCOMPLETE; execution outcome UNKNOWN; no fabricated exit code. PROVIDER_ERROR only when the infrastructure cause is confirmed. Independently authoritative non-zero child exit remains FAIL even if cleanup is uncertain; cleanup stays separate.

**Delta / unresolved:** packet and register align. “Proposed default” and “working default selected for research consistency” are not approval. Which provider observations establish provider failure versus unknown execution remains adapter-specific and cannot be proven by a fake.

**Counterexamples:** provider fails before start; partial output then terminal evidence is lost; trusted non-zero exit with cleanup unknown; error text without proof whether child ran.

**Affected:** LOOP-03..05, LOOP-07; CASE-03, CASE-06, CASE-11, CASE-12, CASE-13.

### D-03 — output completeness required for PASS

**Canonical anchor:** LOOP-07 requests bounded diagnostics and truncation markers; LOOP-10 covers generated files; CASE-07 requires output limits/truncation/rejection to be explicit. Canonical PASS wording does not universally require every diagnostic stream or an output file.

**Current working default:** requirements are per acceptance case and output class. Explicitly required streams/artifacts must satisfy that case's collection/integrity rule; optional diagnostics are not universal PASS gates. Keep COMPLETE, PARTIAL, UNAVAILABLE, EMPTY, RUNTIME_LIMIT and DISPLAY_TRUNCATED distinct. Execution PASS is not artifact-release authorization.

**Delta / unresolved:** the rule is coherent but lacks a concrete per-case required-stream/artifact and partial-capture matrix. Without it, “only required streams gate” is not testable. OD-01's bounded post-staging policy and OD-02..08 release policies do not define the matrix. Specify which stdout/stderr/diagnostics/artifacts are required for relevant cases, partial/empty/unavailable behavior, and whether a gap affects execution verdict, case acceptance or release.

**Counterexamples:** exit zero with required stdout complete and optional stderr unavailable; same result when stderr is required; empty vs unavailable stream; artifact-free task; required artifact missing/corrupt; renderer truncation after complete capture.

**Affected:** LOOP-03, LOOP-06..08, LOOP-10..11; CASE-01/02/03/06/07/09/10/12/14.

### D-04 — event identity, replay, ordering and immutable observations

**Canonical anchor:** LOOP-07/09 require stable run/correction identity; CASE-13 covers ambiguous retry; CASE-16 requires out-of-order completions tied to the correct run. Canonical criteria do not define a complete provider-neutral event envelope, replay key or sequence authority.

**Current working default:** coordinator-owned canonical event ID; external/provider ID retained in a documented source namespace; candidate replay scope includes source namespace, tenant, job, attempt and source event ID; bind relevant policy revision before reduction; coordinator ordering, not provider timestamps; exact replay only when scoped identity and immutable observations match; changed identity/payload/sequence is conflict; accepted payloads are immutable snapshots.

**Delta / unresolved:** this is a semantic sketch, not a frozen tuple. WP-00 F-01 found tenant absent from several model identities/resources; F-09 found producer identity values are not cryptographic authentication. Adding `tenant_ref` cannot itself prove authenticated tenant binding or isolation. Distinguish coordinator canonical event ID from source replay identity; define sequence scope/authority, restore behavior, and treatment of same-sequence distinct IDs and late contradictory evidence. Durable replay across restart is a store boundary, not a pure reducer property.

**Counterexamples:** exact replay; same source ID with changed payload; same source ID across tenant/job/attempt; same sequence with distinct IDs; late contradictory terminal event; nested payload mutation; restart/restore; unauthenticated or wrong-scope producer.

**Affected:** LOOP-03..07; CASE-06, CASE-11..13, CASE-16.

## Dependencies and owner-ready response

- D-01 and D-03 precede verdict and case-specific collection expectation freeze.
- D-02 precedes provider-error projection freeze; provider trust remains a separate adapter proof.
- D-04 precedes event envelope/replay/reducer expectation freeze; exact schema depends on approved identity/authentication and persistence boundaries.
- D-05 remains independently BLOCKED; D-06/D-08 recovery/history and D-07 release remain boundary proposals.
- D-INT-01..05 are separate OPEN decisions: manifest identity, attempt/correction authority, currentness, report publication and artifact provenance are not silently resolved by D-04.

```text
D-01: APPROVE current CASE-04 timeout default / CHANGE (specify limit class + canonical change) / OPEN
D-02: APPROVE working projection / CHANGE (specify trusted provider facts + projection) / OPEN
D-03: APPROVE per-case rule / CHANGE (specify universal gate) / OPEN
      Required-output matrix: required streams/artifacts and partial-capture rule per relevant CASE.
D-04: APPROVE semantic default with tuple deferred / CHANGE (specify namespace, scope, immutable fields and sequence authority) / OPEN
Constraints/examples: optional
```

No blanket implementation, provider, store, runtime, account, device or spend authorization is requested. Unanswered items remain OPEN.

## Evidence disposition

- **VERIFIED (source/document inspection):** canonical wording; packet/register content and statuses; D-INT register status; Issue #1 OPEN with seven unchecked criteria and zero comments; WP-00 findings and stated proof boundaries.
- **INFERRED:** D-01 requires prominent CASE-04 qualification; D-03 needs a case/output matrix; D-04 requires authenticated tenant/source scope and authoritative sequence definition.
- **UNKNOWN / BLOCKED:** owner selections, provider authority, authenticated ingress, tenant isolation, durable event uniqueness/replay, exact output matrix.
- **NOT RUN:** tests, CI, provider/store/API/device integration and workloads.

**Disposition:** WP-01 audit recorded. D-01..D-04 remain OPEN. No owner choice, canonical LOOP/CASE text, schema, test expectation, implementation permission, runtime/provider/store/host choice or Issue #1 acceptance changed.
