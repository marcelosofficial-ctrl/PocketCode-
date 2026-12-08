# G2 — report formatter check-list boundary audit

**Unit:** 164  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `2c971b3c39bbc6ddfc4c1ec52a0b4ef1f9430865`  
**Disposition:** exact-head source/test inventory only. No source/test edits, test execution or implementation authorization.

## Scope and result

This pass selects the `format_report(result)` check-list rendering path in `scripts/report_contract.py`, distinct from Unit 138's output-file cap and Unit 135's output-file size scalar proposal. The source expresses three bounded behaviors: non-list `checks` values are normalized to an empty list; non-`Mapping` entries inside a list are skipped; and at most `MAX_CHECKS = 100` list positions are examined, with a truncation marker when the original list contains more than 100 entries.

The current focused formatter test uses 150 mapping entries and asserts that a check-list truncation marker exists, but does not directly pin the exact 100/101 boundary, non-list normalization, or skipping of non-mapping entries. These are observable branches already explicit in the helper; no report schema or input-validation policy is needed to describe them.

## Exact source/test pins

| File | Blob |
|---|---|
| `scripts/report_contract.py` | `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` |
| `scripts/test_report_contract.py` | `94769a987c4981e20f423b400e01b3eeae8dde78` |

## Source-grounded behavior

1. `checks = result.get("checks", [])`; if the value is not a list, the formatter replaces it with an empty list.
2. The formatter iterates `checks[:MAX_CHECKS]`, where `MAX_CHECKS` is 100.
3. Entries that are not `Mapping` instances are skipped without rendering a check row.
4. When the original list length exceeds 100, a marker reports `len(checks) - 100` additional source entries omitted.
5. If the normalized list is empty, the report emits `- none reported`. A non-empty list whose examined entries are all non-mappings does not meet that empty-list condition; it can therefore yield no check rows and no `none reported` line. Whether to change that presentation is a separate policy choice, not inferred here.

## Existing focused coverage and gap

- `test_output_and_report_are_bounded` supplies 150 mapping entries and asserts report length plus the presence of a check-list truncation marker. It does not assert the exact count of rendered rows or omitted entries.
- `test_report_contract.py` has no direct test for non-list `checks` normalization or non-mapping list entries being skipped.
- Existing tests exercise a mapping check's visible fields and preserve a program-reported failed check on process PASS; those behaviors are not repeated.

## M164-01 — proposed narrow test delta

**Classification:** settled current formatter behavior; test proposal only, requires explicit G2 implementation authorization.

- `test_non_list_checks_are_treated_as_empty`: exercise representative non-list values (for example `None`, tuple and string); assert the existing `- none reported` output and no check rows.
- `test_non_mapping_check_entries_are_skipped`: provide a list mixing one valid mapping with scalar/list entries; assert only the mapping's check row is rendered and malformed entries do not become text rows.
- `test_check_list_limit_is_exactly_100_entries`: with 100 valid mappings, assert all 100 rows render and no check-list omission marker appears.
- `test_check_list_reports_exact_omitted_count_after_100`: with 101 valid mappings, assert the first 100 render, the 101st does not, and the marker reports exactly one additional item.

Keep assertions local to check-list rendering. Do not decide whether an all-non-mapping non-empty list should display `none reported`, change malformed-entry handling, coerce arbitrary iterables, alter the 100-entry limit, or revise report wording. Those would be behavior/presentation changes rather than coverage of the settled branches.

## Evidence classification and limits

- **VERIFIED (source inspection):** branch HEAD and source/test blob pins above; exact type gate, mapping guard, slice limit and marker expression inspected.
- **VERIFIED (test inspection):** current large-report test checks marker presence but not exact boundary; no direct non-list or non-mapping check-entry tests found in the focused suite.
- **INFERRED:** M164-01 cases are narrow direct coverage for those explicit source branches.
- **NOT RUN:** all tests, CI, browser, runtime, provider, integration and device checks.
- **UNCHANGED:** no source/test files modified; no G2 implementation permission inferred. Issue #1 remains OPEN with seven unchecked acceptance criteria. WP-09 remains BLOCKED.

**Unit 164 result:** check-list input-shape and exact-cap coverage gap recorded. Next: Unit 165, continue exact-head public-helper inventory without duplicating M135–M164.
