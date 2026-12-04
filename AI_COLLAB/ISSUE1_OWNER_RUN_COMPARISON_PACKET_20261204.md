# Issue #1 — owner-run first-run comparison packet

**Updated:** 2026-12-04  
**Status:** PREPARED — NOT AUTHORIZATION TO RUN.  
**Purpose:** Make the first real, synthetic-only comparison repeatable without installing software, creating accounts, paying, uploading private data, or selecting a production runtime.

## 1. Decision and boundaries

Issue #1 asks whether a phone user can run the same small Python task on the strongest two practical local candidates and inspect real evidence. The frozen source and inputs remain in `PRODUCT_FIXED_TASK_COMPARISON_WORKSHEET_20261028.md`; do not copy, regenerate, edit or ask an AI to rewrite them.

Compare two **execution classes**, not marketing claims:

- **Pyodide/WASM local path:** first comparator is the already documented Pyodios iOS app/runtime. A future PocketCode browser/PWA embedding is a separate host surface and is NOT represented by a Pyodios result.
- **Native embedded CPython local path:** a named existing iOS Python app/runtime only if the owner already has access to it and it can accept the unchanged script and CSV without payment or new account. Record the exact app/version. Pyto/Pythonista are candidate examples, not selected products or verified free options.

If the second path is not already available at $0, mark it BLOCKED / NOT RUN. Do not install it, buy it, start a trial, add payment details or substitute a hosted service. Carnets may be recorded as a separate notebook-style comparator only if already available; notebook adaptation is a deviation and cannot be scored as unchanged-script parity unless the exact script is run unchanged.

The browser/PWA Pyodide path is NOT an equivalent live candidate until a real, owner-accessible build exists. Do not score the static Pages prototype or simulated output as execution.

## 2. Authorization gate

This packet is a preparation artifact only. It does not authorize a device test, app installation, script execution, provider request, account creation, upload, deployment, or any change to runtime/stack selection.

Before a live session, the owner must explicitly choose:
- The device and OS/browser build to use.
- Which already-available candidate apps are in scope.
- Whether to run only the harmless success/malformed-input pair or authorize additional bounded diagnostics.
- Whether any app is already installed and available without spend.

If no explicit choice is recorded, all live tests stay NOT RUN. Use only the synthetic fixture. Do not enter credentials, secrets, personal files or real user data.

## 3. Frozen test materials

Use the exact canonical `main.py`, success `items.csv`, and malformed-header `items.csv` in worksheet Section 2A / 8. The source SHA-256 recorded by the worksheet's isolated sanity check is `70c66ad3a0132923cbf3190eb3546093fcc2c61c1bdcbf3b171696e1ae7521e7` (1,939 bytes). Confirm the exact downloaded/copied source against this digest before any attempt; if the candidate cannot preserve the bytes, record the deviation and do not claim identical-source comparison.

Expected success:
- A real file named `summary.json` exists in the candidate's workspace.
- Parsed values exactly: `grand_total` string `10.75`; `line_items` integer `2`; `totals_by_item.notebook` string `7.00`; `totals_by_item.pen` string `3.75`.
- stdout includes `Wrote summary.json`.
- Save/export and read back the actual file where the app supports it. Displayed JSON alone is not file-output proof.

Expected malformed-header behavior:
- Fresh, separate workspace; exact failure CSV omits `unit_price`.
- A useful error identifies the missing required column.
- A trustworthy nonzero process exit is recorded only if the runtime actually exposes one; otherwise `UNAVAILABLE`.
- No valid `summary.json` exists in that workspace.

Never reuse the success workspace for the malformed case. Never let an AI assistant produce substitute output.

## 4. Session setup and evidence capture

For each candidate, record before touching the task:

```text
Session ID:
Date/time and timezone:
Owner authorization reference / scope:
Device model:
OS version/build:
Browser or app name + exact version/build:
Runtime name + exact version/build (or UNKNOWN):
App already installed before session: YES / NO / UNKNOWN
Payment/account required: NO / YES (STOP) / UNKNOWN
Network state and whether network is required:
Execution location: ON-DEVICE / BROWSER-WASM / REMOTE / HOSTED / UNKNOWN
Evidence capture method:
```

Then, for each scenario separately:

1. Start from a new, empty workspace. Record every setup action in order; do not reconstruct the list from memory later.
2. Confirm the exact source and input fixture. Record hashes if the platform exposes the bytes; otherwise state why they are unavailable.
3. Run the unchanged source once. Do not ask an AI to edit it or retry automatically.
4. Capture the visible run state, stdout, stderr, status, actual exit code if exposed, and elapsed time. Keep setup time separate from run time.
5. Inspect the workspace. Record whether `summary.json` was actually created, its exact bytes or full content, byte length and SHA-256 if retrievable.
6. Use the app's ordinary explicit export/save flow if available; read the exported file back and compare bytes/digest. If no export path exists, record that limitation.
7. Repeat from a separate fresh workspace for the malformed-header input; capture error/status and confirm whether any `summary.json` exists.
8. Record the exact report text copied from the app and check every claim against captured evidence. Mark unavailable fields UNKNOWN/UNAVAILABLE; do not infer them.
9. Record cleanup or deletion only when directly observed. A disappearing UI, closed tab, timeout label, or app exit is not proof of process termination or secure deletion.

