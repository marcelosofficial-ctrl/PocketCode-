# Unit 321 — navigator.connection boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `cf4de77bfce3415f052ae4ed24df018766ef2f77`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Network Information API. `navigator.connection` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize network-status queries.

`navigator.connection` lets script read effective connection type, downlink, and other network properties. That can reveal device conditions after static checks have passed. It is distinct from ordinary network request bans and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.connection` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `connection` or `NetworkInformation` pattern. The checker bans network request APIs. Those checks read the file text. They do not watch status queries made later.
2. The test module has no connection fixture. Not a test run.
3. The preview script does not access `navigator.connection`.
4. `SECURITY.md` does not define a network-information policy.

**VERIFIED:** no `navigator.connection` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.connection` property read in inline script is not covered by a network-status prohibition. Existing network bans can still fail if those names appear in the source text. No claim covers other network paths.

## Boundary and threat considerations

The relevant surface is `navigator.connection` (and `navigator.mozConnection` / `webkitConnection` aliases). A script can observe network type and quality. The preview's safety argument depends on no unexpected device-condition probing beyond the current page session.

Network Information stays outside Slice 1. A future proposal must separately name which network properties may be read and how the no-telemetry boundary remains in force. Do not treat fetch bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M321-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `connection` or `NetworkInformation`.
- Add an inert fixture that checks for `navigator.connection` without reading properties.
- Keep a positive control that the existing file-picker code remains allowed.
- State that lexical checks do not cover other network APIs or indirect paths.

M321-01 does not authorize checker or test edits, network-status queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.connection` absence.
- **INFERRED:** no connection-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, connection, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M321-01 remains owner-gated.

**Unit 321 result:** a distinct `navigator.connection` boundary is documented. Do not implement M321-01 without owner approval.
