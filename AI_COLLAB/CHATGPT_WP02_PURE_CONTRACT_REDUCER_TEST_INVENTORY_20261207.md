# WP-02 — Pure contract and reducer test inventory

**Date:** 2026-12-07  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed HEAD:** 208b673c3e982ca008ab2f910162b777c0ce1419  
**Disposition:** inventory only; no source/test edits, test execution, CI, provider/store/API/device action, workload, deployment, account or spend.

## Executive result

The branch already contains substantial pure-model and contract-helper tests. WP-02 should begin with traceability and gap classification, not duplicate test creation. Existing suites cover deterministic request digests, report verdict projection, typed execution observations, source-scoped event replay/quarantine, in-memory receipt revisions, and fake dispatch/release transitions.

This inventory does **not** close WP-01. D-01..D-04 remain OPEN. Expected verdict behavior affected by limit classification, provider uncertainty, required output completeness, and event identity/replay/sequence semantics must remain BLOCKED pending owner decisions. Tests can be catalogued and independently stable validation properties identified, but this audit does not authorize implementing or executing them.

## Source and test pins

All paths were fetched from the reviewed branch at HEAD `208b673c3e982ca008ab2f910162b777c0ce1419`. Blob IDs pin the exact reviewed contents:

| Area | Source blob | Test blob | Scope |
|---|---|---|---|
| Request manifest | `scripts/request_manifest.py` `134546e1927d8e3c356f29ccc7351f81a9872cc4` | `scripts/test_request_manifest.py` `e58becceed4445ae8ab973346a58f4829f7e8daa` | byte digests, deterministic manifest, ordered inputs, name validation |
| Manifest-to-receipt binding | `scripts/result_receipts.py` `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | `scripts/test_request_manifest_receipt.py` `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7` | optional digest binding and malformed digest rejection |
| Report projection/format | `scripts/report_contract.py` `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` | `scripts/test_report_contract.py` `94769a987c4981e20f423b400e01b3eeae8dde78` | verdict helper, bounded safe text, output/report formatting |
| Typed execution projection | `scripts/execution_projection.py` `f32237c8c5ee5d62b0416b3dd867515ce567c21b` | `scripts/test_execution_projection.py` `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1` | producer-labelled lifecycle/exit/failure observations |
| Event journal | `scripts/event_journal.py` `e64d18be2821a595fa417c1d61a15e6d7674cb8b` | `scripts/test_event_journal.py` `d30d95e2b9ea0e994f286903777f9bde17d07300` | source/event identity, duplicate/quarantine, fences, immutable bytes, high-waters |
| Result receipts/artifacts/release grants | `scripts/result_receipts.py` `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | `scripts/test_result_receipts.py` `5ddf77b52c3e8419c13e99210a327e0a87d3405e` | in-memory receipt versions, artifact manifest, caller-supplied authorization, transfer state |
| Dispatch reconciliation | `scripts/dispatch_reconciliation.py` `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d` | `scripts/test_dispatch_reconciliation.py` `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9` | pure decision helper for ambiguous provider acknowledgement |
| Fake coordinator/outbox | `scripts/fake_coordinator.py` `6d1b82b911a46963d571f1b78d5e64eaa816df72`; `scripts/fake_outbox.py` `bc31c2c241ce898374cbb145963e9fd12150c194` | `scripts/test_fake_coordinator.py` `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`; `scripts/test_fake_outbox.py` `a99bf56978931af92f8823b6301cdd1ca195cf00` | in-memory reservation, lease, recovery and projection |
| Release-grant conformance model | `scripts/release_grant_conformance.py` `8d41c2052570383eb9388a81fd8d16e38d43dc62` | `scripts/test_release_grant_conformance.py` `3764e975b2bee7a0d16e777f9f7fdbf9106015da` | model-only atomic grant transitions and event consumption |

## Inventory and evidence classification

### A. Candidate pure properties independent of D-01..D-04

