# Issue #1 — retention, latency, failure behaviour and provider limits review

**Updated:** 2026-12-04  
**Status:** Source-only review of the current branch. No runtime, provider, storage engine or host selected. No live measurements, device actions, provider calls, workloads, tests or CI runs performed.

## Executive finding

Issue #1's combined criterion for latency, failure behaviour, retention and provider limits remains **NOT SATISFIED**. The repository contains useful model-level failure/reconciliation rules and detailed proposed browser-storage contracts, but it does not contain a production execution host, durable coordinator, configured retention policy, selected provider contract or measured target-build performance.

The most important distinction is that three different clocks and lifetimes exist: (1) PocketCode's own attempt/evidence retention, (2) browser-local project/artifact retention, and (3) an execution provider's task, lookup and idempotency retention. They must not be treated as interchangeable. A fourth lifetime—the user's exported copy—is outside the app's control.

## Exact source snapshot

All source claims below were checked against branch `pocketcode-ai-workflow-director-research-2026-10-28`, HEAD `7ee80321d1356b91af6f22bb2369bb735b47105e`.

| Source | Blob SHA | Relevance |
|---|---|---|
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | LOOP/CASE status semantics; timing and limits requirements |
| `AI_COLLAB/ISSUE1_ACCEPTANCE_GAP_AND_EVIDENCE_CROSSWALK_20261204.md` | `ad96a6b2d7f0ccbb3a9afb6e735059f2aca51188` | Current Issue #1 evidence and gap classification |
| `AI_COLLAB/BROWSER_ARTIFACT_STORAGE_RECOVERY_CONTRACT_20261112.md` | `7608c8115f0fe2005eb96e72f247fda7977a7818` | Artifact lifecycle, browser quota/eviction and recovery |
| `AI_COLLAB/PWA_LOCAL_STORAGE_AND_RECOVERY_CONTRACT_20261109.md` | `4a4fa01c9fd756490bb319ce6ca06f0750514f11` | IndexedDB durability, OPFS staging and background lifecycle |
| `AI_COLLAB/EXECUTION_EVIDENCE_AND_RECOVERY_CONTRACT_20261106.md` | `4b8dbc58e5059fea7d44a654cbf07a22b9b9ccfe` | Evidence classes, timeout semantics, dispatch and provider reconciliation |
| `RESEARCH/EXECUTION_PROVIDER_RESEARCH.md` | `e754aee41858e45e0fb907a7f46df442a757f317` | Historical provider capability/limit desk research |
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` | In-memory lifecycle, collection, cleanup and verdict projection |
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` | In-memory lease expiry and crash recovery |
| `scripts/dispatch_reconciliation.py` | `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d` | Exact-scope provider lookup and idempotency contract gate |
| `scripts/event_journal.py` | `e64d18be2821a595fa417c1d61a15e6d7674cb8b` | In-memory append-only observations and conflict sequence |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | In-memory receipt, authorization expiry and artifact integrity |

## Findings

### 1. Retention: no product retention policy or durable store is implemented

**VERIFIED — source:** `FakeOutboxStore`, `EventJournal` and `ResultReceiptStore` explicitly describe in-memory research/conformance models, not durable storage. The current event journal, outbox records, receipts and artifacts therefore demonstrate deterministic model semantics only; they do not survive process loss or establish a retention duration.

**DOCUMENTED — proposed browser contract:** browser storage is best-effort unless the browser grants persistent storage, and even a grant is not a backup. Quota estimates are advisory; quota changes, transaction abort, private mode, tab discard, OS termination and eviction must be treated as failure/recovery cases. The artifact contract deliberately separates locally stored, read-back integrity-verified, manifest-committed, exported, transport-emitted, client-observed and client-acknowledged states. It says not to invent a storage duration or silently delete the user's only recoverable copy.

**Important policy reconciliation:** the PWA contract records WebKit's first-party Home Screen web-app exemption from ITP's seven-day script-writable-storage cap. That exemption is not a promise of permanent storage: storage pressure, quota, manual clearing, device/profile/app removal and other failures remain. The broader browser-artifact note describes the seven-day rule under its applicable conditions; do not apply it indiscriminately to every installed Home Screen web app or every browser/version. The owner's exact target OS/browser and launch context remain UNKNOWN.

**UNKNOWN:** no owner-approved retention duration, deletion/export schedule, backup destination, target-device eviction result or production durable store is established. Provider task history and idempotency-key retention are separate and currently unselected/unverified.

### 2. Latency: no measured PocketCode timings

**VERIFIED — source:** the model records caller-supplied millisecond timestamps for reservations, leases, observations, receipts and publication. Those deterministic values are inputs to tests; they are not wall-clock measurements from a host or provider. The current receipt schema has a creation timestamp but the inspected model does not establish a trusted end-to-end run-duration measurement or a latency distribution.

**DOCUMENTED:** the PWA contract notes that IndexedDB `strict` durability may increase latency and battery use compared with `relaxed`; this is a browser API trade-off, not a PocketCode benchmark. The execution-provider research identifies cold-start latency, queueing, lifecycle and resource configuration as comparison dimensions but reports no current PocketCode measurements.

