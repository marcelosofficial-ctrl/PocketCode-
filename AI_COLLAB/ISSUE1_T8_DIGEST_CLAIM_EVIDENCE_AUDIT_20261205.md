# Unit 68 — T8 digest claim evidence audit

**Scope:** Reconcile digest-related T8 claims across the active formatter, active report tests and deterministic test specification. Source-only inspection; no formatter/test execution, output rendering, golden fixture or implementation change.

## Audited revisions

- Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
- HEAD: `bc71eb43ccd6311c4a78753d01584ef917ec8ddf`
- Formatter `scripts/report_contract.py`: blob `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`
- Tests `scripts/test_report_contract.py`: blob `94769a987c4981e20f423b400e01b3eeae8dde78`
- T8 specification: blob `ee26222a42e6e9177f927bd56365397a85b03099`

These active blobs match the pins recorded by the prior edge-case audit; this review found no intervening source/test change.

## Evidence ledger

| Claim | Evidence class | What is established |
|---|---|---|
| A valid digest is displayed | **Test assertion** | `test_report_shows_manifest_digest_and_never_source_text` supplies `"ab" * 32` and asserts the rendered line contains it. |
| Missing digest is `unknown` | **Test assertion** | `test_missing_manifest_is_unknown_and_bad_digest_is_not_echoed` omits the mapping key and asserts `Request manifest: unknown`. |
| Malformed digest is `invalid` and not echoed | **Test assertion** | The same test supplies one source-like string and asserts `invalid` plus non-echo. |
| Explicit `None` and empty string become `unknown` | **Source-derived** | `format_report` reads the caller mapping with `.get`; its None/empty branch selects `unknown`. Neither value has a separate assertion. |
| Other ordinary malformed/non-string values become `invalid` | **Source-derived** | Values outside the None/empty branch and accepted string branch select `invalid`. Uppercase, wrong length, non-hex, whitespace/newline and non-string classes are not separately asserted. |
| Accepted form is lowercase 64-character hexadecimal | **Source-derived + one representative test** | `_SHA256` is `^[0-9a-f]{64}$`; `fullmatch` is applied. The test demonstrates one representative value, not the complete boundary matrix. |
| Digest identifies source, attempt, receipt or published bytes | **Not established** | Formatter accepts caller-supplied mapping data; it neither computes SHA-256 nor verifies provenance/binding. |
| Exact format-1 output is stable/compatible | **Golden-byte evidence absent** | Tests inspect selected substrings and bounds, not a complete byte-for-byte expected report. No captured rendered bytes or approved golden target exists. |

## Source-level effect on T8

The formatter emits `Request manifest: {manifest}` after the existing `Report format: 1` line. This is an additive field while the format label remains 1. Static source inspection identifies the output structure change, but it is not a captured output artifact and cannot establish consumer compatibility. Historical formatter pins record an earlier source snapshot; they are not golden report bytes.

The deterministic T8 row now distinguishes actual digest assertions, additional source-derived branches, lexical-only validation and absent golden-byte evidence. The three test assertions must not be described as comprehensive edge coverage, digest provenance or format-1 compatibility proof.

## Disposition and gates

- Test evidence: three representative digest assertions only; no dedicated assertions for None, empty, uppercase, wrong length, non-hex, whitespace/newline or non-string classes.
- Source evidence: lowercase 64-hex lexical check; None/empty -> `unknown`; other ordinary invalid values -> `invalid`; no digest computation or provenance binding.
- Golden evidence: exact rendered bytes NOT CAPTURED; golden acceptance BLOCKED pending owner-approved compatibility target.
- D-INT-04 A/B/C remain unselected; T7 BLOCKED; no format, migration, payload, key, acknowledgement, verdict or acceptance policy selected.
- Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. No code/tests/workflows/issues/PRs changed. Formatter/tests, CI, device and host NOT RUN.
- Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.
