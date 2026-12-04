# Issue #1: source-pinned executable-host audit

**Audit date:** 2026-12-04  
**Repository:** `marcelosofficial-ctrl/PocketCode-`  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Audited commit:** `f49408b5e206ec8a3fc7f44d3fa3de65568f94ff`  
**Scope:** read-only GitHub source/tree inspection; no execution, device interaction, runtime selection or implementation.

## Executive finding

**VERIFIED:** The audited branch contains a carefully labeled, interactive *static simulation* for the mobile runner, static source-checking scripts, and pure Python model/test modules. It does **not** contain an implemented PocketCode executable browser/PWA host or an end-to-end runner/API in the audited tree. Therefore the existing preview cannot satisfy Issue #1 live acceptance, even if its static preview is available.

This is a branch-tree finding, not a claim about uncommitted local files, another branch, an external app, or future work. No runtime or provider is selected by this audit.

## Evidence inspected

| Source | Exact blob | What it establishes |
|---|---|---|
| `prototypes/mobile-runner/README.md` | `06f1e2bd562cc1368462e5fec97dddf194c1d23b` | Explicitly calls the page a static interactive simulation; says it does not execute Python, import files, create artifacts, select a runtime or call a provider. |
| `prototypes/mobile-runner/index.html` | `987e99c240c0633871a95928c774a49592b3e953` | UI displays frozen source/input and expected scenarios; banner says simulated/not an execution. Buttons switch expected examples; copy controls copy authored sample report/prompt. No submitted-code execution or file-import path is present in the inspected page. |
| `scripts/check_mobile_prototype.py` | `8cdd25a0aa53fbae200e91fd087be21ac3917cb7` | Static checker inspects HTML source/IDs/labels/fixtures and expressly does not execute browser JavaScript or submitted Python. |
| `.github/workflows/preview-prototype.yml` | `58b1bb968aa8e6a2ae824079046e5968a140ab16` | Workflow tests static Python checks, uploads only `prototypes/mobile-runner` as Pages artifact, and deploys a static prototype. It is not a runner build/deployment pipeline. |
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | Labels acceptance plan proposed/not implemented or run; LOOP-01 and LOOP-12 are not implemented, LOOP-02/08 are static prototype only, other execution criteria remain proposed/NOT RUN. |
| `PRODUCT/FIRST_RUN_WORKFLOW.md` | `213fc452c1af824c130c46fc5ef397287eca7253` | Defines a proposed paste/import → run → inspect → download/copy → correction flow, not an implementation record. |
| `README.md` | `2a0bfe0747fbd871ba22f8cd9f5684c7fe9fbb59` | Calls the project discovery/product definition; no production runtime or provider/framework finalized; confirms prototype/checker limitations. |
| `ARCHITECTURE.md` | `69d5874f162ecada32edb9c2c02f93a512bcaf9a` | Architecture remains conceptual; execution location, app framework, API, sandbox and storage are open decisions. |

The recursive tree at the audited commit contains the static prototype, Python model/test modules under `scripts/`, product/research documents, and two workflows. It contains no application entrypoint, package/build manifest for a PWA, web app source tree, service worker, web manifest, API/server implementation, worker launcher, native iOS/Android project, or runtime adapter. This inventory is bounded to the exact branch tree and names visible in GitHub's recursive tree response.

## What exists versus what does not

| Capability | Audited status | Evidence boundary |
|---|---|---|
| Mobile-oriented presentation | **VERIFIED — prototype only** | Responsive HTML/CSS and accessible example tabs. Not a shipped workspace. |
| Example state/report rendering | **VERIFIED — authored simulation** | JS swaps fixed expected success/failure data and constructs a sample report. These are fixture expectations, not observations. |
| Copyable example handoff | **VERIFIED — prototype code only** | Clipboard API call plus selectable fallback; browser/device behavior has not been tested. |
| User code editor/paste workflow | **NOT IMPLEMENTED in audited host** | The page displays canonical fixture source; no user-editable code input or workspace model. |
| User file import | **NOT IMPLEMENTED in audited host** | No file picker/import flow; displayed CSV is fixed sample text. |
| Run dispatch / executable runtime | **NOT IMPLEMENTED in audited host** | No Run control, runtime adapter, API, worker or execution service. |
| Trusted run identity and terminal evidence | **NOT IMPLEMENTED in audited host** | No real ExecutionId, process exit status, measured duration or authoritative lifecycle source. |
| Real stdout/stderr and diagnostics | **NOT IMPLEMENTED in audited host** | Displayed streams are authored examples. |
| Generated artifact creation/download | **NOT IMPLEMENTED in audited host** | The prototype deliberately offers no downloadable sample artifact. |
| Persistence/recovery across interruption | **NOT IMPLEMENTED in audited host** | No host persistence/reconnect/recovery path exists in this prototype. |
| Isolation, egress denial, resource caps, termination and cleanup | **UNKNOWN / NOT RUN** | No executable host or externally enforced boundary to inspect or test. |
| Corrected rerun linked to prior attempt | **NOT IMPLEMENTED in audited host** | No actual attempts or immutable result history. |

The repository's `scripts/execution_projection.py`, `result_receipts.py`, `event_journal.py`, grant/outbox and coordinator modules are model-level Python components with deterministic tests. Their existence must not be mistaken for a browser host, persistence adapter, process supervisor, authenticated API or sandbox. STATE.md separately records their in-memory/model-only limitations.

## Issue #1 acceptance consequences

The source inventory confirms that the four-case finite-suite matrix is currently a **future test protocol**, not something this branch can execute end-to-end. In particular:

1. A success/malformed-input/syntax/runtime fixture cannot be run by the static Pages prototype.
2. The previous Pyodios artifact remains separate third-party evidence. It does not instantiate the PocketCode host and must remain preserved; this audit neither opens nor alters it.
3. A future PocketCode host must first exist as an explicitly approved, $0 implementation before the four cases can become product acceptance evidence.
4. Even a working local interpreter would not by itself establish trustworthy process termination, external resource enforcement, network isolation, artifact provenance, or recovery.
5. The current Pages workflow is a static preview pipeline. It must not be described as building or deploying an executable runner.

## Next safe sequence

1. **Owner gate remains open:** obtain explicit target device/OS, exact already-installed candidate/builds, and finite actions authorized. No implied authorization is created by this audit.
2. **Before implementation:** owner-approved architecture/host decision is still required under D-004. Preserve $0 and do not choose a runtime/provider/host on the owner's behalf.
3. **When implementation is authorized:** establish a minimal real host boundary with explicit paste/import, one bounded execution attempt, authoritative run identity/terminal evidence, truthful report generation, and safe artifact handling. Treat security/termination/persistence as separate gates, not UI features.
4. **Only then:** adapt the existing four-case matrix to the actual host, use fresh workspaces, and record per-case evidence. Timeout, cancellation, isolation, egress, cleanup and adversarial cases require their own approved safety plan.

## Explicit non-actions

No source, tests, workflow, draft PR, runtime, provider, account, device state or Pages deployment was changed. No code or fixtures were executed. No CI run is claimed. Issue #1 remains **OPEN**; live proof remains **NOT RUN / gated**.

## Resume pointer

Next continuation: use this audit as the source-pinned host inventory. Continue bounded no-install analysis only unless the owner supplies the missing device/build/action authorization and any required architecture approval. Do not repeat the static prototype review or reinterpret sample UI output as a real run.
