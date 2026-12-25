# Unit 244 — EyeDropper API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed starting HEAD: `676866ad47125df6f83068c608461858de47f703`  
Scope: source-pinned static checker/test/preview/security inventory; documentation only.

## Executive finding

The pinned mobile intake preview contains no EyeDropper API reference. The static checker has no EyeDropper-specific forbidden-pattern rule, and the focused test suite has no EyeDropper-specific mutation fixture. `SECURITY.md` contains no explicit screen-color-sampling or EyeDropper policy. The existing checker is a finite static scan of inline scripts, not a browser capability monitor; these are coverage observations, not proof that every indirect, computed, aliased, imported or runtime-mediated access path is detected or absent.

The EyeDropper API is a distinct user-gesture-gated screen-color sampling boundary. A future implementation could sample pixel colors from the screen (including content outside the page) after an explicit user action. Neither use is present in the current preview, and this audit does not authorize either.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | focused mutation fixtures |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | inline preview source |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | current planning-level security requirements |

All four files were fetched from the reviewed branch.

## Verified repository observations

1. The checker defines a finite `FORBIDDEN_SCRIPT` tuple. The tuple contains no `EyeDropper`, `eyedropper`, or related color-sampling pattern.
2. The test module has no occurrence of the inspected EyeDropper identifiers and no focused fixture for construction, `open()`, color result handling, abort or error paths. This is a source inventory, not a test run.
3. The preview contains no EyeDropper API identifier or color-sampling feature. Its current intake-only UI does not need screen sampling.
4. `SECURITY.md` describes future execution isolation, resource limits, outbound-network restriction, credentials, retention and cleanup. It does not define an EyeDropper, screen-sampling or color-picker policy.
5. Prior audits (U210 geolocation, U212 media capture, U216 sensors, etc.) do not establish EyeDropper checker coverage.

**VERIFIED:** no EyeDropper-specific guard or fixture was found in the pinned checker/tests; no EyeDropper API use was found in the pinned preview; no explicit EyeDropper policy was found in the pinned SECURITY file.

**INFERRED:** direct EyeDropper API use in a future inline script is not covered by an EyeDropper-specific prohibition. This does not prove that every particular mutation would pass the checker, because unrelated structural predicates may also apply. No claim is made about external scripts, dynamic code, aliasing, reflection, imported helpers or runtime paths.

## Boundary and threat considerations

The relevant EyeDropper surface to assess before any future use includes construction of `EyeDropper`, the user-gesture-required `open()` method that returns a color (typically sRGB), abort via `AbortSignal`, and error handling when the user cancels or the API is unavailable. Sampling can observe colors from content outside the current page origin. A browser user-gesture requirement is not a substitute for application-level purpose limitation, result handling bounds, or explicit product authorization.

For this static intake preview, screen color sampling is unnecessary and should remain outside Slice 1. If a future owner-approved requirement is proposed, separately specify supported browsers, user-gesture UX, result size/format bounds, whether sampled colors may enter task context or be transmitted, and cleanup. Do not infer that a browser's gesture gate or a static lexical guard alone establishes safety.

External standards/documentation were not independently fetched in this pass. API support, exact gesture semantics and current browser interoperability are therefore **NOT RESEARCHED / UNKNOWN** here.

## M244-01 — bounded regression proposal (owner-gated)

If the owner decides that the preview must explicitly prohibit EyeDropper:
- Consider a focused forbidden-pattern rule for the direct `EyeDropper` constructor and `open` entry point.
- Add inert source-mutation fixtures for construction, open, result handling and abort.
- Keep a positive control proving unrelated local UI event handlers remain allowed.
- Document that lexical checks are finite and do not prove absence of alias/computed/reflective/indirect paths.

This is a proposal only. M244-01 does not authorize checker/test edits, browser prompts, screen sampling, telemetry, deployment or a Slice 1 scope change.

## Evidence classification and validation

- **VERIFIED:** exact source pins; absence of the inspected EyeDropper identifiers in the four pinned files.
- **INFERRED:** no EyeDropper-specific direct-API guard currently exists in the reviewed checker tuple.
- **UNKNOWN:** actual browser support, gesture behavior, sampling scope and any future product requirement.
- **NOT RESEARCHED:** current upstream standards and browser compatibility documentation.
- **NOT RUN:** checker, tests, CI, browser, permission/gesture prompt, runtime or host validation.
- **UNCHANGED:** no source, test, preview, SECURITY, runtime, provider, host, budget, acceptance ID, issue, PR, deployment or owner decision changed. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED; M135–M244 remain owner-gated.

**Unit 244 result:** a distinct EyeDropper screen-sampling boundary is documented. Next: refresh the live queue and inspect another genuinely separate, unreviewed boundary if desired; do not implement M244-01 without owner approval.
