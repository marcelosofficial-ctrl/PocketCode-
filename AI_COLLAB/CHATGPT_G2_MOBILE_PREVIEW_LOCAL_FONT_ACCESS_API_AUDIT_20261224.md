# Unit 246 — Local Font Access API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed starting HEAD: `020a7727a9db9dacd9da9323ee2b34ceb0ea761f` (parent tip `55dbb11e4ee08a9b0f919f4965472ce4a87febf7` for the four source pins)  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned mobile intake preview does not call the Local Font Access API. The static checker has no `queryLocalFonts` forbidden pattern, the focused test suite has no local-font fixture, and `SECURITY.md` has no local-font or font-fingerprint policy. The checker scans inline script text only. These observations do not prove that every aliased or runtime path is absent.

Local Font Access is a distinct permission-gated enumeration boundary. It can list locally installed fonts and, where permitted, return font blob data. That is separate from CSS `font-family` usage and from U212 media-device enumeration. It is not present in the preview, and this audit does not authorize it.

## Exact source pins

Fetched from commit `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`. Git blob SHAs recomputed from those bytes:

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `queryLocalFonts`, `FontData`, or local-font blob pattern.
2. The test module has no inspected local-font identifier and no fixture for permission grant, enumeration, `blob()`, or cancellation. Not a test run.
3. The preview uses system UI fonts through CSS. It does not query installed fonts or read font file bytes.
4. `SECURITY.md` does not define a local-font enumeration, font-file read, or fingerprinting policy.

**VERIFIED:** no local-font-specific guard, fixture, preview call, or SECURITY policy was found in the pinned files.

**INFERRED:** a future direct `queryLocalFonts()` call in inline script is not covered by a font-specific prohibition. Other checker predicates may still reject some mutations. No claim covers aliases, reflection, imports, or runtime paths.

## Boundary and threat considerations

The relevant surface is `window.queryLocalFonts()`, the returned `FontData` metadata (family, full name, postscript name, style), and optional `blob()` bytes. Enumeration of installed fonts is a fingerprinting and local-software-inventory signal. Font bytes are local files. A browser permission prompt is not an application purpose limit, retention rule, or decision that font metadata may enter a task or report.

Installed-font access is unnecessary for this intake preview and stays outside Slice 1. A future proposal must separately name supported browsers, whether metadata-only or bytes are in scope, result bounds, retention, and whether any value may be transmitted. Do not treat a permission prompt or a lexical guard as fingerprinting safety.

Upstream specification and browser support were **NOT RESEARCHED**.

## M246-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `queryLocalFonts`.
- Add inert fixtures for enumeration, metadata reads, and `blob()`.
- Keep a positive control that ordinary CSS font stacks remain allowed.
- State that lexical checks do not cover indirect paths.

M246-01 does not authorize checker or test edits, font prompts, font-file reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no local-font-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, permission prompt, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M246-01 remains owner-gated.

**Unit 246 result:** a distinct Local Font Access enumeration boundary is documented. Do not implement M246-01 without owner approval.
