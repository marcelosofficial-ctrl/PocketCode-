# Unit 1013 — navigator.connection boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read network information. `navigator.connection` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize network-info access.

`navigator.connection` lets script query effective type, downlink, and RTT. That can collect network data after static checks have passed. It is distinct from the existing network bans on fetch and WebSocket.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.connection` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `connection` pattern. The checker bans fetch and WebSocket. Those checks read the file text. They do not watch network-info reads made later.
2. The test module has no connection fixture. Not a test run.
3. The preview script does not access `navigator.connection`.
4. `SECURITY.md` does not define a network-info policy.

**VERIFIED:** no `navigator.connection` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.connection` read in inline script is not covered by a network-info prohibition. The existing network bans can still fail if those names appear. No claim covers other telemetry.

## Boundary and threat considerations

The relevant surface is `navigator.connection.effectiveType`. A script can adapt behavior to network conditions. The preview's safety argument depends on no network telemetry beyond the current page.

Network Information stays outside Slice 1. A future proposal must separately name which network data may be read and how the no-telemetry boundary remains in force. Do not treat the fetch ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1013-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.connection`.
- Add an inert fixture that reads `navigator.connection` without acting on it.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover other telemetry.

M1013-01 does not authorize checker or test edits, network info, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.connection` absence.
- **INFERRED:** no network-info-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, network, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1013-01 remains owner-gated.

**Unit 1013 result:** a distinct `navigator.connection` boundary is documented. Do not implement M1013-01 without owner approval.
