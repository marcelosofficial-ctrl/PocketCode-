# G2 — request-manifest report-fields audit reconciliation

**Unit:** 192  
**Date:** 2026-12-09  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed HEAD:** ff465fd0d695fe7799c1a102133a334e429a721e  
**Disposition:** exact-head reconciliation of Unit 143's proposed M143-01; no source/test edits or execution.

## Why this follow-up exists

Unit 143's audit, `CHATGPT_G2_REQUEST_MANIFEST_REPORT_FIELDS_AUDIT_20261207.md`, proposed adding direct `report_fields()` wrapper tests to `test_request_manifest.py`, stating that the focused RequestManifestTests suite had no import/call/assertion for the wrapper. That narrow statement is correct about that one file, but its broader coverage conclusion did not account for the separate `scripts/test_report_fields.py` module, which already directly imports and exercises `report_fields()`.

The separate test module was introduced in commit `7d8a2da93c16b42104eacb9494d2145b9de3302a` on 2026-12-05, before Unit 143's reviewed HEAD `1940ef0a886dd032ed7395a227c012c72b62a731` on 2026-12-07. Therefore, this is not later remediation: the Unit 143 audit's overall coverage assessment missed pre-existing tests in a sibling module.

## Exact current pins

| File | Blob SHA |
|---|---|
| `scripts/request_manifest.py` | `134546e1927d8e3c356f29ccc7351f81a9872cc4` |
| `scripts/test_request_manifest.py` | `e58becceed4445ae8ab973346a58f4829f7e8daa` |
| `scripts/test_report_fields.py` | `645ccc22d9f399bdba776dcbae68bc3079ddb8b7` |
| Unit 143 audit | `e08ad4c725196241a11f4c3ec11c6fa0c01ac999` |

## What existing tests actually cover

`ReportFieldTests.test_fields_carry_the_digest_and_not_the_source` directly calls `report_fields(source, inputs)`. It asserts that the returned mapping has exactly the `request_manifest_sha256` key, the value is 64 characters, the formatted report includes that value, and neither the source text nor its secret marker appears in the report/field mapping.

`ReportFieldTests.test_changed_source_changes_the_field` directly calls the wrapper with two different source byte strings and asserts that the returned mappings differ.

The implementation delegates to `build_request_manifest(source, inputs)` and returns only `{"request_manifest_sha256": manifest.manifest_sha256}`. It does not execute source or return source text. The manifest builder rejects unsupported source types and unsafe input names via `ManifestRejected`.

## M143-01 reconciliation

| Proposed behavior | Current evidence | Disposition |
|---|---|---|
| Direct wrapper call with valid source/input and a one-field result | Dedicated sibling test calls wrapper and asserts exact key set | COVERED |
| No source text or input bytes exposed in returned mapping/report | Existing test checks source and marker absence; exact key set prevents extra public fields | COVERED for source disclosure |
| Assert returned digest equals independently built manifest digest | Existing test checks only 64-character length and report propagation, not equality to `build_request_manifest(...).manifest_sha256` | NOT DIRECTLY ASSERTED |
| `ManifestRejected` propagates unchanged for invalid source | No wrapper rejection/exception-propagation test found in the dedicated module | NOT COVERED |
| Unsafe input-name rejection propagates through wrapper | No wrapper-level invalid-input test found | NOT COVERED |

**Revised conclusion:** M143-01 is substantially redundant as originally written because direct wrapper, shape, source-exclusion and changed-source tests already existed before Unit 143. The remaining useful test delta is narrow: assert exact digest equivalence against `build_request_manifest`, and assert wrapper propagation of `ManifestRejected` for at least one invalid source and/or unsafe input name. Do not re-add the already-covered valid-wrapper/source-exclusion tests to another file.

This reconciliation does not establish that the test suite passes; it is static source/test and commit-history inspection only.

## Evidence and limits

- **VERIFIED:** exact current HEAD and source/test/audit blob pins; direct wrapper tests in the separate test module; commit `7d8a2da...` added that module before the Unit 143 review date.
- **VERIFIED:** current `test_request_manifest.py` still focuses on `build_request_manifest`; the sibling `test_report_fields.py` supplies direct wrapper coverage.
- **INFERRED:** exact digest equivalence and exception propagation are the remaining useful wrapper-specific assertions based on current implementation and test contents.
- **NOT RUN:** Python tests, CI, runtime, browser, device, provider and integration checks.
- **UNCHANGED:** no source/test edits; G2 implementation and test execution remain unauthorized. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 192 result:** corrected the Unit 143 coverage picture, removed redundant proposed cases from the future test delta, and isolated the two remaining wrapper assertions. Next: Unit 193, refresh the live queue and continue exact-head inventory without duplicating M135–M192.
