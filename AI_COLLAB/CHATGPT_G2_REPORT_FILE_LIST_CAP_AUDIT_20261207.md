# G2 — report output-file list cap coverage audit

**Unit:** 138  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `41d08714ba62386cbbaed4d94467223215bfc84c`  
**Disposition:** exact-source/test inventory only; no source/test edits, test execution or implementation authorization.

## Finding

The report formatter bounds output-file iteration independently of its overall report-character limit. `scripts/report_contract.py` defines `MAX_FILES = 50`, iterates `files[:MAX_FILES]`, and emits an omission line when the supplied list length exceeds 50. The current `scripts/test_report_contract.py` exercises output/check/report-character bounds, but it has no direct output-file count boundary assertion. This is separate from M135-03's `size_bytes` scalar predicate and from the existing check-list cap test.

- **VERIFIED source pin:** `scripts/report_contract.py` — `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`.
- **VERIFIED test pin:** `scripts/test_report_contract.py` — `94769a987c4981e20f423b400e01b3eeae8dde78`.
- **VERIFIED behavior:** at most the first 50 raw list entries are considered; when raw list length is 51, the formatter appends `- [file list truncated: 1 additional item(s) omitted]`. Valid entries in the first 50 render normally.

## Proposed delta — M138-01

**Classification:** deterministic current formatter behavior; candidate for later explicitly authorized test-only change.  
**Target:** `ReportTests` in `scripts/test_report_contract.py`.

Add a focused boundary test with 51 valid output-file mappings, each carrying a unique name and valid size:
- Assert the first 50 names are rendered.
- Assert the 51st name is absent.
- Assert exactly the existing one-additional-item truncation marker is present.
- Keep the report-character limit comfortably above this fixture's rendered size so the test isolates `MAX_FILES`, not `MAX_REPORT_CHARS`.

A 50-entry positive control may be included in the same test if it stays readable; the core missing assertion is the 51st-entry boundary and omission marker. Do not change `MAX_FILES`, marker wording, ordering or filtering behavior.

## Duplicate and policy boundaries

This is not M135-03: that tests whether an individual `size_bytes` value is a nonnegative non-boolean integer. It is not the existing report-output-bound test's check-list cap: `MAX_CHECKS` and `MAX_FILES` are distinct loops and markers.

Do not infer a product-level maximum artifact count or upload limit from this formatter constant. Do not expand into malformed output-file collection policy, duplicate filename handling, filename normalization, artifact authenticity or release authorization. Those concerns are either separate contracts or owner-gated boundaries.

## Evidence and disposition

- **VERIFIED:** exact branch source/test blob pins, `MAX_FILES` value, slice, and omission marker inspected.
- **INFERRED:** proposed test is absent from the fetched report test suite.
- **NOT RUN:** all tests, CI, runtime, browser, device, provider, storage and release-boundary checks.
- **NOT AUTHORIZED:** source/test edits or implementation.

Unit 138 adds one independent formatter test candidate to the G2 inventory; G2 remains design-only. Issue #1 remains OPEN with seven unchecked acceptance criteria. Next: Unit 139, continue exact-head inventory only where a distinct public helper or bounded behavior has a demonstrable test gap; do not repeat M135/M137/M138 cases or guess unresolved policy.
