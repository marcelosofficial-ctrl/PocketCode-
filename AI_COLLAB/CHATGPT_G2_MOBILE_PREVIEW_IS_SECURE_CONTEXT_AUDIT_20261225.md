# Unit 487 — isSecureContext boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `isSecureContext`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize secure-context queries.

`window.isSecureContext` is a boolean indicating whether the current context is secure (HTTPS or localhost). It is part of the Secure Contexts specification. Distinct from ordinary location checks. The checker's bans do not name this property. The preview does not query secure context.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`isSecureContext` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `isSecureContext` pattern.
2. The test module has no isSecureContext fixture. Not a test run.
3. The preview does not query secure context. The draft stays in the textarea.
4. `SECURITY.md` does not define an isSecureContext policy.

**VERIFIED:** no isSecureContext guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `isSecureContext` access in inline script is not covered by existing bans. No claim covers location.protocol.

## Boundary and threat considerations

The relevant surface is querying whether the context is secure. The preview is a static intake page with no need for secure-context status. A scripted query is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. isSecureContext can gate privileged APIs the intake design does not require.

isSecureContext stays outside Slice 1. A future proposal must separately name why secure-context status would be required. Do not treat location.protocol as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M487-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `isSecureContext`.
- Add an inert fixture that accesses `isSecureContext` and does not use location.protocol.
- Keep a positive control that ordinary textContent updates remain allowed.
- State that lexical checks do not cover location.protocol unless that unit is added.

M487-01 does not authorize checker or test edits, isSecureContext, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `isSecureContext` absence.
- **INFERRED:** no isSecureContext-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M487-01 remains owner-gated.

**Unit 487 result:** a distinct `isSecureContext` boundary is documented. Do not implement M487-01 without owner approval.
