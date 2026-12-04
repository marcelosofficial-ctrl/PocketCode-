# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed this unit — finite error-fixture design

- Added `AI_COLLAB/ISSUE1_FINITE_ERROR_FIXTURE_EXTENSION_20261204.md` and indexed it.
- Specified two separate, harmless finite diagnostics: a parse-time syntax error and an execution-time `ValueError`.
- Defined expected evidence without relying on Python-version-specific traceback formatting; missing process exit status must remain UNAVAILABLE.
- Kept both fixtures separate from the frozen CSV success/malformed-header task. The canonical `main.py`, CSV inputs and recorded source digest were not edited.
- No fixture was executed. No device, app, runtime, CI, product code, tests, workflow, provider or deployment was touched.

## Next approved work

- Issue #1 remains OPEN. Live proof requires explicit owner choice of target device/OS, exact already-installed candidate apps/builds, and authorized finite actions. Preparation is not authorization.
- Preserve the existing Pyodios success artifact; do not rerun its success workspace. The first possible Pyodios diagnostic is the previously documented read-only saved-exception probe, followed only if separately authorized by a fresh malformed-header project.
- The syntax and runtime fixtures in the new extension are desk specifications only. Add them to a live session only after the owner authorizes those exact finite cases and candidate builds.
- A native CPython comparator runs only if already available at $0. If no second candidate is already available at $0, record BLOCKED / NOT RUN; do not install, pay, start a trial, create an account or substitute a hosted service.
- An actual PocketCode browser/PWA acceptance run requires a real executable host build; do not substitute the static Pages simulation or Pyodios for it.
- Until the owner gate is met, continue bounded no-install desk analysis only. No adversarial, infinite-loop, resource-exhaustion, network/secret or hostile-code probes in third-party apps.
- Preserve PR #2/#3/#4 and all D-IDs/acceptance IDs; no workflow changes or CI claims without a run ID.