Do not run multiple attempts concurrently. Do not silently retry, overwrite an artifact, or treat a second run as recovery of the first.

## 5. Safe scope for first session

The initial owner-authorized session should be limited to the two deterministic finite fixtures (success and malformed header). The fixture is a trusted, synthetic, standard-library task; this establishes functional compatibility only.

**Do not run an infinite loop, resource-exhaustion payload, filesystem traversal, network probe, secret-read probe, subprocess/process-tree test, or adversarial code in a third-party app.** Those require a separately designed and authorized containment test in a disposable, externally constrained environment. No such environment is selected or approved.

Specific known caution: existing Pyodios source research documents a 120-second timeout after which code may continue in the background until the Python session is restarted. Therefore:
- A timeout banner is not a termination PASS.
- Do not intentionally trigger a timeout or cancellation test in Pyodios during this first functional session.
- Record timeout/cancellation as NOT RUN / NOT PROVEN for that path until a safe, independently supervised test boundary is available.
- A normal app restart must not be described as proof that every native/renderer process or side effect was terminated.

## 6. Scoring and evidence rules

Use the worksheet's per-path scale: `0` = fails; `1` = partial/workaround; `2` = meets this task; `U` = insufficient evidence. Add a direct observation for every 0/1/2. Never score an unobserved security property as PASS.

Keep separate rows for:
- Exact-source acceptance and success correctness.
- Malformed-input handling and truthful status.
- Real artifact creation and export/read-back.
- Setup friction and time-to-first-result.
- Report provenance and unavailable-field honesty.
- Cost and account prerequisites.
- Timeout, cancellation, resource limits, isolation, secret separation, network restriction and cleanup.

A success-case PASS cannot offset malformed-case failure. A missing trustworthy exit code is a limitation, not automatically a correctness failure. Security properties remain UNKNOWN unless a suitable, separately authorized test establishes them. Do not calculate an overall winner while any critical correctness/evidence dimension is U.

## 7. Cost and source snapshot

This session has a hard $0 ceiling. Do not enter payment information or start free trials that require billing activation. Record app-store price, paid feature gates, account requirements and usage limits as `NOT VERIFIED` unless the owner can inspect an authoritative current listing without installing or committing to anything. A vendor's free-tier statement is not a cost-per-run measurement.

Existing project evidence is source review, not live observation:
- Pyodios source notes describe a local Pyodide/WASM path, fresh Python session on app launch, file import/export and a documented timeout behavior; current device compatibility and exact installed build remain to be recorded.
- Native embedded CPython candidates are not selected; exact app/version, pricing, file workflow and package behavior remain UNKNOWN.
- A Pyodide browser/PWA implementation is a separate host/runtime integration and has not been proven by the existing static preview.

## 8. Per-candidate result sheet

Copy this block once for each candidate and scenario. Keep the original observation notes; do not replace them with a summary.

```text
Candidate / app / exact version:
Scenario: SUCCESS | MALFORMED_HEADER
Evidence class: DIRECT OBSERVATION | SOURCE REVIEW | BLOCKED | NOT RUN
Workspace fresh: YES / NO / UNKNOWN
Source SHA verified: YES / NO / UNAVAILABLE
Input SHA verified: YES / NO / UNAVAILABLE
Setup actions (ordered):
Setup duration:
Run duration:
Actual terminal state:
Actual process exit code / UNAVAILABLE:
stdout:
stderr:
Real summary.json created: YES / NO / UNKNOWN
File byte length / SHA-256:
Parsed values match expected: YES / NO / UNKNOWN
Export/save performed:
Read-back bytes match: YES / NO / UNKNOWN / NOT SUPPORTED
Malformed error identifies unit_price:
summary.json exists after malformed case: YES / NO / UNKNOWN / N/A
Report copied; exact text location:
Claims independently supported:
Network required / observed:
Cost / account prerequisites:
Timeout test: NOT RUN unless separately authorized
Cancellation test: NOT RUN unless separately authorized
Isolation / secrets / egress / cleanup: UNKNOWN unless separately tested
Friction / user observations:
Deviations:
Scenario result: PASS / FAIL / INCONCLUSIVE / BLOCKED / NOT RUN
```

## 9. Decision after the session

Do not select a runtime or close Issue #1 from this first pair alone. Reconcile evidence against the full Issue #1 acceptance list. The first session can establish only basic task correctness, malformed-input behavior, file flow and user friction for the exact tested builds.

Still outstanding after the finite fixture pair: safe timeout and cancellation proof; output-limit enforcement; per-job isolation; secret separation; restricted networking; cleanup; latency/failure behavior under interruption; current cost/retention/provider limits; and whether a structured report improves the next AI correction. These require separately scoped evidence and may remain NOT RUN.

**Current status: PREPARED / NOT RUN.** No candidate passed. No app was installed, no code was executed in a mobile app/browser, no account or payment was created, no private data uploaded, no hosted service called, no runtime selected, and no product implementation authorized.
