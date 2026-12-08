# G2 — ReleaseGrantContractModel.record_progress() lease-token guard audit

Date: 2026-12-08  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `19467235d292a287ad34b2c8144b42024784c4af`  
Status: DONE — exact-head source/test inventory only.

## Scope and exact pins

Unit 172 inspects the public `ReleaseGrantContractModel.record_progress()` helper for malformed worker-lease input handling. This is distinct from Unit 169's `FakeOutboxStore.acknowledge()` lease/time inconsistency and Unit 168's `advance_receipt_head()` validation matrix.

| File | Blob SHA |
|---|---|
| `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` |
| `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` |

Both files were fetched from the active branch at the audited HEAD.

## Current source behavior

`record_progress(lease, now, progress_bytes)` currently:

1. Rejects bool, non-integer or negative `now` with `ValueError("now must be a non-negative integer")`.
2. Immediately reads `lease.grant_id` and uses it in `self.leases.get(...)`; there is no preceding `isinstance(lease, WorkerLease)` or lease-field validation.
3. Compares the stored lease's fence and owner with the supplied token and checks expiry; absent/mismatched/expired current lease raises `StaleFence("worker lease expired or fencing token is stale")`.
4. Locates the grant, validates progress as a non-bool integer bounded by the current progress and immutable artifact length, and treats an exact repeat as a semantic no-op.
5. For an advancing value, stages the next aggregate/event/outbox state and commits those three in-memory maps together.

With a valid nonnegative observation time, `None` or an unrelated object fails at the first attribute access with an incidental `AttributeError`. A `WorkerLease` instance can also carry malformed runtime values despite its annotations: an unhashable `grant_id` reaches dictionary lookup and can raise `TypeError`. These outcomes are directly derivable from source; no reproduction was run.

## Existing focused coverage

The test suite covers:
- owner validation and worker lease acquisition;
- expired worker rejection before mutation;
- old-fence rejection after a new worker takes over;
- monotonic/bounded progress;
- exact repeated progress as a semantic no-op with unchanged event/outbox maps;
- atomic aggregate, event and outbox transition behavior.

It does not call `record_progress()` with a non-`WorkerLease` token, nor with a `WorkerLease` whose identity/owner/fence/expiry fields have malformed runtime types. Valid expired and superseded leases are controls, not malformed-token coverage.

## Proposed delta — M172-01 (owner-gated)

Add a focused malformed-lease input test using a successfully reserved grant and current valid lease fixture:

- Snapshot `grants`, `events`, `outbox`, `leases` and `fences` before each rejected call.
- Exercise `None` and an unrelated object as non-`WorkerLease` values.
- Exercise a `WorkerLease` with an unhashable `grant_id`; optionally table-drive other malformed identity/fencing fields only after deciding the desired input contract.
- Require a deliberate fail-closed exception and assert every snapshot remains unchanged.
- Retain valid current-lease progress, expired-lease rejection and old-fence rejection as controls.

The natural consistency candidate is `StaleFence`, since the helper already uses it for absent, expired and mismatched leases. However, the exact malformed-token exception/message is not established by current source or tests. M172-01 therefore does not freeze that API contract: obtain owner authorization for the desired exception behavior before implementing. Do not change helper code, normalize token fields, alter lease semantics or broaden the patch.

## Boundaries and verification

- **VERIFIED:** branch HEAD and both source/test blob pins fetched from GitHub.
- **VERIFIED:** source order and existing test names/fixtures inspected.
- **INFERRED:** malformed-token failure modes from direct source expressions; not executed.
- **PROPOSED / OWNER-GATED:** M172-01 only.
- **NOT RUN:** unit tests, CI, runtime, integration, browser, provider, host, device or canonical acceptance.
- **NONE:** source/test edits; no G2 implementation authorization.

Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments. WP-09 remains BLOCKED; G2 implementation remains unauthorized. This audit does not establish a durable adapter, external worker authentication, trusted fencing token, or runtime/provider behavior.

## Resume

Unit 172 DONE. Next: Unit 173, continue exact-head public-helper inventory without duplicating M135–M172. Refresh live branch, continuity files and Issue #1 before selecting the next distinct gap.
