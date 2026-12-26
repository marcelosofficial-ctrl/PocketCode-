# Unit 406 — deviceMemory boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `deviceMemory`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize device-capability fingerprinting or adaptive loading based on RAM.

`navigator.deviceMemory` (and `WorkerNavigator.deviceMemory`) returns an approximate device RAM size in GiB, coarsened to a power of two and clamped. It is a Chromium-originated API available in secure contexts. The checker's existing bans do not name this property. Client-Hint `Device-Memory` headers were not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`deviceMemory` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `deviceMemory` pattern.
2. The test module has no deviceMemory fixture. Not a test run.
3. The preview does not query device RAM. Filenames and status use `textContent`.
4. `SECURITY.md` does not define a device-memory policy.

**VERIFIED:** no deviceMemory guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.deviceMemory` read in inline script is not covered by existing bans. No claim covers Client Hints or indirect paths.

## Boundary and threat considerations

The relevant surface is reading approximate RAM. The value is coarse but still a fingerprinting signal (Chromium-only, capped). The preview's contract is a static intake page with no adaptive resource loading and no telemetry. A scripted read is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list.

deviceMemory stays outside Slice 1. A future proposal must separately name why approximate RAM would be required. Do not treat absence of other navigator properties as this one.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M406-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `deviceMemory`.
- Add an inert fixture that reads `navigator.deviceMemory` and does not call other banned APIs.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover Client-Hint headers or indirect paths.

M406-01 does not authorize checker or test edits, RAM queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `deviceMemory` absence.
- **INFERRED:** no deviceMemory-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M406-01 remains owner-gated.

**Unit 406 result:** a distinct `deviceMemory` boundary is documented. Do not implement M406-01 without owner approval.
