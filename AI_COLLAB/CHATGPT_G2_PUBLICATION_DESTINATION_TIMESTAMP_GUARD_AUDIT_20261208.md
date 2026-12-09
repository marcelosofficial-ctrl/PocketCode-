# Unit 185 — report-publication destination and timestamp guard audit

Date: 2026-12-08  
Branch: pocketcode-ai-workflow-director-research-2026-10-28  
Audited source HEAD: bde7ac883731c6413c4bf94f57cce872b75fca4d

## Scope

Continue the G2 inventory with `ResultReceiptStore.publish_report()` input guards. This is separate from Unit 157's publication idempotency-key/replay semantics. Compare exact source predicates against focused tests; propose only tests for already-explicit behavior.

## Exact pins

- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

## Verified source behavior

At `publish_report(receipt_id, destination, success, observed_at_ms, idempotency_key)`, validation precedes fingerprint construction and publication-list/index mutation:

1. `receipt_id` must be a nonblank string identifying an existing receipt.
2. `destination` must be a nonblank string.
3. Optional `idempotency_key` must be a nonblank string when supplied.
4. `success` must be a literal bool (`type(value) is bool`).
5. `observed_at_ms` must be an integer, not bool, and nonnegative. Zero is accepted.
6. Only after these checks does the method resolve an idempotency replay or append a `PublicationAttempt`.

## Existing focused coverage

Tests cover valid clipboard/share-sheet destinations, retries, unknown receipt rejection, truthy non-boolean `success=1`, boolean `observed_at_ms=True`, whitespace-only idempotency key rejection, replay, changed-result conflict and destination-scoped keys.

The suite does not directly exercise destination type/nonblank validation. It also omits negative and non-integer non-boolean observation times and the accepted zero boundary. Unit 157's idempotency behavior is not repeated.

## M185-01 — narrow test proposal

**Classification:** settled source behavior; test-only proposal, still subject to the G2 implementation authorization gate.

1. Table-drive destination values `None`, empty string, whitespace-only string, integer and list. Each should raise the existing `ReceiptConflict("publication destination is required")` before any publication attempt is recorded. Retain a valid nonblank destination control.
2. Table-drive observation times `-1`, `1.0`, `"1"` and `None`. Each should raise the existing non-negative-integer `ReceiptConflict`. Retain the existing `True` case rather than duplicating it.
3. Add a zero-time control if desired: `observed_at_ms=0` is accepted by the current predicate. Positive-time controls already exist.
4. For rejected cases, compare `publication_attempts` before and after to pin rejection-before-mutation. Do not broaden this into transaction/durability claims.

Do not change exception types/messages, coerce destination/time values, define trusted-clock semantics, change idempotency identity, or infer that caller-supplied publication observation proves external delivery. No source/test edits are authorized.

## Evidence and limits

- **VERIFIED:** exact source/test blobs, validation order, destination predicate, exact-bool success predicate, nonnegative integer timestamp predicate and publication mutation location.
- **VERIFIED:** tests cover `success=1` and `observed_at_ms=True`, but not malformed destinations, negative/noninteger times or zero.
- **NOT RUN:** Python tests, CI, browser, runtime, provider, host, integration or device checks.
- **NOT CHANGED:** no source/test/contract files; G2 implementation remains unauthorized. M185-01 is a proposal only.
- Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments. WP-09 remains BLOCKED.

## Completion

Unit 185 is complete as a source-grounded publication-helper audit. Next: Unit 186, refresh the live queue and continue the non-duplicative G2 public-helper/checker inventory.
