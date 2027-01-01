# Unit 1031 — periodicSync boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Periodic Background Sync. `periodicSync` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize periodic sync.

`registration.periodicSync.register` lets script schedule recurring background work. That can open a network connection after static checks have passed. It is distinct from ordinary service-worker registration.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `periodicSync` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `periodicSync` pattern. The checker bans service-worker registration. Those checks read the file text. They do not watch periodic-sync calls made later.
2. The test module has no periodicSync fixture. Not a test run.
3. The preview script does not access `periodicSync`.
4. `SECURITY.md` does not define a periodic-sync policy.

**VERIFIED:** no `periodicSync` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `registration.periodicSync.register(...)` call in inline script is not covered by a periodic-sync prohibition. The existing service-worker ban can still fail if that name appears. No claim covers ordinary service workers.

## Boundary and threat considerations

The relevant surface is `periodicSync.register(tag, options)`. A script can schedule work that runs while the page is closed. The preview's safety argument depends on no background activity beyond the current page.

Periodic Background Sync stays outside Slice 1. A future proposal must separately name which tags are allowed and how the no-background boundary remains in force. Do not treat the service-worker ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1031-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `periodicSync`.
- Add an inert fixture that checks for `periodicSync` without registering.
- Keep a positive control that the existing service-worker ban remains in force.
- State that lexical checks do not cover ordinary service workers.

M1031-01 does not authorize checker or test edits, periodic sync, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `periodicSync` absence.
- **INFERRED:** no periodic-sync-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, periodic sync, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1031-01 remains owner-gated.

**Unit 1031 result:** a distinct `periodicSync` boundary is documented. Do not implement M1031-01 without owner approval.
