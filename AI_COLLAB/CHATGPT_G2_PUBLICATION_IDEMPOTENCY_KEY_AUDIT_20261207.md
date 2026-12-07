# G2 — publication idempotency-key validation audit

**Unit:** 157  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `8369005baa4b45bd0b71bb230cb1b6d70ff7bb12`  
**Disposition:** exact-head source/test review only. G2 implementation remains NOT AUTHORIZED; tests NOT RUN.

## Scope and exact pins

Reviewed `ResultReceiptStore.publish_report`, its validation order, idempotency index and direct tests. This is distinct from Unit 149's `decide_ambiguous_dispatch` token guard: different API, state, key namespace and replay contract.

- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

Both blobs were fetched from the reviewed branch.

## Settled current behavior

`publish_report(receipt_id, destination, *, success, observed_at_ms, idempotency_key=None)`:

1. Requires a nonblank string receipt ID and an existing receipt.
2. Requires a nonblank string destination.
3. Treats `None` as absence of an idempotency key. Any supplied key must be a nonblank string; otherwise it raises `ReceiptConflict("publication idempotency key must be non-empty when supplied")`.
4. Requires literal bool `success` and a nonnegative integer `observed_at_ms`, explicitly excluding bool.
5. Scopes a supplied key by `(receipt_id, destination, idempotency_key)`.
6. Fingerprints publication disposition and observation time. Exact replay returns the original immutable `PublicationAttempt`; changed details under the same scoped key raise `ReceiptConflict` before appending.
7. Without a key, each valid call records a new attempt. Attempt numbers are counted per receipt/destination.

Validation and conflict checks precede list/index mutation. The model records a publication attempt; it does not prove clipboard/share delivery or receiver acknowledgement.

## Existing direct test coverage

The pinned suite covers exact same-key replay without append; changed result/time conflict without a second attempt; new-key retry numbering; destination scoping; whitespace-key rejection; malformed/unknown receipt, non-literal success and boolean timestamp rejection; and failed publication followed by successful retry against the same receipt.

No direct test was found for a supplied non-string key (e.g. bool, integer, list or mapping), and the existing blank-key test uses whitespace but not the empty string. The guard exists in source; this is a test-vector gap, not evidence of a behavior defect.

## Proposed test-only delta — M157-01 (owner-gated)

Add a focused table-driven test for supplied invalid keys: `""`, whitespace-only text, `True`, an integer, list and mapping. Assert the exact `ReceiptConflict` message and that `publication_attempts` and subsequent attempt numbering remain unchanged. Retain controls:
- `None` is accepted and records a non-idempotent attempt;
- a valid nonblank string replays under the same receipt/destination;
- the same key under another destination remains independently scoped;
- changed fingerprint under an existing key still conflicts.

Keep `None` as the existing opt-out. Do not invent normalization, trimming, key length, character-set, cross-destination or cross-receipt semantics. No production behavior change is proposed. Implementation and test edits require separate explicit owner authorization.

## Boundaries and disposition

- **VERIFIED (source inspection):** exact source/test pins and validation/replay order above.
- **INFERRED:** non-string supplied-key vectors are absent from direct tests; source guard rejects them.
- **NOT FOUND:** Units 135–156 do not duplicate this `publish_report` boundary; Unit 149 concerns dispatch reconciliation.
- **NOT RUN:** tests, CI, browser, runtime, provider, storage, device, deployment and canonical acceptance.
- **UNCHANGED:** Issue #1 remains OPEN with seven unchecked criteria. WP-09 remains BLOCKED. G2 implementation remains unauthorized.

**Unit 157 result:** bounded exact-head publication-key test gap documented; no source/test edits or test execution. Next: Unit 158, continue exact-head public-helper inventory without duplicating M135–M157.
