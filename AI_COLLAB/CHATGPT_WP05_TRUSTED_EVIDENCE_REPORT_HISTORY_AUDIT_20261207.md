# WP-05 trusted evidence and report-history source audit

Date: 2026-12-07  
Unit: 126  
Branch reviewed: `pocketcode-ai-workflow-director-research-2026-10-28`  
Review boundary: source and test inventory only; no implementation, tests, CI, provider, persistence, workload, device or deployment actions.

## Finding

The branch contains a nontrivial sequential in-memory evidence model: source-scoped event identity, coordinator-assigned observation sequence, immutable byte payloads, conflict quarantine, attempt-scoped journal cuts, immutable receipt values, predecessor-linked receipt revisions and append-only publication-attempt values. These are useful pure/fake-model properties. They do not prove authenticated producer ingress, tenant-scoped identity, durable append-only history, cross-process concurrency, crash-safe report publication or recoverability after process restart. WP-05 remains BLOCKED.

## Source-pinned implementation map

All pins below are the active branch blobs reviewed for this unit:

| Area | Source / test | Blob |
|---|---|---|
| Journal | `scripts/event_journal.py` | `e64d18be2821a595fa417c1d61a15e6d7674cb8b` |
| Journal tests | `scripts/test_event_journal.py` | `d30d95e2b9ea0e994f286903777f9bde17d07300` |
| Coordinator | `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |
| Coordinator tests | `scripts/test_fake_coordinator.py` | `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` |
| Receipt/report store | `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| Receipt tests | `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| Report formatter | `scripts/report_contract.py` | `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` |
| Report formatter tests | `scripts/test_report_contract.py` | `94769a987c4981e20f423b400e01b3eeae8dde78` |
| RH specification | `AI_COLLAB/REPORT_HISTORY_PERSISTENCE_FALSIFICATION_CHECKLIST_20261029.md` | `8d665bd5b650fe00dd8133a729b13cca7cb523eb` |
| Live-journal contract | `AI_COLLAB/RECEIPT_LIVE_JOURNAL_IMPLEMENTATION_CONTRACT_2026-11-16.md` | `a7024849f8ae157b1b871844e4c96e63e83a8c58` |
| Coordinator test plan | `AI_COLLAB/COORDINATOR_FAKE_ADAPTER_TEST_PLAN_20261029.md` | `214bb4aaffe002f95323be3dcab4c6cdd924f28c` |
| Decision register | `AI_COLLAB/OWNER_DECISION_REGISTER_20261029.md` | `e67b2659cf2d71ef77d8e4619c91143e71062470` |

## Evidence boundary by component

1. **Producer authentication and D-04.** `AuthenticatedProducer` is a frozen value object with issuer, subject, key ID, credential fingerprint, audience and allowed sources. `EventJournal._validate_producer` checks its fields/audience/source authorization, but the class is caller-constructible and the module docstring explicitly delegates verification to a trusted adapter. No signature, credential, session or key verification occurs here. Events/conflicts bind source, producer event ID, effect, attempt and fence, but the model has no tenant or job identity fields. D-04 remains OPEN: tenant/source scope, authoritative producer boundary, immutable identity fields and sequence-collision semantics must be owner-resolved before schema freeze.

2. **Journal and COORD-11/12.** The journal keeps events, conflicts, identity index, fences and sequence in process-local lists/dicts. Exact replay is keyed by `(source, event_id)`; payload bytes and occurrence time are compared; changed producer/scope/fence/payload is quarantined. Sequence is coordinator-assigned and monotonically incremented in this object. Bytes are immutable snapshots, and tests exercise changed payload, producer, occurrence time, fence, replay and high-water behavior. This supports parts of COORD-11/12 at the pure-model boundary. It does not implement the plan's tenant/job/source namespace or durable sequence collision control. Byte payloads also mean the model does not accept a mutable nested mapping at this ingress point; that is not proof that an external adapter safely canonicalizes and freezes caller-owned nested structures.

3. **COORD-04/05 and projection.** FakeCoordinator filters accepted events by the requested effect and attempt before projection, and reconstructs typed lifecycle/exit/failure evidence in sequence order. Receipt creation derives verdict and evidence references from accepted events and rejects caller labels that disagree with projection. This supports attempt separation and model-level conservative projection. The test plan's contradictory terminal-event assertion (preserve both, mark contradiction, INCOMPLETE, no release/redispatch) and mismatched-attempt/UNKNOWN lookup scenario are stronger end-to-end requirements than merely filtering events. The reducer/model tests do not supply authenticated tenant/job binding or prove those requirements at a real ingress/store boundary. Keep COORD-04/05 as required conformance cases, not production proof.

4. **Receipt revision and evidence cut.** ResultReceiptStore holds artifacts, receipts, revision indexes, fingerprints, publication attempts and release-grant state in process-local collections. `create_receipt` can derive journal high-waters and exact-attempt conflict references from a live EventJournal; detached snapshot arguments and caller-supplied watermarks are rejected. Canonical content is fingerprinted; same revision key/same content replays, changed content conflicts; a successor must extend the latest receipt for the same effect/attempt and retains its predecessor. Tests cover replay, changed revision content, linked successors, artifact/evidence binding and live-journal provenance. The journal snapshot is coherent only under the current synchronous single-owner model; there is no shared lock, database transaction or process coordination. Version assignment reads the in-memory history, increments, then mutates several collections sequentially. No atomic concurrent writer guarantee follows.

5. **Report bytes and publication.** `report_contract.py` is a bounded format-1 formatter over caller-supplied mappings; its own contract says it does not verify input trust. It is not a report-history store. PublicationAttempt records in ResultReceiptStore track attempts against an existing receipt, allowing failed copy/share retry without rerunning execution or mutating the receipt. Both attempts and receipt data are in memory. The model does not persist canonical rendered report bytes as a recoverable versioned object, nor atomically commit report content, evidence references, artifact manifest and publication state across stores. A successful formatter or in-memory publication record is not durable publication.

## COORD / RH coverage classification

| Requirement | Current source/test evidence | Missing proof |
|---|---|---|
| COORD-04 contradictory terminal events | Sequence-ordered accepted-event projection and typed evidence tests | Full contradiction matrix, authenticated ingress, durable preservation and release/dispatch barrier |
| COORD-05 foreign attempt cannot resolve active attempt | Exact effect/attempt filtering and receipt identity checks | Owner-defined tenant/job scope, trusted lookup/ingress, real coordinator boundary |
| COORD-11 replay/conflict/sequence | Source+event ID index, byte/payload/time/producer/fence comparison, quarantine and monotonic in-object sequence tests | D-04-approved identity scope; tenant/job/policy/schema binding; durable uniqueness and concurrent collision handling |
| COORD-12 immutable payload | Journal accepts nonempty bytes and copies bytes into event; mutation-resistant immutable event values | Trusted canonicalization/deep-freeze at actual producer boundary; durable immutable bytes |
| RH-01 restart/read | No persistent store or reopen API | Persistence integration after process/client restart |
| RH-02/RH-09 concurrent writers/version allocation | Sequential latest-version check and increment | Independent-process race, atomic sequence allocation/CAS, no lost updates |
| RH-03/RH-04 append idempotency/conflict | Revision-key fingerprint index in memory | Durable unique append identity and lost-ack retry after restart |
| RH-05/RH-06 later cleanup/contradiction | Linked receipt successor model; predecessor retained | Durable concurrent event/report projection and full contradiction matrix |
| RH-07/RH-08 partial write/lost acknowledgement | No crash-injection persistence boundary | Atomic commit visibility and same-operation recovery after lost response |
| RH-10 evidence scope | Effect/attempt checks and artifact binding | Tenant/job/source authentication and durable immutable evidence references |
| RH-11 projection version | Receipt contract version is stored | Explicit projection/rules schema version and historical recomputation policy |
| RH-12 report/artifact cross-store | Receipt includes staged artifact manifest entries | Atomic cross-store commit or reconciled publication preventing inconsistent PASS/release |
| RH-13 ambiguous commit | In-memory idempotent replay only | Durable lookup by original append operation ID while storage is unavailable/ambiguous |
| RH-14 auth/retention/deletion | ReleaseAuthorization snapshot checks exist in model | Trusted current auth, tenant-scoped history reads, approved retention/deletion and evidence dependency behavior |

The RH checklist remains the controlling persistence falsification packet; its 14 cases are SPECIFIED ONLY / NOT RUN. D-08 remains a proposed owner-reviewed rule set, not a selected store contract.

## Required closure sequence

1. Resolve D-04 tenant/job/attempt/source identity, producer authority, exact replay/conflict and sequence semantics. Do not freeze schema from the current source-only model.
2. Select and explicitly authorize a $0-compatible persistence boundary and exact transaction/uniqueness/isolation/CAS guarantees. No store is selected by this audit.
3. Define trusted producer verification outside the reducer: credential/signature/session validation, audience/source authorization, tenant/job/attempt binding, key rotation/revocation and provenance retention.
4. Add adapter-level COORD-04/05/11/12 tests at the selected boundary, including conflicting terminal order, foreign scope, replay identity collision and post-acceptance caller mutation.
5. Run RH-01..14 against the real selected store: restart/reopen, independent-process writers, atomic monotonic versions, idempotent append/lost ack, crash points, cross-store report/artifact consistency, restore, authorization and retention. Preserve exact commands, store/build, settings, environment, SHA and raw output.
6. Keep pure-model, fake-adapter, persistence, cross-store, provider and device evidence in separate lanes. A fake-only pass cannot close WP-05 or Issue #1.

## Status

WP-05 remains **BLOCKED** on D-04, authenticated producer boundary and selected store. D-08 remains OPEN/proposed. COORD-04/05/11/12 are not promoted to durable acceptance. RH-01..14 remain NOT RUN. No tests, CI, provider, storage, workload, device or deployment actions were performed. Issue #1 remains OPEN with seven unchecked criteria.
