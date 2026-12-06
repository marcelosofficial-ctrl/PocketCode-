# Unit 65 — active report-manifest digest validation edge-case audit

**Scope:** Source-only inspection of active formatter and report tests against the deterministic T8 specification. No formatter/test execution, rendered-byte capture, golden fixture or code change.

## Pinned active inputs

- Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
- Audited HEAD: `75cd8c87efcf67d1a0864ae6c53c7ebf20601ee0`
- `scripts/report_contract.py`: blob `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`
- `scripts/test_report_contract.py`: blob `94769a987c4981e20f423b400e01b3eeae8dde78`
- `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`: blob `a6ba9d4814c175de35547305ac3a82035aceabdc`

## Active formatter behavior

`format_report` reads `request_manifest_sha256` from the caller-supplied mapping:

1. Missing key returns `None`; explicit `None` also maps to `unknown`.
2. Empty string maps to `unknown`.
3. A string matching exactly 64 lowercase ASCII hexadecimal characters is displayed.
4. Every other ordinary value maps to `invalid`: uppercase hex, wrong length, non-hex characters, surrounding/embedded whitespace or newlines, and non-string values.

The compiled pattern is `^[0-9a-f]{64}$` and the code applies `fullmatch`. Validation is lexical only: the formatter neither computes SHA-256 nor proves that the supplied digest belongs to source bytes, a receipt, an attempt or published report bytes. The line remains additive under the `Report format: 1` label.

## Test coverage matrix

The active test file contains 14 test methods by static inspection; two are manifest-specific:

| Input class / behavior | Active assertion |
|---|---|
| Valid lowercase 64-hex digest | **Covered:** `test_report_shows_manifest_digest_and_never_source_text` uses `"ab" * 32`. |
| Missing mapping key | **Covered:** `test_missing_manifest_is_unknown_and_bad_digest_is_not_echoed` asserts `unknown`. |
| Malformed source-like string | **Covered:** same test asserts `invalid` and that the supplied secret-like text is not echoed. |
| Explicit `None` | **Not separately covered** (source branch shares the `unknown` result). |
| Empty string | **Not covered** (`unknown` branch). |
| Uppercase 64-hex | **Not covered** (case-sensitive pattern rejects it). |
| 63/65-character or other wrong-length strings | **Not separately covered**. |
| Correct-length string containing a non-hex character | **Not separately covered**. |
| Leading/trailing whitespace, embedded whitespace or newline | **Not separately covered**; full-string validation rejects them. |
| Non-string values (e.g. integer, boolean, bytes, list or mapping) | **Not covered**; source maps them to `invalid`, except `None` which maps to `unknown`. |

The valid test establishes one representative accepted value, not all digest boundaries. The malformed test establishes one rejected string and non-echo behavior for that value, not every invalid type/shape. No parameterized edge-class matrix is present. This is a static source/test inventory, not a test result.

## T8 specification reconciliation

The T8 active crosswalk previously summarized report coverage as verdict, simulated labeling, escaping and bounds without naming the new manifest-specific assertions. Updated that row to record the actual valid/absent/malformed examples and the untested edge classes above. The proposed T8 golden-byte assertion remains distinct: these behavioral tests do not capture or approve exact format-1 bytes, prove consumer compatibility, bind the digest to a receipt or publication, or establish clipboard/receiver evidence.

## Disposition

- Digest validation is a lowercase-hex lexical gate over untrusted caller input, not a cryptographic provenance check.
- Explicit `None`, empty string, uppercase, malformed length/character, whitespace/newline and non-string branches remain without dedicated assertions.
- No recommendation to alter formatter behavior or add tests is made in this source-only unit; owner-approved contract decisions and separate authorization still govern future implementation or execution.
- D-INT-04 A/B/C remain unselected; T7 BLOCKED; exact T8 rendered bytes NOT CAPTURED; T8 golden acceptance BLOCKED pending owner-approved compatibility target.
- No code/tests/workflows/issues/PRs changed. Formatter/tests, CI, device and host NOT RUN. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.
