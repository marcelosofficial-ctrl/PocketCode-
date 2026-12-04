# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed this unit — executable-host source audit

- Added and indexed `AI_COLLAB/ISSUE1_EXECUTABLE_HOST_SOURCE_AUDIT_20261204.md`.
- Audited the exact branch tree and source for the mobile-runner HTML, its README, static checker, Pages workflow, first-run workflow, execution acceptance plan, README and architecture proposal.
- VERIFIED: the mobile runner is a labeled static simulation. Its buttons switch authored expected examples; copy controls copy a sample report/prompt. It does not accept user code/files or execute Python.
- VERIFIED: the Pages workflow uploads the static prototype directory; it is not a runner build/deployment pipeline.
- VERIFIED: no executable PocketCode browser/PWA host, API/server, worker launcher, runtime adapter, web app entrypoint, service worker, web manifest or native app project appears in the audited branch tree at `f49408b5e206ec8a3fc7f44d3fa3de65568f94ff`.
- Existing Python modules are model-level components, not an execution host or durable adapter. Product acceptance criteria themselves label execution not implemented/not run.
- No source, tests, workflow, draft PR, runtime, provider, account, device state or deployment changed. No code or fixture was executed; no CI result is claimed.

## Next approved work

- Issue #1 remains OPEN. The source audit establishes that the missing PocketCode host is a product implementation gap, not merely a missing test run.
- Continue bounded no-install analysis only. Before implementation, the owner must explicitly authorize the host/architecture path under D-004 while preserving D-005/D-006 ($0); do not select a runtime/provider/host on the owner's behalf.
- Live proof still requires explicit owner choice of target device/OS, exact already-installed candidate apps/builds, and finite actions authorized. Preparation is not authorization.
- Preserve the existing Pyodios success artifact; do not rerun or overwrite that workspace. The first possible Pyodios diagnostic is the previously documented read-only saved-exception probe, only if separately authorized.
- The integrated four-case matrix remains a desk-only session aid. If a new success attempt is authorized, use a distinct fresh workspace. Syntax/runtime fixtures are NOT RUN.
- A native CPython comparator runs only if already available at $0. If no second candidate is already available at $0, record BLOCKED / NOT RUN; do not install, pay, start a trial, create an account or substitute a hosted service.
- A future actual host must separately prove run identity/terminal evidence, input/output handling, truthful report, correction attempts, persistence/recovery, isolation, egress denial, resource limits, termination and cleanup. A local interpreter alone does not close these gates.
- No adversarial, infinite-loop, resource-exhaustion, network/secret or hostile-code probes in third-party apps. Preserve PR #2/#3/#4 and all D-IDs/acceptance IDs; no workflow changes or CI claims without a run ID.
