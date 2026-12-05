# Issue #1 — T8 format-1 source baseline inventory

**Date:** 2026-12-04  
**Status:** Read-only source inventory at a pinned branch revision. Exact rendered bytes NOT CAPTURED; normative golden assertions BLOCKED.  
**Purpose:** Preserve the formatter behavior observed at the pinned historical source revision. This is not a current-branch output capture, owner-approved compatibility target, golden fixture, test authorization, or format migration.

## 1. Immutable source pins

The inspected branch was `pocketcode-ai-workflow-director-research-2026-10-28` at commit:

`1b0e8fa422a290a62989d60bfeb610ec8a788d4b`

| Source | Blob SHA at pinned commit | Bytes |
|---|---|---:|
| `scripts/report_contract.py` | `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817` | 6,096 |
| `scripts/test_report_contract.py` | `85109f056009d65a274e9306deb39b68e1fefbd2` | 3,331 |
| T8 specification | `c7be681385f542255b292805f6d080170c784b7d` | 9,125 |

These are Git tree/blob identities, not a claim that the formatter was executed. Any future baseline must retain this commit and both blob SHAs; a moving branch name alone is insufficient.

## 2. Source-observed format-1 surface

At the pinned historical revision, the formatter was a pure helper over caller-supplied mappings; its module docstring explicitly says it does not execute submitted code or verify input trustworthiness.

- Header: `POCKETCODE RUN REPORT`, followed by `Report format: 1`.
- Simulated inputs add `SIMULATED EXAMPLE — NOT AN EXECUTION` and force the displayed verdict to `INCOMPLETE`.
- Fixed metadata order: Run ID, Verdict, Execution status, Runtime, Exit code, Duration, Evidence source and Task summary.
- Checks follow under `CHECKS (provenance must be explicit)`; each rendered check has status, name, provenance and detail.
- Stdout and stderr are separate sections. Missing values render as `unavailable`; empty strings render as `(empty)`. Source truncation flags can append an output-truncated marker.
- Output files render name and nonnegative integer byte size, or `unknown` for invalid/missing sizes.
- The report ends with truncation flags and uncertainty/notes.
- The final report is joined with LF (`\n`) separators. A report exceeding the character limit is cut and receives `[REPORT TRUNCATED TO SIZE LIMIT]`.

At the pinned formatter revision, the implementation uses character-count bounds: field 2,000; stdout/stderr 4,000; checks 100; files 50; report 12,000. These are not UTF-8 byte limits. `_safe_text` escapes CR/LF/TAB, replaces other non-printable characters with `?`, and appends a field-truncation marker when needed. The report formatter accepts arbitrary caller mappings and does not bind rendered bytes, byte length or digest to a receipt/publication identity.

Verdict precedence observed in `classify_verdict`: nonzero integer exit or `program_failed` yields FAIL; succeeded plus integer zero yields PASS; otherwise INCOMPLETE. Booleans are excluded from integer exit-code handling. The formatter normalizes unknown statuses to `unknown`; simulated reports override classification to INCOMPLETE.

## 3. Existing test inventory (source inspection only)

The pinned historical test file contains seven verdict tests and four report-rendering tests:

- PASS requires succeeded plus zero exit; nonzero exit and program_failed produce FAIL.
- Missing exit, nonterminal/uncertain states and boolean exit codes remain INCOMPLETE.
- Simulated reports are explicit and never PASS.
- Missing and empty output are distinguished.
- Newlines in user fields cannot forge a new report line.
- A program-reported failed check remains visible even when process verdict is PASS.
- Output/report bounds and check-list truncation are asserted.

These are existing source-level assertions. No test was run for this inventory, and no claim is made about current CI coverage.

## 4. Fixture dimensions for a future owner-approved golden baseline

A future exact-byte fixture set should identify, at minimum:

1. A non-simulated success with explicit run/runtime/task metadata and zero exit.
2. A nonzero exit and a separate `program_failed` case.
3. Timeout, cancellation, rejection and infrastructure-failure states with no trusted exit.
4. Missing exit, unknown status, simulated input, and bool-as-exit input.
5. Empty versus unavailable stdout/stderr; CR/LF/TAB and non-printable text.
6. Field, output, check-count, file-count and total-report truncation boundaries.
7. Checks with program-reported failure and files with valid, missing and invalid sizes.
8. Unicode text that distinguishes character-count from UTF-8 byte-count behavior.

For each vector, the future fixture must pin the exact input mapping, expected Unicode string, UTF-8 byte sequence/length and SHA-256, line-ending convention, formatter source commit/blob, and compatibility target. No values in this list are normative expected outputs.

## 5. T8 gate and safe next step

**Source inventory:** completed at the pinned revision above.  
**Exact rendered baseline bytes:** NOT CAPTURED / NOT RUN.  
**Normative golden assertions:** BLOCKED pending owner approval of the compatibility target and representative input mappings.  
**Formatter edits or format migration:** NOT AUTHORIZED.

The safe next step is to obtain the owner's explicit format-1 compatibility target and fixture selection. Once authorized, capture exact output bytes from the pinned source in a controlled, reproducible way, review the vectors, and only then seek separate authorization for golden-test edits or execution. Do not infer approval from this source inventory.

No source, test, workflow, report format, canonical ID, PR or acceptance criterion changed. No tests/CI/device actions, installation, account, workload, deployment or spend occurred. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13; keep Issue #1 OPEN and C0 BLOCKED / INCOMPLETE.
