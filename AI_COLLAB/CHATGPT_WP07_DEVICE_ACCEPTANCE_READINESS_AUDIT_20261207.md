# WP-07 — device workflow and canonical acceptance readiness audit

**Unit:** 128  
**Date:** 2026-12-07  
**Branch/HEAD audited:** `pocketcode-ai-workflow-director-research-2026-10-28` / `774a7fe6fa9262a180c39172823fa2546713102b`  
**Disposition:** source and evidence readiness only. No device, browser, build, runtime, deployment or test action was performed.

## Executive finding

WP-07 is **BLOCKED for device/canonical acceptance**. The repository has a detailed device runbook and canonical LOOP/CASE definitions, but no current PocketCode executable host to exercise. The current Slice 1 page is a metadata-only static intake preview with Run disabled; it cannot produce execution evidence. The only existing owner-reported device observation found is partial third-party Pyodios evidence: a correct `summary.json` artifact alongside an unresolved Editor `PythonError`. It is not a PocketCode run and the full run remains INCONCLUSIVE. Preserve that project; do not rerun or overwrite it.

No source evidence supports promoting any LOOP/CASE to product VERIFIED. Some UI/source requirements have source coverage; actual browser/device interaction remains NOT RUN. Issue #1 remains OPEN with seven unchecked criteria.

## Evidence classes and exact pins

| Source | Blob | What it supports |
|---|---|---|
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | Canonical unchanged LOOP-01..14 and CASE-01..16 meanings; proposal, not run evidence |
| `AI_COLLAB/PHONE_DEVICE_VALIDATION_RUNBOOK_20261112.md` | `8d826d9e242c545533ce12912c35ce2541ac8d89` | Device-context inventory, safe observation protocol, future host acceptance steps; all relevant contexts NOT RUN or host-blocked |
| `AI_COLLAB/CANONICAL_ACCEPTANCE_TRACEABILITY_20261029.md` | `d236962b3a58b98e96fad22ef5c2c23a7a61d54b` | Case-by-case minimum evidence and local-comparator limitations |
| `AI_COLLAB/STAGED_ACCEPTANCE_GATES_20261029.md` | `6898d2af55b70ba950c64b1e350250670fe6c170` | Gate 0–3 order; smoke tests cannot stand in for product/service acceptance |
| `AI_COLLAB/PYODIOS_DEVICE_BASELINE_AND_HANDS_ON_PROTOCOL_20261106.md` | `4d4585cd29ef529c423d65ffcca29afdb4b798df` | Owner-reported partial third-party iPhone evidence and preservation rule |
| `AI_COLLAB/ISSUE1_ACCEPTANCE_GAP_AND_EVIDENCE_CROSSWALK_20261204.md` | `ad96a6b2d7f0ccbb3a9afb6e735059f2aca51188` | Corrected Pyodios classification, absent native comparator and actual PocketCode host |
| `AI_COLLAB/ISSUE1_EXECUTABLE_HOST_SOURCE_AUDIT_20261204.md` | `75b23d57142bc9e4dce1211c5a1d441771bb2802` | Prior exact-tree host audit; current branch still contains only prototype/model/test paths listed below |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | Current branch static preview source; no executable host inferred |

The current tree also contains `scripts/check_mobile_prototype.py` (`c001976cca4e243d762e4fc3274d3f0cc6556890`) and `scripts/test_check_mobile_prototype.py` (`47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`). These are static source-checker/test files, not browser automation or device tests. Other Python modules under `scripts/` are in-memory contract/reference models and unit tests, not an execution host or native adapter. No Actions run or test execution was inspected or initiated for this unit.

## LOOP-01..14 readiness classification

