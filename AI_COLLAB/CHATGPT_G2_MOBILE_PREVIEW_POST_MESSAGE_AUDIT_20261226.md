# Unit 733 — postMessage boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `postMessage`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cross-context messaging.

`window.postMessage(message, targetOrigin, transfer)` and the corresponding `message` event allow cross-context communication. The preview does not post or listen for messages.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`postMessage` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `postMessage` pattern.
2. The test module has no postMessage fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `postMessage` use.
4. `SECURITY.md` does not define a postMessage policy.

**VERIFIED:** no `postMessage` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `postMessage(...)` call is not covered by existing bans. No claim covers `MessageChannel` or `BroadcastChannel` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `postMessage`. Script can send the draft to another browsing context. This preview does not post or listen for messages. Posting a message is not permission to transfer the draft to another context.

`postMessage` stays outside Slice 1. A future proposal must separately name `MessageChannel` and `BroadcastChannel`. Do not treat ordinary event listeners as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M733-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `postMessage`.
- Add an inert fixture that calls `postMessage` and does not construct a `MessageChannel` or `BroadcastChannel`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `MessageChannel` or `BroadcastChannel` unless those names are added, and do not cover indirect paths.

M733-01 does not authorize checker or test edits, postMessage, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `postMessage` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no postMessage-specific direct guard. `MessageChannel` and `BroadcastChannel` were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, message, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M733-01 remains owner-gated.

**Unit 733 result:** a distinct `postMessage` boundary is documented. Do not implement M733-01 without owner approval.
