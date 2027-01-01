# Unit 1043 — EventSource boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Server-Sent Events. `EventSource` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize EventSource connections.

`new EventSource` lets script open a long-lived unidirectional connection. That can open a network channel after static checks have passed. It is distinct from ordinary fetch and from WebSocket.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `EventSource` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `EventSource` pattern. The checker bans fetch. Those checks read the file text. They do not watch EventSource construction made later.
2. The test module has no EventSource fixture. Not a test run.
3. The preview script does not construct an `EventSource`.
4. `SECURITY.md` does not define an EventSource policy.

**VERIFIED:** no `EventSource` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new EventSource(url)` call in inline script is not covered by an EventSource prohibition. The existing fetch ban can still fail if that name appears. No claim covers WebSocket.

## Boundary and threat considerations

The relevant surface is `new EventSource(url)`. A script can receive a continuous stream of events. The preview's safety argument depends on no network activity beyond the current page.

EventSource stays outside Slice 1. A future proposal must separately name which streams are allowed and how the no-network boundary remains in force. Do not treat the fetch ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1043-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `EventSource`.
- Add an inert fixture that constructs an EventSource without connecting.
- Keep a positive control that the existing fetch ban remains in force.
- State that lexical checks do not cover WebSocket.

M1043-01 does not authorize checker or test edits, EventSource, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `EventSource` absence.
- **INFERRED:** no EventSource-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, EventSource, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1043-01 remains owner-gated.

**Unit 1043 result:** a distinct `EventSource` boundary is documented. Do not implement M1043-01 without owner approval.
