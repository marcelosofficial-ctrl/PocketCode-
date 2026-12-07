# WP-06 artifact publication and release source audit

Date: 2026-12-07  
Unit: 127  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: D-03/D-07, AR-01..14, release-grant and artifact-source/test boundary. Source review only; no code edits, test execution, CI, storage/API/HTTP, host, provider, workload, device or deployment action.

## Finding

PocketCode has meaningful **in-memory** artifact and release models. They calculate byte length/SHA-256, quarantine partial or mismatched inputs, bind artifact manifest entries to an effect/attempt receipt, reject stale/superseded receipt releases, check caller-supplied authorization fields and model bounded grant progress/completion. A separate release-grant reference model adds receipt-head CAS, principal/tenant idempotency, staged grant/event/outbox visibility, and worker fencing.

None of this demonstrates a trusted tenant-owned artifact, authenticated current authorization, durable immutable object/read-back, atomic receipt-head/store transaction, safe HTTP streaming, revocation enforcement during transfer, or client receipt. WP-06 remains **BLOCKED for real release claims**. D-03 and D-07 remain OPEN; D-INT-05 producer-to-bytes provenance remains OPEN.

## Source-pinned map

| Surface | Source/test | Active branch blob |
|---|---|---|
| Artifact, receipt and release model | `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| Artifact/release tests | `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| Receipt-head/grant reference model | `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` |
| Grant conformance tests | `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` |
| AR-01..14 specification | `AI_COLLAB/ARTIFACT_RELEASE_FALSIFICATION_CHECKLIST_20261029.md` | `959bd3add1ed872bfe688464fec48733a5dd6dc4` |
| Grant transaction/crash contract | `AI_COLLAB/RELEASE_GRANT_CONCURRENCY_AND_CRASH_CONTRACT_20261107.md` | `2eed845309fafe2fcb88795a0298ca6111ee5179` |
| Prior provenance/release audit | `AI_COLLAB/ISSUE1_DINT05_ARTIFACT_PROVENANCE_RELEASE_AUDIT_20261204.md` | `96ed9e61ab14fb230ee7a17507b01ef4e02a3501` |
| Event-to-artifact provenance audit | `AI_COLLAB/ISSUE1_DINT05_EVENT_TO_ARTIFACT_PROVENANCE_AUDIT_20261205.md` | `a6b906c7dc494ec4e9cbac341ab1968974d8b260` |
| D-INT-04 publication source audit | `AI_COLLAB/ISSUE1_DINT04_PUBLICATION_RECEIPT_SOURCE_AUDIT_20261204.md` | `892e925c6caa1b652db3dc565ee364308b615aad` |
| Owner decision register | `AI_COLLAB/OWNER_DECISION_REGISTER_20261029.md` | `e67b2659cf2d71ef77d8e4619c91143e71062470` |

## Verified model behavior

1. `stage_artifact` accepts typed immutable bytes, safe-basename logical names, nonempty identity/media-type fields and a literal write-complete flag. It computes SHA-256/length itself; partial writes and reported-digest mismatch are quarantined. Artifact IDs are immutable in this store; the model labels the object version `{artifact_id}:v1`.
2. `create_receipt` resolves staged artifacts and binds manifest entries (effect, attempt, object version, length, digest, integrity and quarantine) into the immutable receipt fingerprint. It rejects unknown IDs and effect/attempt mismatch. Successor receipts must extend the latest receipt for that exact effect/attempt.
3. `release_artifact` checks receipt identity and current-head status, exact manifest membership/object version, operation scope, authorization booleans, revocation/expiry fields, quarantine/integrity and a fresh digest/length calculation over the stored in-memory bytes. Historical receipts cannot authorize a new release after a successor. The synchronous method returns a byte copy only after these predicates pass.
4. `reserve_release` returns no artifact bytes; it records grant identity and exact receipt/effect/attempt/artifact/object-version and principal/tenant/scope/auth provenance. Tests cover same-intent replay, changed-intent conflict, receipt successor behavior and bounded monotonic progress/completion/cancellation.
5. The separate `ReleaseGrantContractModel` checks supplied authorization before idempotency lookup, binds it to principal/tenant and exact receipt revision/artifact/object version/operation, models receipt-head compare-and-swap, and makes staged grant/event/outbox visible at one model commit point. It also models stale-worker fencing and ordered event consumption. These are deterministic reference-model transitions, not database concurrency or crash/restart evidence.

## AR-01..AR-14 evidence classification