These are suitable for precise test specifications without selecting an execution provider or persistence technology. Their current coverage is partial; “candidate” does not mean newly implemented or fully verified.

1. **Strict scalar validation.** Reject booleans where integer timestamps, sequence numbers, byte counts or exit codes are required; reject non-literal booleans for flags; reject blank/non-string identifiers and malformed digests. Existing tests cover several of these in event journal, execution projection, receipts and dispatch reconciliation. Gap: validation is distributed, with no cross-module matrix. Do not impose a new shared schema without approval.
2. **Deterministic digest construction.** Same source/input bytes produce the same manifest; changed source or input bytes change the corresponding digest; input ordering is currently significant; source bytes are not emitted in the public view. Existing manifest tests cover these. Gap: manifest construction has no explicit schema-version field/binding, and duplicate logical-name policy and canonical name normalization are not fully specified by current tests.
3. **Immutable value snapshots.** Frozen records, tuples and copied immutable bytes can prevent later caller mutation from changing an accepted in-memory observation. Event-journal tests cover byte-copy behavior and receipt tests cover immutable revisions/snapshots. Gap: frozen Python objects and a module-private seal do not authenticate a producer or make state durable.
4. **Bounded, non-forgeable report formatting.** Current tests cover control/newline escaping, bounded fields/output/report size, empty versus unavailable output, simulated-report disclosure, and exclusion of source text. Gap: formatter inputs remain caller-supplied metadata; formatting is not proof that fields are true. Truthiness-based flags and permissive mappings deserve review before any strict-input contract is proposed.
5. **Identity-independent helper edges.** Safe positive/nonnegative integer checks, malformed container rejection, exact byte lengths and digest syntax can be catalogued as pure helper properties. Any path/name rule must be specified precisely first; current manifest name checks are not equivalent to filesystem path canonicalization.

### B. Owner-decision-dependent assertions — BLOCKED

| Dependency | Assertions not to freeze yet | Why blocked |
|---|---|---|
| D-01 | verdict for enforced resource limits beyond the explicit CASE-04 timeout rule; runtime termination vs collector/display truncation | Other limit classes remain unresolved |
| D-02 | provider-failure projection without child terminal evidence; authority threshold for provider status | A typed provider observation in a pure test is not proof that a real provider observation is authoritative |
| D-03 | required stdout/stderr/diagnostics/files per CASE; when partial, empty or unavailable capture blocks acceptance | Required-output matrix is missing |
| D-04 | final replay-key tuple, source/tenant/job/attempt binding, equality fields, sequence collision/restore semantics, late contradiction policy | Proposed tuple is not frozen; producer values do not authenticate tenant/source and in-memory counters are not restore-safe |

Specific existing tests must not be mistaken for owner decisions: timeout plus wrapper/child code remaining INCOMPLETE is current model behavior; event replay and conflict tests encode a candidate source-scoped policy; collection projection tests encode separation from execution verdict. They demonstrate code behavior at the pinned revision only.

### C. Existing test suites by behavior