| ID | Current evidence class | Device/canonical gap |
|---|---|---|
| LOOP-01 phone-first input | SOURCE-COVERED for Slice 1 metadata-only draft/file chooser; no real browser/device observation | Actual phone interaction, import usability and platform context NOT RUN; selected file contents are intentionally not read |
| LOOP-02 honest lifecycle | SOURCE-COVERED static simulation/disclosure and disabled Run boundary | No real lifecycle; device rendering and simulation distinction NOT RUN |
| LOOP-03 trusted PASS | DESIGN-ONLY / NOT RUN | No executable host, trusted terminal completion or exit-0 evidence |
| LOOP-04 program vs infrastructure failure | DESIGN-ONLY / NOT RUN | No syntax/runtime fixture executed on PocketCode; no real diagnostic/terminal provenance |
| LOOP-05 incomplete/timeout/cancel | DESIGN-ONLY / NOT RUN | No trusted cancellation, timeout or termination evidence; UI timer/action alone insufficient |
| LOOP-06 structured checks | DESIGN-ONLY / MODEL SUPPORT only | No real run report or independently validated checks |
| LOOP-07 diagnostics | MODEL/SOURCE-COVERED fields only | No actual bounded stdout/stderr, duration, exit status, truncation or device capture |
| LOOP-08 copy handoff | SOURCE-COVERED generic sample and explicit copy/select paths | Browser clipboard permission/fallback, paste to another app and device accessibility NOT RUN |
| LOOP-09 correction/rerun | DESIGN-ONLY / NOT RUN | No real prior-result preservation, distinct attempts or corrected rerun |
| LOOP-10 output files | DESIGN-ONLY / NOT RUN | No generated PocketCode artifact, verified bytes, export/download or device read-back |
| LOOP-11 report privacy | SOURCE/MODEL DESIGN only | No real report with mixed sensitive/unrelated data or observed copy boundary |
| LOOP-12 isolation | DESIGN-ONLY / UNKNOWN | No executable disposable boundary, externally enforced limits, egress denial or cleanup evidence |
| LOOP-13 automation honesty | SOURCE-COVERED disclosure and no clipboard polling in Slice 1 | Actual platform/browser behavior NOT RUN; no claim of cross-app/background automation permitted |
| LOOP-14 zero-cost gate | GOVERNANCE/DOCUMENTED only | No workload/provider selected or run; current candidate pricing and live service limits unverified |

Source coverage is not runtime behavior. Even where Slice 1 source guards are strong, no device/browser/keyboard/screen-reader/CI validation is implied.

## CASE-01..16 readiness classification

| ID | Scenario | Current evidence / missing acceptance proof |
|---|---|---|
| CASE-01 | Valid script | FIXTURE/DESIGN ONLY for PocketCode; no host execution or trusted exit 0 |
| CASE-02 | Syntax error | DESIGN ONLY; no real diagnostic or confirmed program-failure evidence |
| CASE-03 | Runtime exception after partial output | DESIGN ONLY; no actual partial output, traceback or terminal evidence |
| CASE-04 | Deadline/infinite loop | INCOMPLETE / timed_out remains canonical; no trusted enforcement/termination evidence; NOT RUN |
| CASE-05 | Active cancellation | DESIGN ONLY; no request/result/termination confirmation or UNKNOWN observation |
| CASE-06 | Worker/provider failure | DESIGN ONLY; no real infrastructure-failure evidence; no fabricated exit code allowed |
| CASE-07 | Output cap | DESIGN ONLY; no configured/enforced cap, observed truncation or limit-caused termination distinction |
| CASE-08 | Missing/unsafe input | Slice 1 validates filename extension/metadata only; no execution-path rejection or path-security acceptance |
| CASE-09 | Exit 0 plus failed script check | DESIGN ONLY; no real run separating process verdict from script-reported check |
| CASE-10 | “PASS” text plus nonzero exit | DESIGN ONLY; no real contradictory-output/exit evidence |
| CASE-11 | Disconnect while run continues | DESIGN ONLY; no authoritative same-run reconnect/recovery; remote-only gate |
| CASE-12 | Copy after failure/incomplete | Generic sample copy is SOURCE-COVERED, not a real failure report; no uncertainty/diagnostic/truncation device evidence |
| CASE-13 | Retry after ambiguous response | MODEL/DESIGN support only; no network dispatch/idempotency/reconnect boundary |
| CASE-14 | Unsafe/oversized output artifact | MODEL/DESIGN support only; no real store/path/size rejection or download proof |
| CASE-15 | Egress/secrets attempt | DESIGN ONLY / UNKNOWN; no externally enforced egress or secret-separation proof |
| CASE-16 | Out-of-order runs | MODEL/DESIGN support only; no real concurrent executions and correctly bound reports/artifacts |

