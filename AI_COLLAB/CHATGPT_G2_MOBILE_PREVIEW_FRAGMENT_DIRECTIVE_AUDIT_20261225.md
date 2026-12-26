# Unit 548 — fragmentDirective boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `fragmentDirective`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize text-fragment directives.

`document.fragmentDirective` is the object behind text fragments, the `#:~:text=` part of a URL. It can scroll to and highlight a phrase in the page. The preview does not create or read one. A normal URL hash was not this object.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`fragmentDirective` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `fragmentDirective` pattern.
2. The test module has no fragmentDirective fixture. Not a test run.
3. The preview does not read `document.fragmentDirective` and does not build a text fragment.
4. `SECURITY.md` does not define a text-fragment policy.

**VERIFIED:** no `fragmentDirective` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.fragmentDirective` use is not covered by a `location.hash` check that does not exist in these bytes. No claim covers `location.hash` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `fragmentDirective` and a `#:~:text=` URL. A link can point at a phrase in the draft and highlight it, including a phrase the page did not mean to expose in the address bar. This preview does not build those links. A text fragment is not permission to highlight or address the draft.

`fragmentDirective` stays outside Slice 1. A future proposal must separately name `location.hash`. Do not treat a normal anchor as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M548-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `fragmentDirective` and for `:~:text=`.
- Add an inert fixture that reads `document.fragmentDirective` and does not read `location.hash`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `location.hash` unless that name is added, and do not cover indirect paths.

M548-01 does not authorize checker or test edits, text fragments, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `fragmentDirective` absence.
- **INFERRED:** no fragmentDirective-specific direct guard. `location.hash` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fragments, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M548-01 remains owner-gated.

**Unit 548 result:** a distinct `fragmentDirective` boundary is documented. Do not implement M548-01 without owner approval.
