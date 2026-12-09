# Unit 183 — report duration finite-value policy audit

Date: 2026-12-08  
Branch: pocketcode-ai-workflow-director-research-2026-10-28  
Audited source HEAD: 68f577f741feaff922dd26bffc6e96b380df57cb

## Scope and acceptance

A distinct continuation of the G2 public-helper inventory. This pass examines only the format-1 report formatter's `duration_seconds` rendering predicate. Acceptance: pin the active source, test and supporting contract; describe exact current behavior; distinguish an uncovered branch from an unresolved contract decision; avoid changing format-1 behavior or duplicating earlier proposals.

## Exact pins

- `scripts/report_contract.py`: `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`
- `scripts/test_report_contract.py`: `94769a987c4981e20f423b400e01b3eeae8dde78`
- `PRODUCT/EXECUTION_CONTRACT.md`: `128a00a9b2a335514814cab76fb5781fe8f9f858`
- Prior unresolved-topic inventory: `AI_COLLAB/CHATGPT_G2_PURE_HELPER_TEST_DELTA_MATRIX_20261207.md`, blob `b00039f5485f455a2d9199053b14eb5ea61122f8`

## Verified current behavior

`format_report()` includes a duration only when `duration_seconds` is an `int` or `float`, is not a `bool`, and compares greater than or equal to zero. Accepted values are rendered with the `:g` format; other values render as `Duration: unknown`.

Consequences of the actual predicate:
- Nonnegative integers and finite nonnegative floats (including fractional seconds) are rendered.
- Booleans are excluded despite Python's `bool` subclassing `int`.
- Negative numbers are rendered as unknown.
- NaN and negative infinity compare false against zero and render as unknown.
- Positive infinity compares true and is rendered as `Duration: inf s`.

The branch has no `math.isfinite()` check. This affects only the duration display; `classify_verdict()` does not consume duration and this predicate does not change PASS/FAIL/INCOMPLETE.

The proposed execution contract says duration is a measured value when provided by a trusted source, but does not define the finite numeric domain or malformed-value disposition. The contract remains proposed, not a frozen schema.

## Existing test coverage

The focused formatter suite asserts that a missing duration renders as unknown. It contains no direct finite/NaN/infinity boundary test. Unit 135's matrix explicitly listed NaN/infinity as unresolved and excluded tests pending a finite-number policy. This pass refines that existing open item with the asymmetric positive-infinity behavior; it does not present the topic as a newly discovered independent test-only gap.

## M183-01 — owner decision required

Before adding tests or changing the formatter, decide:
1. Whether the accepted duration domain is finite nonnegative integers and floats, with booleans excluded.
2. Whether positive infinity, negative infinity and NaN should all render as unknown, or whether any should reject the report/input.
3. Whether fractional finite seconds remain accepted and whether any upper bound is part of this format-1 field contract.

If the owner selects a finite-only domain, a later explicitly authorized test delta can cover positive infinity, negative infinity and NaN as invalid/unknown controls alongside 0, a positive integer, a positive fractional float, a negative value and booleans. Do not silently choose rejection versus fallback, add an arbitrary maximum, change report format/version, or infer a trusted clock/source from this formatter.

## Evidence and authorization boundary

- **VERIFIED:** exact active-branch source/test/contract blobs above and the stated predicate/format expression.
- **VERIFIED:** the focused test suite covers missing duration but no finite/non-finite scalar matrix.
- **INFERRED:** positive infinity can be displayed as a duration measurement and merits explicit contract resolution.
- **NOT RUN:** no tests, CI, runtime, browser, provider, host, integration or device checks.
- **NOT CHANGED:** no source/test/contract files; G2 implementation remains unauthorized. M183-01 is an owner decision packet, not implementation permission.
- Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments. WP-09 remains BLOCKED.

## Completion

Unit 183 is complete as a source-grounded policy audit. Next: Unit 184, refresh the queue and exact branch head, then continue the non-duplicative public-helper/checker inventory. Do not implement M183-01 without an explicit owner decision.
