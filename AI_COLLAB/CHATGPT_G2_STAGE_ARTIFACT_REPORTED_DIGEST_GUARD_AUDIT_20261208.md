# Unit 171 — stage_artifact reported-digest guard audit

Date: 2026-12-08
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
Audited HEAD: 7ebba8533b07e3269f7399db07f62bf6d0dc2b4c
Status: DONE — exact-head source/test inventory only.

## Scope

Inspect `ResultReceiptStore.stage_artifact()` validation and focused coverage for the optional caller-reported content digest. This is distinct from U148's `write_complete` literal-boolean guard and U170's `complete_release_transfer(observed_sha256)` completion digest. Staging has a different contract: absent reported digest is permitted; a well-formed but mismatching reported digest quarantines the artifact rather than raising.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |

Both files were fetched from the live branch at the audited HEAD. No source or test file was changed.

## Current source behavior

After validating the typed `ArtifactInput`, nonblank identity/media fields, safe logical basename, immutable `bytes` content and literal-boolean `write_complete`, the helper computes the content's SHA-256 digest.

If `reported_sha256 is None`, the optional report is absent and this validation is skipped. If supplied, the value must be a string matching exactly 64 lowercase hexadecimal characters via `_SHA256.fullmatch`; otherwise the helper raises `ReceiptConflict("reported SHA-256 must be 64 lowercase hex characters")`.

A well-formed reported digest that differs from the computed digest does not raise: the new artifact is recorded with `integrity_state="digest_mismatch"` and `quarantined=True`. A matching digest records verified content, subject to the existing write-complete behavior. The malformed-input guard occurs before prior-artifact lookup and before mutation of `_artifacts`.

These distinctions are directly visible in the pinned source; they were not runtime-executed.

## Existing test coverage

The focused suite covers:
- staging with a matching reported digest and checking the computed digest/length;
- exact artifact replay;
- a well-formed but incorrect 64-character lowercase digest, which is quarantined as `digest_mismatch`;
- partial-write quarantine and unsafe logical-name rejection.

It does not directly supply a malformed non-None `reported_sha256` type or lexical shape. The nearby `test_invalid_boolean_timestamps_and_digests_fail_closed` exercises receipt creation with an invalid evidence digest; it does not call `stage_artifact()`. U170's malformed transfer-completion digest cases concern a separate public method and different outcome semantics.

## Proposed delta — M171-01 (owner-gated)

Add focused tests for the existing optional reported-digest guard, using otherwise valid typed items and unique artifact IDs:

1. Table-drive malformed non-None values such as `True`, an integer, a list, an uppercase 64-character digest, 63/65-character strings, a 64-character string containing a non-hex character, and leading/trailing whitespace.
2. Assert the existing `ReceiptConflict` type and exact message for each malformed value.
3. Snapshot `store.artifacts` before each call and assert the complete public artifact snapshot is unchanged after rejection.
4. Retain explicit controls:
   - `reported_sha256=None` remains accepted as an omitted optional report;
   - the exact computed digest remains verified;
   - a well-formed but mismatching digest remains recorded as quarantined `digest_mismatch`.
5. Use independent stores or unique artifact IDs so rejected candidates cannot affect later assertions.

Do not normalize uppercase or whitespace, change the 64-lowercase-hex contract, treat a well-formed mismatch as a hard error, or infer external writer authenticity. The proposal tests current source behavior only.

## Boundaries and verification

- M171 is a source/test coverage audit only. M171-01 is a proposal, not permission to edit source/tests.
- G2 implementation remains unauthorized; Slice 1 approval does not extend to this model.
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- Exact branch HEAD and source/test blob pins: VERIFIED by GitHub fetch.
- Existing test coverage: VERIFIED by focused test-file inspection.
- Malformed-input runtime probes: NOT RUN.
- Tests, CI, browser/runtime, provider, host, device and canonical acceptance: NOT RUN.
- Source/test edits: NONE.

## Resume

Unit 171 complete. Next: Unit 172, continue the exact-head public-helper inventory without duplicating M135–M171. Refresh the live branch, queue and Issue #1 before selecting the next distinct uncovered behavior.
