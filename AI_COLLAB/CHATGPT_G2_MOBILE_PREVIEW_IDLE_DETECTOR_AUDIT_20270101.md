# Unit 1026 — IdleDetector boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Idle Detection API. `IdleDetector` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize idle detection.

`new IdleDetector` lets script detect when the user is idle. That can observe user presence after static checks have passed. It is distinct from visibility or focus queries.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `IdleDetector` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `IdleDetector` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch idle detection made later.
2. The test module has no IdleDetector fixture. Not a test run.
3. The preview script does not construct an `IdleDetector`.
4. `SECURITY.md` does not define an idle-detection policy.

**VERIFIED:** no `IdleDetector` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new IdleDetector().start()` call in inline script is not covered by an idle-detection prohibition. The existing bans can still fail if those names appear. No claim covers visibility or focus APIs.

## Boundary and threat considerations

The relevant surface is `detector.start()`. A script can learn when the user is idle or the screen is locked. The preview's safety argument depends on no background observation beyond the current page session.

Idle detection stays outside Slice 1. A future proposal must separately name which idle thresholds are allowed and how the no-telemetry boundary remains in force. Do not treat visibility queries as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1026-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `IdleDetector`.
- Add an inert fixture that constructs an IdleDetector without starting it.
- Keep a positive control that the existing visibility checks remain in force.
- State that lexical checks do not cover focus or visibility.

M1026-01 does not authorize checker or test edits, idle detection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `IdleDetector` absence.
- **INFERRED:** no idle-detection-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, idle, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1026-01 remains owner-gated.

**Unit 1026 result:** a distinct `IdleDetector` boundary is documented. Do not implement M1026-01 without owner approval.
