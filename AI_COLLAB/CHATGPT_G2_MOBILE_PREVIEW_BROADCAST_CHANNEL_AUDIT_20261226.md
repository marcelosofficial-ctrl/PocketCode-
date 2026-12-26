# Unit 735 — BroadcastChannel boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `BroadcastChannel`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize broadcast channels.

`new BroadcastChannel(name)` creates a channel that can broadcast messages to other browsing contexts on the same origin. It is distinct from U734 `MessageChannel` and from U733 `postMessage`. The preview does not create BroadcastChannels.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`BroadcastChannel` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `BroadcastChannel` pattern.
2. The test module has no BroadcastChannel fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `BroadcastChannel` use.
4. `SECURITY.md` does not define a BroadcastChannel policy.

**VERIFIED:** no `BroadcastChannel` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new BroadcastChannel(...)` call is not covered by U733 or U734. No claim covers other channel types as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `BroadcastChannel`. A broadcast channel can send the draft to other same-origin contexts. This preview does not create broadcast channels. Creating a BroadcastChannel is not permission to broadcast the draft.

`BroadcastChannel` stays outside Slice 1. A future proposal must keep it separate from `MessageChannel` and `postMessage`. Do not treat U733 or U734 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M735-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `BroadcastChannel`.
- Add an inert fixture that constructs `BroadcastChannel` and does not call `postMessage` or construct a `MessageChannel`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other channel types unless those names are added, and do not cover indirect paths.

M735-01 does not authorize checker or test edits, BroadcastChannels, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `BroadcastChannel` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no BroadcastChannel-specific direct guard. Other channel types were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, broadcast, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M735-01 remains owner-gated.

**Unit 735 result:** a distinct `BroadcastChannel` boundary is documented. Do not implement M735-01 without owner approval.
