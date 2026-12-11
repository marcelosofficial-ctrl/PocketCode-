# Unit 210 — mobile-preview geolocation access audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed source pins:** exact blob SHAs below  
**Disposition:** static source/test inventory only. No checker/test edits, execution, CI, browser, permission prompt, device or external action.

## Scope and separation

This pass checks whether the dependency-free task-intake preview's inline JavaScript can request the browser's geolocation capability and read the user's location. This is a local sensitive-data access boundary, not a claim of network egress. It is distinct from U176–180 browser persistence, U188–191 navigation/resource loading, U194–195 file/share APIs, U196 cross-context messaging, U197–198 API invocation forms, U199–203 markup/worker/persistence surfaces, U204–206 dynamic resource/CSS loading, U207 indirect invocation, U208 module dependencies and U209 alternate clipboard writes.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT`, inline-script extraction and HTML policy |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | focused static checker regression suite |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | current preview markup and inline script |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | project security requirements |

## Verified observations

1. The checker's `FORBIDDEN_SCRIPT` patterns cover network APIs, persistence, workers, dynamic code, file-content reads, clipboard reads and other reviewed surfaces. They contain no geolocation-specific token or guard.
2. The focused test file contains no `geolocation`, `getCurrentPosition`, `watchPosition` or geolocation-permission-policy reference.
3. The current preview contains none of those geolocation references. Its source editor is read only by the source-length counter; the current preview does not request location.
4. `SECURITY.md` specifies outbound-network restrictions for a future execution service, but does not define a browser-preview geolocation prohibition or permission policy.
5. The source/test/preview/security pins are the same four exact blobs used in the adjacent U208/U209 reviews. No source change was identified in this audit.

## Finding — geolocation capability is not explicitly prohibited

**VERIFIED:** the checker has no explicit geolocation guard or regression fixture; the current preview has no geolocation API use.

**INFERRED:** a future or injected inline-script mutation using `navigator.geolocation.getCurrentPosition(...)` or `watchPosition(...)` is not rejected by a geolocation-specific checker pattern. If the user grants the browser permission, the page can receive location coordinates. Permission prompts and browser policy are user-agent controls, not a substitute for the preview's declared least-capability contract. This audit does not claim that permission can be silently bypassed, that location is currently read, or that coordinates are transmitted.

The preview has no product need for device location: its task draft and selected-file inventory are page-local and do not require a location-based workflow.

## M210-01 — bounded regression proposal (owner-gated)

If the preview contract is to remain location-independent, consider inert source-mutation fixtures for:
- `navigator.geolocation.getCurrentPosition(...)`;
- `navigator.geolocation.watchPosition(...)`;
- the unmodified preview as a positive control.

Assert checker rejection from source text only; do not invoke the API, trigger a permission prompt, request coordinates or test a real device. Keep the guard narrow enough not to reject ordinary prose or unrelated identifiers containing “location”. A future decision could alternatively make the no-geolocation rule explicit through an appropriate restrictive Permissions Policy, but do not add headers/meta policy or change deployment configuration in this audit.

**Owner gate:** M210-01 is a proposal only. It does not authorize checker/test edits, expand Slice 1, select runtime/provider/host/storage/transport/origin, or permit browser/device/external actions.

## Evidence and limits

- **VERIFIED:** exact blob pins; no geolocation token in checker, focused tests, preview or SECURITY; checker does not explicitly guard geolocation; current preview has no location API use.
- **INFERRED:** a geolocation API mutation is outside the inspected geolocation-specific checker coverage; granted permission could expose coordinates to page script.
- **NOT RUN:** checker, Python tests, CI, browser, permission prompt, location access, network observation, accessibility, device, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no owner decision, G2 implementation, spend, account, provider workload or external submission.
- **GATE:** M210-01 remains owner-gated; G2 implementation unauthorized. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 210 result:** documented a distinct sensitive browser-capability boundary without implying current location collection or network egress. Next: Unit 211 — refresh the live queue and choose another genuinely unreviewed boundary.
