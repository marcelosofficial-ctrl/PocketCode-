# Unit 279 — document.designMode boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only. This closes the gap left by U272.

## Executive finding

The pinned preview does not set `document.designMode`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. U272 covered the `contenteditable` attribute and explicitly did not scan `designMode`. This audit does not authorize making the whole document editable.

`document.designMode = "on"` turns the entire page into an editing host. That is broader than one `contenteditable` element. The checker's `innerHTML` ban does not match the name `designMode`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `designMode` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `designMode` pattern. It does forbid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`. Those names do not match `designMode`.
2. The test module has no `designMode` fixture. Not a test run.
3. The preview edits source only through the labeled textarea. It does not assign `document.designMode`.
4. `SECURITY.md` does not define a design-mode or whole-document editing policy.

**VERIFIED:** no `designMode` guard, fixture, preview use, or SECURITY policy was found. HTML-sink bans exist and are different rules. U272 remains the `contenteditable` finding.

**INFERRED:** a future `document.designMode = "on"` assignment in inline script is not covered by a design-mode prohibition. A mutation that also assigns `innerHTML` may still trip that separate ban. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is reading and assigning `document.designMode`. When it is `on`, typing and paste can change page elements that are supposed to stay fixed, including boundary text and control labels. The native textarea does not do that. A browser editing mode is not permission to replace the plain-text editor.

`designMode` stays outside Slice 1. A future proposal must separately name why the whole document would be editable and how the 65,536-character limit and the visible boundary text would survive. Do not treat U272 as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M279-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `designMode`.
- Add an inert fixture that sets `document.designMode` to `on` and does not also assign `innerHTML`.
- Keep a positive control that the existing textarea remains allowed.
- State that lexical checks do not cover indirect paths.

M279-01 does not authorize checker or test edits, design mode, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `designMode` absence in the four files.
- **INFERRED:** no design-mode-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, editor, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M279-01 remains owner-gated.

**Unit 279 result:** a distinct `document.designMode` boundary is documented. Do not implement M279-01 without owner approval.