### Existing Pyodios evidence — preserve without promotion

The owner-reported Pyodios 1.1.0 Build 7 / Pyodide 314.0.5 / Python 3.14.2 session produced an inspected `summary.json` matching the frozen success oracle. The Editor showed `[Bridge/executePython] PythonError`; Error Log exposed only `Editor: PythonError`. Therefore artifact-level functional success is directly observed by owner report, but full run outcome is INCONCLUSIVE. Saved-exception probe, malformed fresh-project case, trusted exit status, export/read-back byte equality, relaunch persistence, timeout/cancellation, isolation and PocketCode acceptance remain NOT RUN/UNKNOWN. The runbook's Console probe is an owner/device action; this audit does not perform or authorize it.

## Canonical device workflow and prerequisites

1. **Boundary inventory first:** exact device model/OS build, browser/app version, install context (Safari tab, Home Screen app, WKWebView, Android Chrome/PWA/WebView), exact URL/origin, network state and local timestamps. These contexts are not interchangeable. Current runbook marks them NOT RUN; WKWebView/Android WebView are BLOCKED without a real host.
2. **Preserve state and privacy:** synthetic inputs only; do not clear site data, reinstall/update, change settings/permissions/network, overwrite the Pyodios success project, or upload private source/tokens to the shared Pages origin.
3. **Host prerequisite:** an owner-approved, $0, accessible PocketCode executable host/build and explicit finite-action authorization. Current branch has static `prototypes/mobile-runner/index.html`, static checker/tests and model modules only; no app entrypoint, service worker, web manifest, API/server, worker launcher, runtime adapter or native project was found in the audited tree.
4. **Capture per attempt:** canonical test ID, exact fixture/hash, expected vs observed output, PASS/FAIL/BLOCKED/NOT RUN, build/source SHA, device/OS/browser/app versions, install context, timestamps, network, exact steps, redacted raw output/screenshots, missing evidence and provenance class. Separate owner observation, source/model test, adapter test, device test and canonical acceptance.
5. **Run only after prerequisites:** use fresh isolated workspaces for distinct fixtures; preserve raw outputs and artifacts; do not reconstruct interrupted results; distinguish script exit, host lifecycle, worker termination acknowledgement, broader cleanup and client receipt. No infinite-loop, resource-exhaustion, secret or network probes in a third-party app.
6. **Exit discipline:** smoke-test pass applies only to that comparator/workflow. It does not close LOOP/CASE product acceptance, isolation, hosted execution or Issue #1. A real PocketCode host plus separately authorized controlled safety boundary is required for those claims.

## Blockers and next safe sequence

- WP-07 remains **BLOCKED** for device acceptance until an actual PocketCode execution host/build and approved test boundary exist. No architecture/runtime/provider/storage/transport choice is made here.
- Preserve D-005/D-006 $0, D-004 owner gate, D-INT-04 OPEN, T7 BLOCKED, T8 rendered bytes NOT CAPTURED and golden acceptance BLOCKED.
- Keep LOOP-01..14 and CASE-01..16 unchanged. CASE-04 remains INCOMPLETE / timed_out. No ID is added or redefined.
- Next safe work is a source-only readiness/dependency audit of any newly authorized host or canonical test packet; otherwise preserve the blocker and do not manufacture device evidence.

**Non-actions:** no code/test run, CI, browser/device interaction, installation, deployment, Pages request, provider workload, spend or PR change. Issue #1 remains OPEN; all seven acceptance criteria remain unchecked.
