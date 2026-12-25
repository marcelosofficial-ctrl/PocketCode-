# Unit 258 — Device Posture API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Device Posture API. The checker has no `DevicePosture` pattern, the tests have no posture fixture, and `SECURITY.md` has no foldable-posture policy. The checker scans inline script text only.

Device Posture reports whether a foldable device is continuous or folded. That is distinct from U232 Screen Orientation and from U248 Window Management. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `DevicePosture` or `devicePosture` pattern.
2. The test module has no inspected posture identifier and no fixture for reading `type` or a `change` listener. Not a test run.
3. The preview adapts layout with a CSS viewport breakpoint at 560px. It does not read a fold posture.
4. `SECURITY.md` does not define a foldable-device or posture-telemetry policy.

**VERIFIED:** no device-posture-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `navigator.devicePosture` read in inline script is not covered by a posture-specific prohibition. Other predicates may still reject some mutations. No claim covers indirect paths. CSS `viewport-segments` or `horizontal-viewport-segments` media features were not part of this identifier scan.

## Boundary and threat considerations

The relevant surface is `navigator.devicePosture.type` (`continuous` or `folded`) and its `change` event. Posture reveals hardware form and, over time, how the user is holding a foldable device. A browser value is not an application decision to collect posture, to store it, or to treat it as task evidence. Viewport width is not posture.

This intake preview does not need fold state. It stays outside Slice 1. A future proposal must separately name which posture values may be read and whether any value may leave the page. Do not treat the existing `@media (max-width: 560px)` rule as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M258-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `devicePosture`.
- Add inert fixtures for reading `type` and listening for `change`.
- Keep a positive control that the existing viewport media query remains allowed.
- State that lexical checks do not cover indirect paths.

M258-01 does not authorize checker or test edits, posture collection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no device-posture-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need. CSS viewport-segment features were not scanned as a separate boundary.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, posture, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M258-01 remains owner-gated.

**Unit 258 result:** a distinct Device Posture boundary is documented. Do not implement M258-01 without owner approval.