- **Verdict/report:** `test_report_contract.py` covers PASS only for succeeded plus integer zero; nonzero/program_failed -> FAIL; missing exit and nonterminal/timeout/cancel/reject/infrastructure states -> INCOMPLETE; bool exit rejected; simulation remains explicitly non-execution; output bounds and safe formatting. D-01/D-02-dependent extensions remain blocked.
- **Typed execution observations:** `test_execution_projection.py` covers direct-child versus wrapper evidence, embedded interpreter exit distinctions, signal handling, attempt mismatch, producer categories, contradictory terminal evidence, literal boolean confirmation and malformed fields. Trust/authentication is caller responsibility; D-01/D-02 extensions remain blocked.
- **Journal identity/replay:** `test_event_journal.py` covers source-scoped event IDs, exact duplicate, changed payload/occurrence/producer/fence quarantine, append-only conflict preservation, paired effect/attempt, current fencing, coordinator-assigned sequence, timestamps and immutable bytes. Tenant is not part of the journal's `(source, event_id)` identity key; authentication is adapter-supplied; sequence/high-water state is in-memory. D-04 blocks any claim that these tests settle production identity or durable replay.
- **Receipt and artifact model:** `test_result_receipts.py` covers artifact digest/size, partial/mismatched staging quarantine, receipt evidence and artifact binding, journal-derived watermarks, immutable successor revisions, attempt/effect linkage, caller-supplied authorization snapshots, current-attempt checks, release grants, progress bounds, digest completion and retry identity. This remains a single-process in-memory model; release authorization is supplied as a value, not verified against an external authority.
- **Dispatch/outbox fakes:** `test_dispatch_reconciliation.py`, `test_fake_outbox.py` and `test_fake_coordinator.py` cover fail-closed decision branches, identity mismatch, stale leases/fences, acknowledgement loss, repairable cross-model gaps and deterministic projections. They are not real provider idempotency, durable outbox, authenticated policy-at-dispatch, or crash/restart proof.
- **Release conformance fake:** `test_release_grant_conformance.py` covers tenant/principal-scoped model keys, authorization-before-replay, exact object/receipt binding, event ordering, atomic in-memory transitions and outbox consumer behavior. It is not a production store, API, transfer endpoint or cryptographic identity proof.

## Missing or incomplete inventory entries

1. Module-by-module scalar validation matrix, including bool-vs-int, exact types, blank strings, malformed nested containers, boundary values and no-mutation-on-rejection.
2. Explicit schema-version binding and compatibility vectors for request/fingerprint canonicalization.
3. Duplicate logical input names, normalization/case/Unicode policy, empty names, dot-segments and platform-independent path rules. Do not infer filesystem safety from rejecting slash/backslash alone.
4. D-03 required-output matrix mapped to CASE IDs, including empty/unavailable/partial/collector truncation/display truncation.
5. D-04 tenant/source/attempt identity and sequence-collision cases after owner semantics are approved; restart/restore tests require a real persistence boundary.
6. Exact expiry boundary matrix (`now < expires`, `now == expires`, `now > expires`), clock authority and revocation timing; existing expired/revoked denial tests do not establish a trusted clock.
7. Deep nested mutation and aliasing cases for every accepted payload/manifest/receipt value, distinct from authentication and durability.
8. Explicit distinction among pure helper unit tests, in-memory model tests, adapter contract tests, persistence integration, provider integration and device/HTTP acceptance.

## Recommended dependency order (inventory only)

1. Map current tests to exact helper/function and identify missing scalar/type boundary vectors.
2. Specify schema-version/canonicalization questions without deciding them.
3. Keep report/verdict/output expectations tagged D-01/D-02/D-03 BLOCKED.
4. Keep event identity/replay/sequence expectations tagged D-04 BLOCKED.
5. Separate in-memory immutability/idempotency from persistence, producer authentication and provider/HTTP evidence.
6. Only after owner semantics and implementation authorization, propose bounded test additions with exact source revision, fixture IDs and command. A future run must report command, environment, output, test totals and SHA; this inventory did not run tests.

## Evidence ledger

- **VERIFIED (source inspection):** paths and blob IDs above; behavior currently expressed in source/tests; Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments at audit time.
- **INFERRED:** candidate gaps from the absence of explicit schema-version, duplicate-name, tenant-key and exact-expiry-boundary assertions in inspected modules/tests.
- **UNKNOWN / BLOCKED:** owner choices D-01..D-04; producer authentication; tenant isolation; authoritative provider observations; persistence/restore guarantees; trusted clock; API/HTTP/device behavior.
- **NOT RUN:** every test command, CI workflow, provider/store integration, workload, device action and acceptance case for this unit.

**Disposition:** WP-02 inventory prepared. No tests or source changed. No owner decision, schema, implementation permission, runtime/provider/store/host choice, CI result or Issue #1 acceptance changed.
