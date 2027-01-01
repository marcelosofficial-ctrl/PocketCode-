# Unit 1040 — clients.matchAll boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Clients API. `clients.matchAll` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize client enumeration.

`self.clients.matchAll` lets a service worker list open windows. That can observe other tabs after static checks have passed. It is distinct from ordinary window.open.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `clients.matchAll` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clients.matchAll` or `clients` pattern. The checker bans window.open. Those checks read the file text. They do not watch client enumeration made later.
2. The test module has no clients.matchAll fixture. Not a test run.
3. The preview script does not call `clients.matchAll`.
4. `SECURITY.md` does not define a clients policy.

**VERIFIED:** no `clients.matchAll` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `clients.matchAll()` call in a service worker is not covered by a clients prohibition. The existing window.open ban can still fail if that name appears. No claim covers ordinary window.open.

## Boundary and threat considerations

The relevant surface is `clients.matchAll()`. A service worker can list and message other windows. The preview's safety argument depends on no cross-window observation beyond the current page.

Clients API stays outside Slice 1. A future proposal must separately name which client operations are allowed and how the single-page boundary remains in force. Do not treat window.open as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1040-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clients.matchAll`.
- Add an inert fixture that checks for `clients` without calling matchAll.
- Keep a positive control that the existing window.open ban remains in force.
- State that lexical checks do not cover ordinary window.open.

M1040-01 does not authorize checker or test edits, clients, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clients.matchAll` absence.
- **INFERRED:** no clients-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, clients, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1040-01 remains owner-gated.

**Unit 1040 result:** a distinct `clients.matchAll` boundary is documented. Do not implement M1040-01 without owner approval.
