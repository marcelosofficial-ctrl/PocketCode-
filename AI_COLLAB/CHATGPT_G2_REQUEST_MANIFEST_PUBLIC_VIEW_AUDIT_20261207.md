# G2 — RequestManifest.public_view helper coverage audit

**Unit:** 159  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `e8354576f4d79ee4e0334d136fd635dd968ee7fe`  
**Disposition:** exact-head public-helper audit; no source/test edits or execution.

## Exact source and test pins

| File | Blob |
|---|---|
| `scripts/request_manifest.py` | `134546e1927d8e3c356f29ccc7351f81a9872cc4` |
| `scripts/test_request_manifest.py` | `e58becceed4445ae8ab973346a58f4829f7e8daa` |
| `scripts/test_request_manifest_receipt.py` | `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7` |
| `scripts/test_report_fields.py` | `645ccc22d9f399bdba776dcbae68bc3079ddb8b7` |

## Finding

**VERIFIED (source):** `RequestManifest.public_view()` constructs a fresh dictionary per call. Its `inputs` value is a fresh list of fresh dictionaries containing only `logical_name`, `byte_length` and `sha256`. The outer view copies source/input digest and byte-length scalars. It does not expose source bytes or input contents; the underlying manifest and `InputRecord` dataclasses are frozen.

**VERIFIED (focused tests inspected):** `test_request_manifest.py` covers deterministic digest behavior, source/input changes, input order and unsafe-name rejection, but does not call `public_view()`. `test_request_manifest_receipt.py` checks receipt binding/source-text absence, not `public_view()`. `test_report_fields.py` covers the separate `report_fields` wrapper. None of these three inspected files directly tests public-view shape or detached mutation.

## Proposed M159-01 — direct public-view contract tests

**Classification:** explicit existing behavior; narrow test-only delta, subject to separate authorization.

1. Assert the exact top-level keys: `source_byte_length`, `source_sha256`, `inputs`, `input_manifest_sha256`, `manifest_sha256`.
2. Assert each input dictionary has exactly `logical_name`, `byte_length`, `sha256`, preserving existing order and values.
3. Assert output contains digest/length metadata only, not source bytes or input contents.
4. Mutate the returned outer dictionary, an input dictionary and the returned list; a subsequent call should still reflect the original manifest. This pins fresh-container behavior, not immutability of caller-owned output.
5. Retain an empty-input control.

Keep this to current shape and fresh-container behavior. Do not change serialization, digest inputs, ordering, field names, schema versioning, logical-name policy, duplicate handling, Unicode/case normalization or manifest/receipt identity.

## Boundaries and evidence

- **VERIFIED:** active HEAD, exact source/test pins and source implementation inspected.
- **VERIFIED:** the three focused suites above contain no direct `public_view()` call.
- **INFERRED:** a focused regression gap exists; uninspected repository-wide callers/tests are not ruled out.
- **NOT RUN:** tests, CI, runtime, browser, device, provider and integration checks.
- **NOT AUTHORIZED:** source/test implementation or test execution. G2 remains design-only; Issue #1 remains OPEN with seven unchecked criteria. WP-09 remains BLOCKED.

**Unit 159 result:** a bounded uncovered public-helper test target was identified without duplicating M135–M158 or selecting unresolved manifest policy. Next Unit 160: continue exact-head inventory.
