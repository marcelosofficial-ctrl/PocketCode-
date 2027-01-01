# Unit 1042 — WebSocket boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebSocket. `WebSocket` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize WebSocket connections.

`new WebSocket` lets script open a persistent bidirectional connection. That can open a network channel after static checks have passed. It is distinct from ordinary fetch.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `WebSocket` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `WebSocket` pattern. The checker bans fetch. Those checks read the file text. They do not watch WebSocket construction made later.
2. The test module has no WebSocket fixture. Not a test run.
3. The preview script does not construct a `WebSocket`.
4. `SECURITY.md` does not define a WebSocket policy.

**VERIFIED:** no `WebSocket` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new WebSocket(url)` call in inline script is not covered by a WebSocket prohibition. The existing fetch ban can still fail if that name appears. No claim covers ordinary fetch.

## Boundary and threat considerations

The relevant surface is `new WebSocket(url)`. A script can maintain an open network connection. The preview's safety argument depends on no network activity beyond the current page.

WebSocket stays outside Slice 1. A future proposal must separately name which connections are allowed and how the no-network boundary remains in force. Do not treat the fetch ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1042-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `WebSocket`.
- Add an inert fixture that constructs a WebSocket without connecting.
- Keep a positive control that the existing fetch ban remains in force.
- State that lexical checks do not cover ordinary fetch.

M1042-01 does not authorize checker or test edits, WebSocket, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `WebSocket` absence.
- **INFERRED:** no WebSocket-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, WebSocket, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1042-01 remains owner-gated.

**Unit 1042 result:** a distinct `WebSocket` boundary is documented. Do not implement M1042-01 without owner approval.
