# Unit 271 — document.domain boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not set or read `document.domain`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize relaxing the page origin.

Assigning `document.domain` is a legacy same-origin-policy relaxation. Two pages that set it to a common parent can treat each other as same-origin. It is distinct from U261 `document.cookie` and from network APIs. The checker has no origin-relaxation pattern.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `document.domain` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.domain` pattern.
2. The test module has no inspected `document.domain` fixture for a read or an assignment. Not a test run.
3. The preview does not set `document.domain`. It is a single static page with no frame to a sibling origin.
4. `SECURITY.md` requires isolation before public execution. It does not name `document.domain` or a parent-domain relaxation.

**VERIFIED:** no `document.domain` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct assignment to `document.domain` in inline script is not covered by a domain-relaxation prohibition. Other predicates may still reject some mutations. No claim covers `Origin-Agent-Cluster` headers, which a future host would set, or indirect paths.

## Boundary and threat considerations

The relevant surface is reading `document.domain` and assigning a registrable parent. The assignment can let another subdomain read the page's DOM, including the draft textarea, if that other page cooperates. Browsers have been removing or ignoring this setter. A successful assignment is still an origin-boundary change, not a harmless property read. A static checker that never names it does not decide the host's origin isolation.

This preview has one page and no sibling-frame collaboration. `document.domain` stays outside Slice 1. A future proposal must separately name why two origins would need to collaborate and must not store the draft in a frame that depends on this setter. Do not treat the cookie audit as this boundary.

Upstream specification and browser support were **NOT RESEARCHED**.

## M271-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.domain`.
- Add inert fixtures for a read and for an assignment.
- Keep a positive control that the single-page preview remains allowed.
- State that lexical checks do not cover a host header or indirect paths.

M271-01 does not authorize checker or test edits, origin relaxation, frames, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.domain` absence in the four files.
- **INFERRED:** no domain-relaxation direct guard.
- **UNKNOWN:** current browser enforcement and any future host header.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, origin, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M271-01 remains owner-gated.

**Unit 271 result:** a distinct `document.domain` origin-relaxation boundary is documented. Do not implement M271-01 without owner approval.
