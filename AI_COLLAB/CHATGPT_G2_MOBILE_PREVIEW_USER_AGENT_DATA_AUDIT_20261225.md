# Unit 289 — navigator.userAgentData boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read high-entropy user-agent data. `navigator.userAgentData` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize client-hints access.

`navigator.userAgentData` exposes brand, platform, and (with `getHighEntropyValues`) model, architecture, and bitness. That can fingerprint the device after static checks have passed. It is distinct from the ordinary `navigator.userAgent` string and from the existing network bans.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `userAgentData` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `userAgentData` pattern. The checker bans network and dynamic-code APIs. Those checks read the file text. They do not watch client-hints reads made later.
2. The test module has no userAgentData fixture. Not a test run.
3. The preview script does not access `navigator.userAgentData`.
4. `SECURITY.md` does not define a client-hints policy.

**VERIFIED:** no `userAgentData` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.userAgentData` read in inline script is not covered by a client-hints prohibition. The existing bans can still fail if those names appear in the source text. No claim covers ordinary `userAgent` or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.userAgentData` and its `getHighEntropyValues` method. A script can collect device details that leave the page session. The preview's safety argument depends on no persistence and no network beyond the current page.

Client-hints access stays outside Slice 1. A future proposal must separately name which values may be read and how the session-only boundary remains in force. Do not treat the network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M289-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `userAgentData`.
- Add an inert fixture that reads `navigator.userAgentData` without transmitting the value.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover ordinary `navigator.userAgent` or indirect paths.

M289-01 does not authorize checker or test edits, client-hints access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `userAgentData` absence.
- **INFERRED:** no client-hints-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, client-hints, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M289-01 remains owner-gated.

**Unit 289 result:** a distinct `navigator.userAgentData` boundary is documented. Do not implement M289-01 without owner approval.
