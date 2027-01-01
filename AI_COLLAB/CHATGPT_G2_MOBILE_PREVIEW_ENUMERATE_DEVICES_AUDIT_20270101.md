# Unit 1124 — MediaDevices.enumerateDevices boundary audit

Date: 2027-01-01
Repository: `marcelosofficial-ctrl/PocketCode-`
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
Reviewed branch HEAD: `419c6448143c86571d8b66490e4b62eb15450896`
Scope: source-pinned static inventory; documentation only.

## Executive finding

The current pinned mobile preview does not call `MediaDevices.enumerateDevices()`. The method name is absent from the checker, test module, preview, and `SECURITY.md`. No device enumeration or permission behavior is authorized by this audit.

`navigator.mediaDevices.enumerateDevices()` returns a snapshot list of available media input/output devices. Device labels and availability can be privacy- and permission-dependent; enumeration can expose device topology and may contribute to fingerprinting. This is distinct from requesting a media stream with `getUserMedia()` or screen capture with `getDisplayMedia()`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

The branch ref was freshly read at `419c6448143c86571d8b66490e4b62eb15450896`. All four file blobs were fetched from that branch. A repository-wide filename inventory found no prior G2 report specifically for `enumerateDevices`; existing reports cover the `MediaDevices` object and separate capture methods.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` contains no `enumerateDevices` pattern and no `mediaDevices` pattern.
2. The test module contains no `enumerateDevices` reference or inert fixture.
3. The preview contains no `enumerateDevices` or `mediaDevices` reference.
4. `SECURITY.md` contains no `enumerateDevices` policy.
5. Existing G2 reports separately cover `getUserMedia`, `getDisplayMedia`, `MediaDevices`, and `navigator.mediaDevices`; this audit is limited to the distinct enumeration method.

**VERIFIED:** no `enumerateDevices` guard, fixture, preview use, or SECURITY policy was found in the four pinned files.

**INFERRED:** a future inline-script call to `navigator.mediaDevices.enumerateDevices()` is not covered by an enumeration-specific prohibition. This is a static source observation, not proof of runtime reachability or browser behavior.

## Boundary and threat considerations

Enumeration is a read operation, but its returned device inventory can disclose camera, microphone, and output-device topology. It is not equivalent to obtaining a media stream. Permission state, document visibility, secure-context requirements, Permissions Policy, label redaction, and platform-specific behavior need separate current-specification and compatibility research before any product decision.

Keep this method outside Slice 1 unless the owner explicitly changes scope. Do not add it to the preview, request permissions, enumerate real devices, collect telemetry, or infer consent from the existence of a media device API.

## M1124-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit no-enumeration boundary:

- Consider a narrowly scoped forbidden pattern for `enumerateDevices`.
- Add an inert negative fixture containing the method spelling without invoking it.
- Add a positive control proving ordinary file/form inputs remain permitted.
- Ensure the report explains that lexical scanning does not prevent obfuscated or dynamically constructed calls.

M1124-01 is a proposal only. It does not authorize checker/test edits, device enumeration, permission prompts, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** current branch ref and four source blob pins; method absent from checker, tests, preview, and SECURITY.
- **INFERRED:** no method-specific direct static guard.
- **UNKNOWN:** whether the product will ever need device enumeration.
- **NOT RESEARCHED:** current upstream specification details and browser/platform compatibility.
- **NOT RUN:** checker, tests, CI, browser, device enumeration, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN; WP-09 remains BLOCKED; M1124-01 remains owner-gated.

**Unit 1124 result:** a distinct `MediaDevices.enumerateDevices` boundary is documented. Next: continue the sequential G2 scan for another genuinely un-audited API; do not implement M1124-01 without owner approval.
