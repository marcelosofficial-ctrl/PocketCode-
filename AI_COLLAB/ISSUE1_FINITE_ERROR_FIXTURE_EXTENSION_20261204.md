# Issue #1 — finite syntax and runtime error fixture extension

**Updated:** 2026-12-04  
**Status:** DESK SPECIFICATION ONLY — NOT AUTHORIZATION OR EXECUTION EVIDENCE.

## Purpose

The frozen CSV task in `PRODUCT_FIXED_TASK_COMPARISON_WORKSHEET_20261028.md` already covers a successful run and a malformed-input failure. The malformed-header case is a data-validation error raised by otherwise valid Python; it is not a Python syntax error and should not be counted as a runtime-exception fixture. This note defines two separate, harmless, finite cases so Issue #1 can distinguish parse-time rejection from an exception raised after execution begins.

Do not edit, regenerate, or replace the canonical `main.py`, success CSV, malformed CSV, or their recorded SHA-256. These are additive diagnostic fixtures and must be stored separately from the frozen task. This document does not authorize running them.

## Fixture A — syntax error

Suggested exact source, saved as `syntax_error.py` in a fresh disposable workspace:

```python
def fixture_entry(:
    return "unreachable"
```

Expected observations:
- The interpreter reports a syntax/parse error and identifies the source location when that information is exposed.
- The program body does not begin executing.
- No output file is created.
- A trustworthy process exit status, if exposed by the candidate, is non-zero. If no process status is exposed, record `UNAVAILABLE`; do not infer it from the displayed error.
- Record the runtime's exact exception class/message and line/column fields as observed. Do not require identical wording across Python versions.

This case tests whether the candidate distinguishes source parsing from execution and presents useful diagnostics. It does not test hostile input, parser resource limits, or sandboxing.

## Fixture B — runtime exception

Suggested exact source, saved as `runtime_exception.py` in a separate fresh disposable workspace:

```python
def fixture_entry():
    raise ValueError("PocketCode finite runtime-error fixture")


fixture_entry()
```

Expected observations:
- Parsing succeeds and execution begins.
- The interpreter reports a `ValueError` with the exact fixture message.
- No output file is created and no external side effect is attempted.
- A trustworthy process exit status, if exposed, is non-zero; otherwise record `UNAVAILABLE`.
- Capture traceback availability and useful source location separately from exception identity.

Compare exception class and fixture message, not the complete traceback string: file paths, wrapper frames, line numbers and formatting may legitimately differ by host/runtime version. If the app suppresses or transforms the exception, preserve the raw visible evidence and classify the result as partial or inconclusive rather than reconstructing a traceback.

## Isolation and run protocol

1. Run only after the owner explicitly authorizes the exact device, app/build and finite fixture scope.
2. Use a new empty workspace for each fixture and each candidate. Never reuse the success or malformed-header workspace.
3. Verify the source bytes supplied to the candidate; record a digest when the app exposes the bytes. If exact bytes cannot be verified, say so.
4. Submit each fixture once. No automatic retry, AI rewrite, wrapper substitution or silent rerun.
5. Capture app/runtime identity, setup steps, elapsed time, visible state, stdout, stderr, exception class/message, source location, actual exit status or `UNAVAILABLE`, workspace file inventory and cleanup observations.
6. Keep syntax failure, runtime exception, malformed CSV, infrastructure error and bridge/UI error as separate categories.
7. Do not run timeout, cancellation, output-flood, filesystem, network, secret, subprocess, traversal or resource-exhaustion probes in third-party apps. Those remain separately gated and require an externally constrained test boundary.

## Evidence and scoring rules

| Dimension | Syntax fixture | Runtime fixture |
|---|---|---|
| Source accepted by app unchanged | Record exact / UNKNOWN | Record exact / UNKNOWN |
| Failure phase | Parse/compile | Execution |
| Expected diagnostic | SyntaxError or host-equivalent parse diagnostic | ValueError and exact fixture message |
| Program body began | NO | YES |
| Output file | None | None |
| Exit status | Non-zero if genuinely exposed; otherwise UNAVAILABLE | Non-zero if genuinely exposed; otherwise UNAVAILABLE |
| Full traceback | Record if exposed; not required to match across versions | Record if exposed; not required to match across versions |

A candidate receives a positive result only for directly observed fields. Keep app/bridge status, interpreter exception, process exit status, artifact state and cleanup as separate evidence axes. A UI banner alone is not proof of process termination. Missing status is a limitation, not a fabricated failure or success.

These fixtures establish only finite diagnostic behavior. They do not prove timeout/cancellation, output limits, isolation, secret separation, restricted networking, cleanup, durability, report integrity, or actual PocketCode host acceptance.

## Resume state

- Canonical CSV success and malformed-header fixtures: unchanged and still canonical.
- Syntax/runtime fixtures: specified here; NOT RUN.
- Pyodios existing success artifact: preserve; do not rerun or overwrite.
- Native CPython candidate: exact already-available app/build still unconfirmed; NOT RUN.
- Actual PocketCode executable browser/PWA host: not established; NOT RUN.
- Owner authorization for any live device action: not present in this document.

**Decision:** add these as separate finite cases to the future owner-authorized acceptance session. Do not close Issue #1, select a runtime, or claim any additional acceptance from this desk specification.
