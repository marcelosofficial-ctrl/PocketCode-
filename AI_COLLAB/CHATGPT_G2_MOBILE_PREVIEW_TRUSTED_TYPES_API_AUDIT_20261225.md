# Unit 265 — Trusted Types API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Trusted Types. `trustedTypes` is absent from the checker, tests, preview, and `SECURITY.md`. The checker forbids `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval(`, and `new Function`. Those bans remove the sinks Trusted Types would police. They are not a Trusted Types policy, and this preview does not create one. This audit does not authorize Trusted Types, a policy, or a new HTML or script sink.

Trusted Types is distinct from U264 Sanitizer API. A sanitizer rewrites HTML. Trusted Types types values before they reach a sink.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `trustedTypes` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `trustedTypes`, `TrustedHTML`, `TrustedScript`, or `createPolicy` pattern. It does forbid the HTML sinks and `eval(` / `new Function` listed above.
2. The test module has no inspected Trusted Types identifier and no fixture for `createPolicy`, a default policy, or a typed sink assignment. Not a test run.
3. The preview does not call `trustedTypes.createPolicy`. Filenames use `textContent`. There is no Content-Security-Policy `require-trusted-types-for` meta tag in the scanned preview text (`trustedTypes` is absent).
4. `SECURITY.md` does not define a Trusted Types policy or a CSP `require-trusted-types-for` requirement.

**VERIFIED:** no Trusted Types guard, fixture, preview use, or SECURITY policy was found. HTML-sink and dynamic-code bans exist and are different rules.

**INFERRED:** a future direct `trustedTypes.createPolicy` call in inline script is not covered by a Trusted Types-specific prohibition. A policy that then assigns `innerHTML` may still trip the existing sink ban. No claim covers CSP headers delivered by a future host, or indirect paths.

## Boundary and threat considerations

The relevant surface is `trustedTypes.createPolicy`, default policies, `TrustedHTML` / `TrustedScript` / `TrustedScriptURL`, and enforcement via `require-trusted-types-for`. A policy function is still application code. An overly broad policy can bless the same string a sink ban was meant to reject. Adding Trusted Types without turning the sink bans into typed assignments would not by itself make the preview safer, and it would add a new script-generation surface if the policy returns `TrustedScript`.

This text-only preview does not need Trusted Types. The API stays outside Slice 1. A future proposal must separately name the policy, the sinks that remain, and the CSP enforcement point. Do not treat the `innerHTML` ban as a Trusted Types implementation.

Upstream specification and browser support were **NOT RESEARCHED**.

## M265-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `trustedTypes`.
- Add an inert fixture for `createPolicy` that must be rejected without adding a real policy.
- Keep the existing sink and `eval` bans. Keep `textContent` filename rendering as the positive control.
- State that lexical checks do not cover a CSP header or indirect paths.

M265-01 does not authorize checker or test edits, a Trusted Types policy, CSP changes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `trustedTypes` absence; HTML-sink and eval bans exist.
- **INFERRED:** no Trusted Types-specific direct guard.
- **UNKNOWN:** host CSP behavior and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, policy, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M265-01 remains owner-gated.

**Unit 265 result:** a distinct Trusted Types boundary is documented beside the existing sink bans. Do not implement M265-01 without owner approval.
