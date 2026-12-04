# First-run backend comparison: browser Pyodide/WASM vs native embedded CPython

**Date:** 2026-12-03  
**Status:** Bounded desk comparison complete; hands-on backend comparison NOT RUN.  
**Scope:** Compare two plausible phone-first, $0 execution paths against the same frozen PocketCode CSV-to-JSON task and its acceptance matrix. This is evidence triage, not a vendor selection or implementation authorization.

## Executive result

The two strongest local/on-device candidates for a no-host, no-spend first-run experiment are:

1. **Browser-local Pyodide/WASM**, embedded in a phone browser/PWA.
2. **Native embedded CPython**, represented by the existing iOS local-runner class (for example, Pyto/Pythonista-style embedded interpreters), not a selected vendor or a claim that PocketCode has such a runtime.

Neither candidate is proven to meet the first-run acceptance criteria. Pyodide/WASM is the more directly aligned research baseline because PocketCode already treats Pyodide as its runtime baseline and has version-specific worker/control-channel research. Native embedded CPython is the necessary comparison control because it may offer broader CPython/package compatibility, but its app-process execution does not itself provide hostile-code isolation. This comparison does not justify a runtime decision.

**No candidate receives a PASS.** The same test matrix is applied to both; unobserved behavior remains UNKNOWN / NOT RUN. The frozen fixture's isolated harness sanity check is not counted as a backend run.

## Fixed comparison protocol

Both candidates are evaluated against the exact canonical fixture in `PRODUCT_FIXED_TASK_COMPARISON_WORKSHEET_20261028.md`:

- Exact unchanged `main.py` source and UTF-8/LF `items.csv` input in a fresh workspace.
- Success: create a real `summary.json` with grand total `10.75`, two line items, and exact decimal item totals; report `Wrote summary.json`.
- Failure: remove the required `unit_price` header; return a useful error, non-success process status where genuinely exposed, and no misleading `summary.json`.
- Apply the same lifecycle and safety checks: timeout, cancellation, bounded output, file output/export, per-run isolation, secret separation, restricted networking, cleanup, latency/failure behavior, retention and limits.
- Record app/runtime/browser versions, exact test conditions and evidence provenance. Do not substitute a rewritten task or infer a result from UI text.

The fixture logic was sanity-checked in an isolated Python 3.13.5 Linux x86_64 harness (success exit 0; malformed-header exit 2; expected output values; no malformed-case output file). That is **fixture verification only**: it did not exercise either candidate, a phone, browser, app, worker, export path or security boundary.

## Same-suite comparison

| Test / property | Browser-local Pyodide/WASM | Native embedded CPython |
|---|---|---|
| Exact unchanged script + CSV accepted | NOT RUN on target browser/PWA | NOT RUN in a named app/runtime |
| Success output and real `summary.json` bytes | NOT RUN | NOT RUN |
| Malformed header; useful stderr/error; no output artifact | NOT RUN | NOT RUN |
| Trustworthy process/exit status | UNKNOWN; wrapper/runner observation must be distinguished from OS process exit | UNKNOWN; embedded interpreter may not expose a separate process exit |
| Wall-clock timeout enforced outside guest code | NOT PROVEN; worker termination is not an OS-process supervisor | NOT PROVEN; app-process execution is not an independent process boundary |
| User cancellation and truthful terminal state | NOT RUN; worker disappearance must remain unresolved unless supported by trusted evidence | NOT RUN; stop behavior and app lifecycle need direct verification |
| Output limits | NOT RUN; must be enforced by trusted host/wrapper, not guest cooperation | NOT RUN; must be enforced by trusted host/runtime boundary |
| Generated-file creation and exact export | NOT RUN on target path | NOT RUN in a named app/runtime |
| Per-job isolation | NOT PROVEN; a worker improves responsiveness but is not a hostile-code sandbox | NOT PROVEN; embedded interpreter runs within its containing app security domain |
| Secret separation / restricted egress | NOT PROVEN; Pyodide/WASM must not be described as an externally constrained hostile-code boundary | NOT PROVEN; app sandboxing is not isolation from the app's own embedded code |
| Cleanup / termination proof | NOT RUN; worker termination proves a termination request/invocation at most, not OS child teardown | NOT RUN; app-process cleanup and interruption need observation |
| Latency, failure behavior, retention and limits | NOT RUN on a target device; no timing or retention claim | NOT RUN on a target device; no timing or retention claim |
| Cost | Potential $0 local/browser path; hosting, bandwidth, device compatibility and operating cost still require validation | Potential $0 local path only if a suitable existing app/runtime is already available; app pricing and feature availability are not verified here |
| Current evidence strength | Version-pinned Pyodide docs and existing worker threat research; PocketCode device behavior UNKNOWN | Public iOS runner descriptions and platform constraints; no named-version hands-on observation |

