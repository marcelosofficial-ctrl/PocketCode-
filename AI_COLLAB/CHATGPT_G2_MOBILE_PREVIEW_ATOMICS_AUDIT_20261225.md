# Unit 299 — Atomics boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Atomics. `Atomics` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize atomic operations.

`Atomics` provides wait, notify, and load/store operations on shared memory. That can enable cross-thread coordination after static checks have passed. It is distinct from the existing `SharedWorker` and `Worker` bans.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `Atomics` was re-scanned on 2026-12-25 and remains absent. The Worker bans do not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `Atomics` pattern. The checker bans workers. Those checks read the file text. They do not watch atomic operations performed later.
2. The test module has no Atomics fixture. Not a test run.
3. The preview script does not use `Atomics`.
4. `SECURITY.md` does not define an Atomics policy.

**VERIFIED:** no `Atomics` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `Atomics.wait` or `Atomics.store` call in inline script is not covered by an Atomics prohibition. The existing worker bans can still fail if those names appear in the source text. No claim covers SharedArrayBuffer or indirect paths.

## Boundary and threat considerations

The relevant surface is `Atomics` methods on a SharedArrayBuffer. A script can coordinate with a worker or another context. The preview's safety argument depends on no cross-context communication beyond the current page.

Atomics stays outside Slice 1. A future proposal must separately name which operations are allowed and how the single-page boundary remains in force. Do not treat the Worker bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M299-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `Atomics`.
- Add an inert fixture that references `Atomics` without using shared memory.
- Keep a positive control that the existing worker bans remain in force.
- State that lexical checks do not cover SharedArrayBuffer or indirect paths.

M299-01 does not authorize checker or test edits, Atomics, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `Atomics` absence.
- **INFERRED:** no Atomics-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, Atomics, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M299-01 remains owner-gated.

**Unit 299 result:** a distinct `Atomics` boundary is documented. Do not implement M299-01 without owner approval.
