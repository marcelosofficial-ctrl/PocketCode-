# Unit 596 — navigator.pdfViewerEnabled boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `navigator.pdfViewerEnabled`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a PDF-viewer read.

`navigator.pdfViewerEnabled` is a boolean for whether the browser says it can show PDFs. U585 was not issued because a webdriver file already exists. This property is the PDF-viewer flag. The preview does not read it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`pdfViewerEnabled` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pdfViewerEnabled` pattern.
2. The test module has no pdfViewerEnabled fixture. Not a test run.
3. The preview does not read `navigator.pdfViewerEnabled`.
4. `SECURITY.md` does not define a PDF-viewer policy.

**VERIFIED:** no `pdfViewerEnabled` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `navigator.pdfViewerEnabled` read is not covered by a MIME or download check that does not exist in these bytes. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `pdfViewerEnabled`. The boolean is a fingerprint bit and a hint about whether a PDF would open inside the browser. This preview does not open PDFs. A PDF-viewer flag is not permission to branch on that capability.

`navigator.pdfViewerEnabled` stays outside Slice 1. A future proposal must separately name any download or embed step. Do not treat a file input as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M596-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pdfViewerEnabled`.
- Add an inert fixture that reads `navigator.pdfViewerEnabled` and does not read `navigator.webdriver`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M596-01 does not authorize checker or test edits, PDF detection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pdfViewerEnabled` absence.
- **INFERRED:** no pdfViewerEnabled-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, PDF, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M596-01 remains owner-gated.

**Unit 596 result:** a distinct `navigator.pdfViewerEnabled` boundary is documented. Do not implement M596-01 without owner approval.