| Cases | Current source/test evidence | Missing boundary proof |
|---|---|---|
| AR-01, AR-13 authorization/revocation | Caller-supplied allow/revoked/expiry fields checked on synchronous release; tests cover recheck and revoked/expired denial | Authenticated principal and trusted policy decision; authorization/receipt-head serialization; revocation during active transfer and transport enforcement |
| AR-02, AR-11 tenant scope/non-disclosure | Grant idempotency lookup is namespaced by principal/tenant in both model paths | Artifact/manifest/receipt ownership has no tenant field in `ArtifactInput`/`ArtifactManifestEntry`; first release predicate does not compare authorization tenant/principal to trusted artifact ownership; no authenticated API/non-disclosure proof |
| AR-03, AR-05, AR-06 integrity/manifest/quarantine | Input digest/length, quarantine, receipt membership and latest-revision gate are checked | Trusted manifest publisher, independent persisted-object read-back, durable lifecycle/deletion/expiry/required-gate state |
| AR-04, AR-12 path/name | Logical name is restricted to a safe ASCII basename; no caller path is opened by the dictionary model | Filesystem/object-store handle safety, symlink/reparse/path-swap and target-platform validation; no storage path proof |
| AR-07, AR-08 limits/type/active content | Nonempty media type and bounded-name syntax are checked | No configured max object size/count, media-type allowlist, content sniffing, archive policy or active-content/HTTP header enforcement |
| AR-09, AR-10 streaming/ranges | Full in-memory bytes are hashed before synchronous return; grant model bounds reported progress by object length | No streaming mutation race, range/retry/parallel aggregate cap, response interruption or delivered-byte verification |
| AR-14 concurrent release/state race | Sequential latest-receipt and immutable-ID behavior; separate model's sequential head CAS | Independent concurrent release/quarantine/delete/replace races and shared durable serialization point |

AR-02 is especially important: principal/tenant namespacing of a **grant request key** does not establish tenant ownership of the artifact being released. The artifact and receipt data structures in this model carry effect/attempt, not a trusted tenant/job owner binding. Do not infer tenant isolation from the grant index.

## Cross-model and publication gaps

- `ResultReceiptStore.reserve_release` checks authorization field types, then looks up an existing idempotency key and returns the prior grant before re-running `release_artifact`. The separate `ReleaseGrantContractModel.reserve` checks `auth_allowed` and exact principal/tenant before replay lookup. This parity difference is documented by the prior provenance audit. The contract says replay is not permission to resume bytes; current-policy transfer-resume/revocation behavior remains an owner decision. Do not choose one model's semantics unilaterally.
- Grant progress and completion use caller-supplied byte counts and observed digest compared with the in-memory object. They do not observe an HTTP/socket sink, independently read the receiver, or establish client receipt. A completed model grant is not proof that the phone received or retained bytes.
- The grant contract's transaction, outbox, leases/fences, tombstones and crash matrix are specified. The reference model uses process-local dictionaries and sequential calls; fail-at hooks simulate staged rollback but do not kill/restart a process or test two independent connections.
- D-INT-05 remains the missing execution/producer-to-artifact-byte provenance decision. A receipt containing both event references and artifact metadata is association, not proof that the authenticated producer generated those bytes.
- The report-publication model records a caller boolean/outcome and timestamp, not immutable rendered report bytes or receiver acknowledgement. D-INT-04 remains open; no atomic cross-store report/artifact publication path exists.

## Required closure sequence

1. Resolve D-03 case-specific required output rules and D-07 release semantics; keep artifact-free successful tasks valid where no output is required.
2. Resolve D-INT-05 trusted producer-to-byte provenance and tenant/job ownership before freezing artifact schema.
3. Select and explicitly authorize a $0-compatible store/API topology; define immutable object version/read-back, size/count/type policy, path/object handle semantics and current authorization authority. No candidate is selected here.
4. At the selected boundary, prove atomic receipt-head/grant reservation, tenant/principal non-disclosure, independent object read-back, digest/size binding, quarantine/deletion races, revocation semantics, stream/range/retry bounds, safe HTTP disposition and stale-worker transport fencing.
5. Execute AR-01..14 and RACE/CRASH/FENCE/ARTIFACT/POLICY/RECOVERY/INTEGRITY schedules with independent processes/connections, deterministic barriers and crash/restart. Capture exact build/configuration, SHA, raw output and byte-level results. Add target-device evidence separately.
6. Keep pure model, fake adapter, durable store, authenticated API/HTTP, transport/client acknowledgement and device acceptance as distinct evidence lanes. No fake-only pass closes WP-06 or Issue #1.

## Status and non-actions

WP-06 remains **BLOCKED** for real release claims. D-03/D-07 and D-INT-05 remain OPEN. AR-01..14 are specified; only the listed pure/in-memory predicates have source/test coverage. Durable store, authenticated API, HTTP/stream, concurrency, crash/restart, transport and device proof are NOT RUN. No source/test/issue/PR change, test, CI, host, storage, provider, workload, device or deployment action occurred. Issue #1 remains OPEN with seven unchecked criteria.
