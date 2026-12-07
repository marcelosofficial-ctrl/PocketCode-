# G2 — direct verdict-helper scalar coverage audit

**Unit:** 137  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `d356722011e30946a6ce86453cb5ce9bbd6366a3`  
**Disposition:** exact-source/test inventory only. No source/test edits, tests, or implementation authorization.

## Finding

Unit 136 refined M135-01..03 but did not include the separate public `classify_verdict` helper in `scripts/report_contract.py`. Its current test suite has one direct exit-code type test for `True`; it does not directly pin float/string exit-code rejection or non-string status rejection at this public helper boundary.

**VERIFIED source pin:** `scripts/report_contract.py` `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`.  
**VERIFIED test pin:** `scripts/test_report_contract.py` `94769a987c4981e20f423b400e01b3eeae8dde78`.

The helper treats an exit code as valid only when it is an `int` and not a `bool`; it accepts status only when it is a `str`. Its precedence is important: a valid nonzero integer returns FAIL before status validation, and `program_failed` returns FAIL without an exit code. Candidate cases therefore isolate `succeeded` plus invalid exit values, and a non-string status plus zero exit.

## Proposed delta — M137-01

**Classification:** current deterministic helper behavior; candidate for later explicitly authorized test-only change.  
**Target:** `classify_verdict` in `scripts/report_contract.py`; `VerdictTests` in `scripts/test_report_contract.py`.

Add one focused table-driven test (or two narrowly named tests) for:
- `classify_verdict("succeeded", 1.0)` → `INCOMPLETE`
- `classify_verdict("succeeded", "1")` → `INCOMPLETE`
- `classify_verdict(1, 0)` → `INCOMPLETE`

Keep existing bool rejection and PASS/FAIL controls. Do not assert a new rule for negative integer exit codes, unknown-status/nonzero precedence, or program-failure precedence. Do not broaden into `format_report` metadata policy.

## Duplicate and policy boundaries

This is not a duplicate of M135-03: output-file `size_bytes` has a separate formatter predicate. It is also not a duplicate of M135-01: that targets `execution_projection.project_verdict`, a different helper and module. Existing `format_report` normalization does not replace direct public-helper tests.

Do not resolve strict metadata booleans, finite-duration behavior, manifest tuple/record canonicalization, duplicate names, Unicode/case normalization, schema versioning or expiry-clock semantics. These remain OPEN. D-01..D-04-dependent verdict/event expectations remain BLOCKED. Pure helper tests cannot prove input authenticity or execution trust.

## Evidence and resume

- **VERIFIED:** exact branch source/test blob pins and current helper predicates fetched from GitHub.
- **INFERRED:** the three proposed cases are absent from the fetched `VerdictTests`.
- **NOT RUN:** all tests, CI, browser/device/runtime/provider/store checks.
- **NOT AUTHORIZED:** source/test edits and implementation.

Unit 137 adds one independent candidate to the G2 inventory; it does not complete G2. Next: Unit 138, continue exact-head public-helper inventory without freezing unresolved policy or duplicating existing journal/receipt coverage. Issue #1 remains OPEN with seven unchecked acceptance criteria.
