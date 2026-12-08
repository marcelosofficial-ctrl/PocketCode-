# G2 — complete_release_transfer malformed digest guard audit

**Unit:** 170  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `34748e7d0786732016f2763f8ab59479cafbab73`  
**Disposition:** exact-head source/test coverage audit only. No source/test edits, test execution or implementation authorization.

## Exact source and test pins

- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

## Finding

**VERIFIED (source):** `ResultReceiptStore.complete_release_transfer(grant_id, *, observed_sha256, now_ms)` first requires `observed_sha256` to be a string matching the store's SHA-256 pattern via `fullmatch`. Invalid type or lexical shape raises `ReceiptConflict("transfer completion requires a valid SHA-256 digest")` before timestamp validation, grant lookup, or state mutation. It then validates a non-negative integer timestamp, requires a known transferring grant, checks completion time against reservation, requires recorded progress to equal artifact length, and compares the supplied digest and recomputed content digest with the immutable manifest digest. Only after those checks does it record the completed grant/event.

**VERIFIED (focused tests inspected):** `test_release_transfer_requires_full_length_and_matching_digest` checks incomplete progress, then a syntactically valid but incorrect 64-character lowercase hex digest, followed by successful completion and exact replay. It does not directly test malformed digest types or lexical forms against the leading guard, nor assert grant/event snapshots remain unchanged for those malformed inputs.

This is a direct coverage gap for an existing guard, not evidence that the guard is defective. The earlier T8 report-manifest digest audit concerns a different formatter input; U147 covers the separate release-progress byte-count scalar.

## Proposed delta M170-01 — malformed completion digest regression

**Classification:** test-only proposal for already-explicit source behavior; requires separate owner authorization before edits or execution.

1. Prepare a fresh, otherwise valid grant for each subtest: reserve, start transfer, and record the complete artifact byte length. This ensures each malformed value reaches the digest guard before lifecycle or progress rejection.
2. Table-drive representative malformed values: `None`, `True`, an integer, uppercase 64-hex, 63-character and 65-character strings, a 64-character string containing a non-hex character, and leading/trailing whitespace.
3. For each rejected call, assert the existing `ReceiptConflict` type and exact existing message.
4. Snapshot `store.release_grants` and `store.release_grant_events` immediately before the call; assert both are unchanged after rejection.
5. Retain controls for a well-formed wrong digest (existing coverage), the correct manifest digest (existing successful completion), and exact successful replay. Do not broaden digest normalization or alter the error taxonomy.

Use independent fixtures per invalid input so event sequence and aggregate state cannot leak between cases. No policy about uppercase normalization, alternate encodings, digest algorithms or external transfer verification is proposed.

## Evidence, boundaries and disposition

- **VERIFIED:** source guard order, exact exception type/message, subsequent full-length and immutable-content digest checks, and exact source/test blob pins.
- **VERIFIED:** focused tests cover a valid-shape mismatch and successful completion/replay, but not malformed lexical/type classes at the public helper boundary.
- **INFERRED:** M170-01 would pin the already-present fullmatch guard and local no-mutation behavior; it would not prove real transfer integrity or durable atomicity.
- **NOT RUN:** tests, CI, runtime, browser, provider, integration or device checks.
- **NOT AUTHORIZED:** G2 source/test edits or test execution. No runtime/provider/storage/transport/host decision is implied.

G2 remains design-only and WP-09 remains BLOCKED. Issue #1 remains OPEN with seven unchecked acceptance criteria. No source/test files changed.