## Evidence-backed interpretation

### Browser-local Pyodide/WASM

- **VERIFIED (documentation/source research):** Pyodide 0.?? is not asserted here; the prior worker-control research specifically examined Pyodide **0.??** — use the exact version in that source rather than assuming a current deployment version. The project records the owner's earlier Pyodios device report as Pyodide 314.0.5, but current deployed runtime identity is UNKNOWN.
- **VERIFIED (project baseline):** PocketCode's documented runtime baseline is Pyodide, with browser/PWA execution intended for trusted light tasks.
- **VERIFIED (security limitation):** Pyodide's documented FFI exposes JavaScript globals to Python; the prior red-team note identifies a conditional risk if guest code and the wrapper share a worker's default message channel. A private control channel is a protocol mitigation to test, not a process sandbox.
- **INFERRED:** This is the lowest-friction candidate for a PocketCode prototype because it fits the existing browser-first direction and avoids a separate hosted runner. That is not evidence of mobile compatibility, hard quotas, hostile-code containment or durable artifacts.

### Native embedded CPython

- **VERIFIED (public-source desk research):** iOS Python apps such as Pyto and Pythonista advertise local embedded Python runtimes, file access and script workflows. These are vendor/listing claims, not hands-on results for the frozen task.
- **VERIFIED (platform constraint in existing research):** iOS does not provide a general system-wide Python executable; embedded runtimes execute within the app's security domain. Pythonista documentation cited in the baseline describes subprocess/multiprocessing restrictions and same-process execution.
- **INFERRED:** A mature native interpreter may support a broader set of CPython packages and file workflows than browser Pyodide, but package compatibility and the exact frozen task remain untested.
- **UNKNOWN:** Current version, target-storefront availability, pricing, file import/export, actual stop semantics, output capture, quotas and report provenance for any particular app.

## Comparative decision

**For the next controlled experiment, keep browser-local Pyodide/WASM as the primary PocketCode prototype candidate and native embedded CPython as the comparison control.** This is an experiment order, not a selected production runtime.

Reasons:
1. It tests the existing Pyodide baseline without introducing a hosted service, account, billing dependency or new provider.
2. It directly exercises the phone-browser workflow PocketCode is intended to own.
3. The native control can falsify the assumption that a custom browser runner adds value: if an existing local app performs the same task with less friction and adequate evidence, PocketCode should reuse/interoperate or narrow its scope.
4. Neither option should be used to claim safe execution of hostile/untrusted code. That requires a separately supervised, externally constrained boundary and independent acceptance evidence.

## Gaps and next proof

This desk comparison does **not** satisfy Issue #1's full first acceptance criterion, which requires the same suite to be run against both candidates. To complete that criterion, a separately authorized hands-on session must record:

- Exact target device/OS/browser or app/runtime versions.
- Exact source and input hashes; fresh workspaces for success and malformed-input cases.
- Real stdout/stderr, terminal status and exit evidence where exposed.
- Exact output file bytes and SHA-256, plus export/read-back verification.
- Timeout/cancel/output-limit tests and evidence of what was actually stopped.
- Data/secret separation, network behavior, per-run isolation and cleanup; unknowns remain explicit.
- Timing, documented limits, retention and $0 cost assumptions.

No app was installed, account created, code deployed, external runner invoked, paid service used, workflow changed, runtime selected, or production endpoint exposed in this comparison.

## Source trail

- `PRODUCT/FIRST_RUN_WORKFLOW.md` — first-run user story, scenarios and acceptance tests.
- `AI_COLLAB/PRODUCT_FIXED_TASK_COMPARISON_WORKSHEET_20261028.md` — canonical task fixture, expected results, test protocol and NOT RUN caveats.
- `AI_COLLAB/IOS_PYTHON_RUNNER_COMPETITIVE_BASELINE_20261103.md` — public-source iOS runner comparison and embedded-runtime constraints.
- `AI_COLLAB/PYODIDE_WORKER_CONTROL_CHANNEL_REDTEAM_20261110.md` — Pyodide worker trust-boundary analysis and adversarial test proposals.
- `AI_COLLAB/NO_SPEND_PWA_PATH_20261108.md` — PWA direction and execution limitations.
