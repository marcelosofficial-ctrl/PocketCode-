# G2 — request-manifest receipt binding and replay audit

**Unit:** 193  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `684db4afc66848678131b2920739a4cd687cf62d`  
**Disposition:** exact-head source/test inventory only. No source/test edits, test execution, CI, or implementation authorization.

## Scope and distinction from prior units

Unit 192 reconciled direct tests of the `report_fields()` wrapper. This audit follows the separate path where `ResultReceiptStore.create_receipt()` accepts optional `request_manifest_sha256`, stores it on a receipt, and includes it in the canonical receipt fingerprint. This is not a repeat of the wrapper audit, the general receipt/journal fingerprint audit in U158, or the artifact/release digest guards in U170–171.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_request_manifest_receipt.py` | `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| `scripts/request_manifest.py` | `134546e1927d8e3c356f29ccc7351f81a9872cc4` |

All four files were fetched from the reviewed branch. The branch ref resolved to the reviewed HEAD above.

## Current implementation behavior

In `create_receipt()`, the optional manifest digest is omitted from the canonical object when its value is `None`, preserving the pre-manifest receipt fingerprint shape. A non-None value must be a string matching the module's anchored lowercase 64-hex SHA-256 expression; otherwise `ReceiptConflict` is raised. A valid value is added to the canonical receipt object before the fingerprint is computed and is copied to `ResultReceipt.request_manifest_sha256`.

The digest check occurs after read-only input validation, journal snapshot derivation and artifact-manifest resolution, but before receipt replay lookup and before appending/updating the receipt and revision indexes. Static ordering therefore indicates malformed-digest rejection precedes receipt mutation; no runtime behavior was executed in this audit.

## Existing test coverage

`test_request_manifest_receipt.py` has four test methods:
- Omitted digest preserves the old receipt shape and deterministic fingerprint.
- A valid manifest digest is copied to the receipt, changes its fingerprint relative to an unbound receipt, and does not expose source text.
- Changed source bytes produce a different manifest-bound receipt fingerprint when created in separate stores.
- One malformed string (`not-a-digest`) raises `ReceiptConflict`.

The broader `test_result_receipts.py` has 66 test methods by static definition count and no reference to `request_manifest_sha256`. Its general exact-receipt replay and changed-revision-content tests do not exercise the optional manifest-digest field. Thus the specialized tests establish optional compatibility and basic valid/invalid binding, but do not directly pin the manifest field's behavior under same-revision replay.

## Narrow remaining test opportunities

**M193-01 — strict digest-shape matrix and rejection atomicity (candidate only).**
- Retain the existing malformed-string case; do not duplicate it.
- Add representative malformed values for non-string input (including bool), uppercase hex, and 63-/65-character hex strings. Each should raise the existing `ReceiptConflict` without changing the public `store.receipts` snapshot.
- After a rejected attempt, retry the same otherwise-valid receipt identity with a valid digest to demonstrate that the failed attempt did not reserve/poison the revision key.
- Keep the existing `None` compatibility and valid lowercase-digest controls.

**M193-02 — manifest digest in revision-key replay identity (candidate only).**
- With one store and one otherwise-identical receipt request, replay the same revision key and same valid manifest digest; assert the existing receipt is returned unchanged.
- Reuse that revision key with a different valid manifest digest; assert the existing immutable-revision conflict and unchanged receipt collection.
- Use two valid, independently built manifest digests. Do not change digest serialization, schema version, or revision semantics.

These are test-coverage proposals for behavior already encoded by the current helper, not a request to change the API. The exact expected exception and replay behavior should remain tied to the existing implementation. No tests were run.

## Boundaries and exclusions

- No claim that a request manifest authenticates the caller, source, tenant, selected files, or execution.
- No change to canonical serialization, digest algorithm, manifest schema/version, logical-name normalization, duplicate-name policy, or receipt compatibility.
- No inference that an in-memory receipt store is durable or transactional across processes.
- No G2 implementation or test-execution authority is inferred from this audit.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

## Evidence and disposition

- **VERIFIED:** live branch/HEAD, exact source/test blob pins, current digest validation and fingerprint inclusion by source inspection, and existing test method inventory.
- **INFERRED:** the two narrow test opportunities above from the absence of field-specific malformed-shape and same-revision digest replay assertions.
- **NOT RUN:** Python tests, CI, browser, runtime, provider, storage, integration, device or canonical acceptance.
- **UNCHANGED:** no source/test files modified; no product, owner, architecture, provider, or runtime decisions made.

**Unit 193 result:** completed exact-head audit of optional request-manifest digest validation and receipt revision-key binding. Next: refresh the live queue and continue the distinct exact-head helper/checker inventory without duplicating M135–M193.
