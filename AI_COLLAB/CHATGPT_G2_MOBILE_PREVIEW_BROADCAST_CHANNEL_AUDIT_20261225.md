# Unit 298 — BroadcastChannel boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use BroadcastChannel. `BroadcastChannel` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cross-tab messaging.

`new BroadcastChannel` lets script send and receive messages across tabs or windows of the same origin. That can share draft state after static checks have passed. It is distinct from the existing bans on `Worker`, `SharedWorker`, and network APIs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `BroadcastChannel` was re-scanned on 2026-12-25 and remains absent. The existing Worker bans do not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `BroadcastChannel` pattern. The checker bans workers and certain network APIs. Those checks read the file text. They do not watch channels created later.
2. The test module has no BroadcastChannel fixture. Not a test run.
3. The preview script does not create a `BroadcastChannel`.
4. `SECURITY.md` does not define a broadcast-channel policy.

**VERIFIED:** no `BroadcastChannel` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new BroadcastChannel(...)` call in inline script is not covered by a channel prohibition. The existing worker bans can still fail if those names appear in the source text. No claim covers MessageChannel or indirect paths.

## Boundary and threat considerations

The relevant surface is `new BroadcastChannel(name)` and its `postMessage`. A script can share draft text or file metadata with another tab of the same origin. The preview's safety argument depends on the draft existing only in the current page session.

BroadcastChannel stays outside Slice 1. A future proposal must separately name which channels are allowed and how the session-only boundary remains in force. Do not treat the Worker bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M298-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `BroadcastChannel`.
- Add an inert fixture that creates a channel without posting messages.
- Keep a positive control that the existing worker bans remain in force.
- State that lexical checks do not cover MessageChannel or indirect paths.

M298-01 does not authorize checker or test edits, BroadcastChannel, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `BroadcastChannel` absence.
- **INFERRED:** no broadcast-channel-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, channel, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M298-01 remains owner-gated.

**Unit 298 result:** a distinct `BroadcastChannel` boundary is documented. Do not implement M298-01 without owner approval.
