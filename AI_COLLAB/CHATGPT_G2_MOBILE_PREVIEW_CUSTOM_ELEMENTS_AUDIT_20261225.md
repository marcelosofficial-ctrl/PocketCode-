# Unit 385 — customElements boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use custom elements. `customElements` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a custom element registry.

`customElements.define` upgrades a tag name into a class with lifecycle callbacks. That is distinct from U386, which covers `attachShadow` only. A custom element can exist without a shadow root. The preview's controls are ordinary `button`, `textarea`, and `input` elements.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and HTML structure checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`customElements` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `customElements` pattern. The checker requires specific element ids and the disabled Run button. It does not name a custom-element registry.
2. The test module has no `customElements.define` fixture. Not a test run.
3. The preview markup uses only built-in tags. Script does not call `customElements.define` or `customElements.whenDefined`.
4. `SECURITY.md` does not define a custom-element policy.

**VERIFIED:** no custom-element guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `customElements.define` call in inline script is not covered by a registry prohibition. The static id checks can still fail if required elements disappear from the file. No claim covers an autonomous custom element that keeps those ids, or indirect paths. Shadow roots are U386.

## Boundary and threat considerations

The relevant surface is `customElements.define(name, cls)`, `get`, and `whenDefined`. A defined element can run `connectedCallback` when it is parsed or created, which is code the disabled Run button does not reveal. It can also wrap the textarea and observe its value. A browser upgrade is not permission to add a component lifecycle around the draft.

Custom elements stay outside Slice 1. A future proposal must separately name the tag, the callbacks, and whether the element may read the draft. Do not treat the built-in tag checks or U386 as this registry.

Upstream specification and browser support were **NOT RESEARCHED**.

## M385-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `customElements`.
- Add an inert fixture that calls `define` and does not call `attachShadow`.
- Keep a positive control that the existing built-in controls remain allowed.
- State that lexical checks do not cover a custom tag with no registry call unless that pattern is added, and do not cover indirect paths.

M385-01 does not authorize checker or test edits, custom elements, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `customElements` absence.
- **INFERRED:** no custom-element-registry direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, registry, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M385-01 remains owner-gated.

**Unit 385 result:** a distinct custom-elements boundary is documented. Do not implement M385-01 without owner approval.
