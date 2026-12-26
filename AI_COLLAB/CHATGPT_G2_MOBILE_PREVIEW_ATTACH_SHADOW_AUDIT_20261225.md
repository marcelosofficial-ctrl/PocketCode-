# Unit 386 — attachShadow boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not attach a shadow root. `attachShadow` and `shadowRoot` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize shadow DOM.

`element.attachShadow` creates a shadow tree. A closed root is not reachable from `element.shadowRoot`. That is distinct from U385 custom elements: a built-in element can host a shadow root without `customElements.define`. It is also distinct from U284 `adoptedStyleSheets`, which can style a shadow root but is not the root itself.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and HTML checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`attachShadow` and `shadowRoot` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `attachShadow` or `shadowRoot` pattern. The checker reads the flat HTML file. It does not look inside a shadow tree created later.
2. The test module has no shadow-root fixture for `open` or `closed` mode. Not a test run.
3. The preview does not call `attachShadow`. Boundary text is in the light DOM.
4. `SECURITY.md` does not define a shadow-DOM policy.

**VERIFIED:** no shadow-root guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `attachShadow({mode:"closed"})` call in inline script is not covered by a shadow prohibition. Required text that remains in the source file can still satisfy the static checker even if script later moves a copy into a shadow root. No claim covers declarative shadow DOM markup, which was not this identifier, or indirect paths.

## Boundary and threat considerations

The relevant surface is `attachShadow`, the mode, and `shadowRoot`. A closed root can hold draft text or replacement controls that page script and the static file check do not see as a tree. Slotting can also visually replace the light-DOM boundary statement while the original nodes remain in the file. A shadow tree is not permission to hide the Run explanation or to keep a second copy of the draft.

Shadow DOM stays outside Slice 1. A future proposal must separately name the mode and which text must remain in the light DOM. Do not treat U385 or the flat HTML checks as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M386-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `attachShadow`.
- Add an inert fixture that uses `mode: "closed"` and does not call `customElements.define`.
- Keep a positive control that the current light-DOM preview remains allowed.
- State that lexical checks do not cover declarative `<template shadowrootmode>` unless that pattern is added, and do not cover indirect paths.

M386-01 does not authorize checker or test edits, shadow DOM, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `attachShadow` and `shadowRoot` absence.
- **INFERRED:** no shadow-root-specific direct guard. Declarative shadow markup was not scanned.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, shadow tree, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M386-01 remains owner-gated.

**Unit 386 result:** a distinct `attachShadow` boundary is documented. Do not implement M386-01 without owner approval.
