# G2 — request-manifest report-fields wrapper coverage audit

**Unit:** 143  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `1940ef0a886dd032ed7395a227c012c72b62a731`  
**Disposition:** exact-head source/test coverage audit; no source/test edits or execution.

## Exact source and test pins

| File | Blob |
|---|---|
| `scripts/request_manifest.py` | `134546e1927d8e3c356f29ccc7351f81a9872cc4` |
| `scripts/test_request_manifest.py` | `e58becceed4445ae8ab973346a58f4829f7e8daa` |

## Finding

**VERIFIED (source):** the public `report_fields(source, inputs=())` helper delegates to `build_request_manifest` and returns exactly one report field, `{"request_manifest_sha256": manifest.manifest_sha256}`. Its docstring explicitly states that it does not run source and returns no source text.

**VERIFIED (focused tests):** `RequestManifestTests` imports and tests `build_request_manifest` only. The focused file has no import, call or assertion for `report_fields`; existing manifest tests therefore do not directly protect the report-field adapter's key/value shape or its error propagation.

## Proposed M143-01

Add focused tests to `RequestManifestTests`:

1. Call `report_fields` with a known source and valid input tuple; assert the result equals a one-entry mapping whose value is the same manifest digest returned by `build_request_manifest`.
2. Assert the mapping contains no source text, input bytes, per-input records or additional fields.
3. Supply a source value rejected by `build_request_manifest`; assert `ManifestRejected` propagates unchanged through `report_fields`.
4. Optionally repeat with an unsafe input name to pin delegation of the existing name guard.

Keep this strictly a wrapper-contract test. Do not alter digest serialization, ordering, name normalization, duplicate-name policy, schema versioning, report format or receipt binding.

## Boundaries and evidence

- **VERIFIED:** exact branch HEAD and source/test blob pins; helper implementation and entire focused test file inspected.
- **INFERRED:** direct `report_fields` test coverage is absent from the focused suite.
- **NOT RUN:** tests, CI, runtime, browser, device, provider and integration checks.
- **NOT AUTHORIZED:** source/test implementation or test execution. G2 remains design-only; Issue #1 remains OPEN with seven unchecked acceptance criteria.
