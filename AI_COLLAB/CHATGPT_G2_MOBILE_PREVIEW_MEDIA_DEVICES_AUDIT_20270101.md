# Unit 1082 — enumerateDevices boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use enumerateDevices. `enumerateDevices` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize device enumeration.

`navigator.mediaDevices.enumerateDevices` lets script list cameras and microphones. That can obtain device information after static checks have passed. It is distinct from getUserMedia.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `enumerateDevices` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `enumerateDevices` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch device enumeration made later.
2. The test module has no enumerateDevices fixture. Not a test run.
3. The preview script does not call `enumerateDevices`.
4. `SECURITY.md` does not define a device-enumeration policy.

**VERIFIED:** no `enumerateDevices` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.mediaDevices.enumerateDevices()` call in inline script is not covered by a device-enumeration prohibition. The existing bans can still fail if those names appear. No claim covers getUserMedia.

## Boundary and threat considerations

The relevant surface is `enumerateDevices`. A script can list available media devices. The preview's safety argument depends on no device inventory beyond the current page.

enumerateDevices stays outside Slice 1. A future proposal must separately name which device lists may be read and how the no-device-inventory boundary remains in force. Do not treat getUserMedia as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1082-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `enumerateDevices`.
- Add an inert fixture that checks for `enumerateDevices` without calling it.
- Keep a positive control that the existing media elements remain allowed.
- State that lexical checks do not cover getUserMedia.

M1082-01 does not authorize checker or test edits, device enumeration, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `enumerateDevices` absence.
- **INFERRED:** no device-enumeration-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, enumerate devices, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1082-01 remains owner-gated.

**Unit 1082 result:** a distinct `enumerateDevices` boundary is documented. Do not implement M1082-01 without owner approval.
