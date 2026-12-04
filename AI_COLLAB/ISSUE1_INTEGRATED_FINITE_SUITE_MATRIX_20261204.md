# Issue #1 — integrated finite-suite run matrix

**Updated:** 2026-12-04  
**Status:** DESK-ONLY SESSION AID. No fixture execution or device authorization.

## Purpose and relationship

Use this matrix to combine the frozen CSV task with the two additive error fixtures into one repeatable finite diagnostic suite. It supplements (does not replace) `ISSUE1_OWNER_RUN_COMPARISON_PACKET_20261204.md` and `ISSUE1_FINITE_ERROR_FIXTURE_EXTENSION_20261204.md`. The canonical task source and CSV inputs remain in `PRODUCT_FIXED_TASK_COMPARISON_WORKSHEET_20261028.md`; preserve their recorded source digest. This document creates no new acceptance IDs and does not close Issue #1.

## Four-case suite

| Case | Exact input | Required observation | Artifact expectation |
|---|---|---|---|
| S — success | Frozen `main.py` + success `items.csv` | Expected confirmation; parse actual JSON and compare every oracle value | Fresh `summary.json` exists; export/read-back checked separately |
| M — malformed data | Same frozen `main.py` + malformed-header `items.csv` | Error identifies missing `unit_price`; distinguish script error from host/bridge error | No `summary.json` in the fresh workspace |
| P — parse failure | Exact `syntax_error.py` from fixture extension | Parse/compile diagnostic; program body never starts | No output file |
| R — runtime exception | Exact `runtime_exception.py` from fixture extension | `ValueError` and exact fixture message; execution did begin | No output file |

S and M use the canonical source unchanged. P and R are separate diagnostic programs, not edits to `main.py`. Do not adapt source silently. If an app cannot accept a script unchanged, record that as a candidate limitation and preserve any wrapper separately.

## Candidate/workspace protocol

- A fully authorized new comparison uses four distinct empty workspaces per candidate, one per case. Never carry files between cases or candidates.
- Never reuse the pre-existing Pyodios success workspace or overwrite its `summary.json`. Its owner-reported oracle-matching artifact and unresolved Editor `PythonError` remain separate historical evidence. If a new S attempt is authorized, use a newly named project and preserve the old one unchanged.
- The first potential Pyodios action remains the previously documented read-only saved-exception probe; perform it only if separately authorized. Do not treat that probe as one of the four script cases.
- A native candidate is eligible only after the owner confirms the exact app/build is already installed and usable at $0. Otherwise record the entire candidate BLOCKED / NOT RUN.
- Submit each case once. No auto-retry, AI rewrite, package install, network access, account, trial, paid feature, private file, hosted service or deployment.
- Timeout, cancellation, output-flood, isolation, secret, egress, filesystem traversal, subprocess and resource-exhaustion tests are excluded. They require a separately authorized and externally constrained test boundary.

## Evidence fields — record per case, not once per app

```text
Candidate / exact app-build / device-OS:
Case: S | M | P | R
Fresh empty workspace: YES / NO / UNKNOWN
Exact source and input verified: YES / NO / UNAVAILABLE
Wrapper/adaptation (if any):
Observed phase: HOST-SETUP | PARSE | EXECUTION | UNKNOWN
Raw visible status / diagnostic:
stdout:
stderr:
Exception class and exact message:
Source location (as exposed):
Actual process exit status: VALUE | UNAVAILABLE | UNKNOWN
Expected artifact present: YES / NO / UNKNOWN / N/A
Artifact bytes/hash and read-back (if applicable):
Bridge/UI status (separate from interpreter result):
Elapsed time (if reliably measured):
Cleanup observation:
Evidence provenance: OWNER-OBSERVED | CHATGPT-OBSERVED | DOCUMENTED | UNKNOWN
Case result: PASS | FAIL | INCONCLUSIVE | BLOCKED | NOT RUN
```

Do not collapse the interpreter exception, app/bridge status, process exit status, artifact state and cleanup into one PASS/FAIL. Missing exit status is `UNAVAILABLE`; a UI timeout or Stop action is not proof of termination. For P and R, compare exception class/message and failure phase, not full traceback formatting across Python versions.

## Session completion and decision boundary

The four-case matrix covers only basic finite correctness and diagnostics. It does not prove hard deadlines, cancellation, bounded output, isolation, secret separation, restricted networking, cleanup, durability, report integrity or actual PocketCode host acceptance. Capture file export/read-back as a distinct observation, not an inference from the in-app file list.

Issue #1 stays OPEN until both candidate identity and evidence are adequate for the same authorized suite, the other acceptance criteria have their own evidence, cost assumptions are current, and the actual PocketCode product workflow is demonstrated. Pyodios is a third-party comparator; static Pages is simulation, not the PocketCode execution host. No runtime selection follows from this matrix.
