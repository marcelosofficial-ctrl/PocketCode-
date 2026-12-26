# Unit 556 — customElements.whenDefined boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `customElements.whenDefined`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize whenDefined.

`customElements.whenDefined(name)` returns a promise that resolves when the named custom element is defined. It is part of the Custom Elements API. Distinct from ordinary define. The checker's bans do not name this method. The preview does not call whenDefined.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`customElements.whenDefined` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `whenDefined` pattern.
2. The test module has no whenDefined fixture. Not a test run.
3. The preview does not call whenDefined. No custom elements are used.
4. `SECURITY.md` does not define a whenDefined policy.

**VERIFIED:** no whenDefined guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `customElements.whenDefined(...)` call in inline script is not covered by existing bans. No claim covers customElements.define.

## Boundary and threat considerations

The relevant surface is waiting for a custom element definition. The preview is a static intake page with no need for custom elements. A scripted whenDefined is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. whenDefined can gate upgrades the intake design does not require.

customElements.whenDefined stays outside Slice 1. A future proposal must separately name why waiting for custom-element definitions would be required. Do not treat customElements.define as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M556-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `whenDefined`.
- Add an inert fixture that calls `customElements.whenDefined` and does not call `define`.
- Keep a positive control that ordinary DOM remains allowed.
- State that lexical checks do not cover customElements.define unless that unit is added.

M556-01 does not authorize checker or test edits, whenDefined, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `whenDefined` absence.
- **INFERRED:** no whenDefined-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M556-01 remains owner-gated.

**Unit 556 result:** a distinct `customElements.whenDefined` boundary is documented. Do not implement M556-01 without owner approval.
