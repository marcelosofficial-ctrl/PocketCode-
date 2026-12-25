# Unit 300 — SharedArrayBuffer boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use SharedArrayBuffer. `SharedArrayBuffer` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize shared memory.

`new SharedArrayBuffer` creates memory that can be transferred or shared with workers. That can enable cross-context data sharing after static checks have passed. It is distinct from ordinary ArrayBuffer and from the existing Worker bans.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `SharedArrayBuffer` was re-scanned on 2026-12-25 and remains absent. The Worker bans do not cover this constructor.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `SharedArrayBuffer` pattern. The checker bans workers. Those checks read the file text. They do not watch shared buffers created later.
2. The test module has no SharedArrayBuffer fixture. Not a test run.
3. The preview script does not create a `SharedArrayBuffer`.
4. `SECURITY.md` does not define a shared-memory policy.

**VERIFIED:** no `SharedArrayBuffer` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new SharedArrayBuffer(...)` call in inline script is not covered by a shared-memory prohibition. The existing worker bans can still fail if those names appear in the source text. No claim covers Atomics or indirect paths.

## Boundary and threat considerations

The relevant surface is `new SharedArrayBuffer(length)`. A script can share the buffer with a worker or post it. The preview's safety argument depends on no cross-context data transfer beyond the current page.

SharedArrayBuffer stays outside Slice 1. A future proposal must separately name which buffers are allowed and how the single-page boundary remains in force. Do not treat the Worker bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M300-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `SharedArrayBuffer`.
- Add an inert fixture that constructs a SharedArrayBuffer without transferring it.
- Keep a positive control that the existing worker bans remain in force.
- State that lexical checks do not cover Atomics or indirect paths.

M300-01 does not authorize checker or test edits, SharedArrayBuffer, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `SharedArrayBuffer` absence.
- **INFERRED:** no SharedArrayBuffer-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, shared memory, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M300-01 remains owner-gated.

**Unit 300 result:** a distinct `SharedArrayBuffer` boundary is documented. Do not implement M300-01 without owner approval.