**UNKNOWN / NOT RUN:** no exact-build setup, queue, start, execution, output-collection, artifact-staging, receipt-commit, export or end-to-end timings; no p50/p95/p99; no cold/warm split; no foreground/background comparison; no target iOS/Android browser measurements. Do not quote a latency estimate from model timestamps or vendor marketing.

### 3. Failure behaviour: useful fail-closed models, no live enforcement proof

**VERIFIED — source:** the execution acceptance requires PASS only with trusted completion evidence and exit code 0; timeout, cancellation, rejection, infrastructure failure or ambiguous terminal evidence project to INCOMPLETE. A browser timeout or lost connection is not proof that a worker stopped.

The fake outbox makes a useful pre-/post-send distinction: an expired lease before dispatch intent may be reclaimed; expiry after persisted dispatch intent moves to reconciliation before any retry. `dispatch_reconciliation.py` only permits replay under an exact provider/API/endpoint/account/region/request-fingerprint/idempotency-token match, with documented active retention, same-request deduplication and changed-parameter rejection. A provider `not_found` result is insufficient unless it is authoritative and proves final absence. Otherwise the safe state is hold/unknown.

The fake coordinator records collection and cleanup independently from the verdict. Missing, duplicate, stale-fence or malformed observations remain unknown/incomplete or require reconciliation. This prevents a program PASS from silently proving output collection or cleanup.

**LIMITATION:** these are pure synchronous in-memory models. The reconciliation helper explicitly delegates provider-response authentication, exact API contract enforcement and persisted original-request loading to a real adapter. No provider adapter, durable outbox, host supervisor, browser worker or cleanup controller exists in the audited implementation. No real timeout, cancellation, crash, disconnect, retry or teardown was measured here.

### 4. Provider limits: provider-neutral contract exists; no provider is eligible or selected

**DOCUMENTED — historical research only:** the execution-provider research describes E2B, Modal, Daytona, Cloudflare Sandboxes/Workers, Judge0 CE and Piston, with material differences in plans, resource ceilings, egress, API generation, task lifecycle, deletion semantics and operator responsibilities. Its detailed provider checks are a dated documentation snapshot, not current price/limit verification. It explicitly leaves candidate identity, account tier, region, resource class, runtime/API version, retention and billing conditions to be rechecked.

The dispatch model correctly requires the provider idempotency contract to include provider and API version, endpoint/operation, authenticated account/tenant, region/zone, token, semantic payload fingerprint, active retention window, lookup consistency/authority and mismatch behaviour. These details are not generic properties of a vendor name and cannot be inferred from another endpoint or API generation.

**UNKNOWN:** current per-account rate limits, concurrency/queue quotas, maximum wall time, CPU/memory/disk/output caps, file count/size, egress defaults, idle/creation/termination billing, task lookup consistency, task-history retention, idempotency retention, regional availability, free-tier conditions and data retention for any exact eligible candidate. No vendor documentation is accepted as proof of effective limits in an actual account/build.

## Minimum evidence needed to close this criterion

1. Identify the exact already-available $0 candidate/build and execution locus under the separate owner gate. If none is eligible, keep the candidate comparison BLOCKED / NOT RUN.
2. Define separate retention records for PocketCode attempts/evidence/artifacts, browser-local storage, provider tasks/lookups/idempotency, and user-exported copies. Owner decides product retention/deletion policy; do not silently expire canonical evidence.
3. Capture monotonic, attempt-bound timestamps for queue, accepted, started, terminal, collection, artifact verification, receipt commit and export. Report raw samples and p50/p95 only after a defined repeat count; separate cold/warm, device/browser/build, network and provider region. No invented targets.
4. For every failure case, capture requested action, trusted observed lifecycle, child/worker termination evidence where available, collection state, cleanup state, retry/reconciliation result and artifact disposition. Keep timeout/cancel request separate from confirmed termination.
5. Pin provider documentation and actual account/API settings for all hard limits, rate/concurrency quotas, egress, billing, region, data retention and idempotency/lookup windows. Exercise only finite synthetic cases after explicit authorization; never infer from marketing or a different API generation.
6. Preserve an externally user-controlled export path and test read-back/integrity and recovery on the exact target devices. Browser persistence permission is not backup.

## Disposition and boundaries

- Issue #1 remains OPEN; its combined retention/latency/failure/provider-limit criterion is **NOT SATISFIED**.
- C0 remains BLOCKED / INCOMPLETE. This review does not authorize read-only device inspection, the saved-exception probe, S/M/P/R, a fixture run, provider calls, installation, account creation, upload, deployment or paid workload.
- No runtime, provider, host, storage engine, retention period, performance target or deletion policy selected.
- D-004 remains active; D-005/D-006 remain $0. Preserve the prior Pyodios artifact and no-rerun rule. Draft PRs #2/#3/#4 remain untouched.
- No tests, scripts, workflows or CI were run or changed. No production capability or acceptance PASS is claimed.

**Next:** continue only with the next approved Issue #1 desk-review unit or owner-provided exact evidence/authorization. Keep documented claims separate from measured host behaviour.
