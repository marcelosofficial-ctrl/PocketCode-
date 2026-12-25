# Unit 277 — Popover API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Popover API. `popover` and `showPopover` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a popover layer.

The Popover API shows an element in the top layer, above the rest of the page, without using a window. It is distinct from U252 Document Picture-in-Picture, which opens another window, and from U254 Pointer Lock. A native `title` tooltip or the existing status region is not a popover.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | HTML checks and `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview markup and script |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `popover` and `showPopover` were re-scanned on 2026-12-25. The search is a substring search, so `popover` also covers `popovertarget` and `popovertargetaction`.

## Verified repository observations

1. The checker has no `popover` pattern. Its dialog and status checks require the existing polite status regions. They do not name the Popover API.
2. The test module has no popover fixture for the attribute, `showPopover`, `hidePopover`, or `togglePopover`. Not a test run.
3. The preview has no `popover` attribute and does not call `showPopover`. Status text stays in the page's status regions.
4. `SECURITY.md` does not define a popover or top-layer policy.

**VERIFIED:** no Popover API guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `popover` attribute or `showPopover()` call is not covered by a popover-specific prohibition. No claim covers the `<dialog>` element or `showModal`, which were not this unit. A same-day scan found `showModal` and `<dialog` absent as well; that is a separate candidate, not a finding of this unit's guard.

## Boundary and threat considerations

The relevant surface is the `popover` attribute, `popovertarget`, and `showPopover` / `hidePopover` / `togglePopover`. A popover can cover the Run explanation, the file rules, or the disabled state of a control. Light-dismiss and top-layer behavior are browser UI, not permission to hide a boundary statement. The preview's contract depends on those statements staying visible.

Popovers stay outside Slice 1. A future proposal must separately name which content may move to the top layer and how the boundary text remains available. Do not treat the status region or Document Picture-in-Picture as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M277-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `popover` on the HTML and in script.
- Add inert fixtures for the attribute, `popovertarget`, and `showPopover()`.
- Keep a positive control that the existing polite status regions remain allowed.
- State that lexical checks do not cover `<dialog>` unless that unit is added, and do not cover indirect paths.

M277-01 does not authorize checker or test edits, a popover, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `popover` and `showPopover` absence in the four files.
- **INFERRED:** no popover-specific direct guard.
- **UNKNOWN:** browser support and any future product need. Dialog coverage is a separate unit.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, popover, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M277-01 remains owner-gated.

**Unit 277 result:** a distinct Popover API boundary is documented. Do not implement M277-01 without owner approval.
