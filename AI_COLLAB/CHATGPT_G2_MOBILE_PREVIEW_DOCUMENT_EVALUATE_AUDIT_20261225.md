# Unit 414 — document.evaluate boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `document.evaluate`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize XPath evaluation.

`document.evaluate` runs an XPath expression against the document or a subtree. It is a query, not a parser. It is distinct from `querySelector`, which this unit does not audit, and from the HTML parsers in U405, U410, U411, and U412. The preview finds its controls with `getElementById`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.evaluate` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.evaluate` pattern and no `XPathResult` pattern. `XPathResult` was included in this same scan.
2. The test module has no XPath fixture. Not a test run.
3. The preview does not evaluate XPath. It uses `getElementById` for the textarea, the file input, and the buttons.
4. `SECURITY.md` does not define an XPath policy.

**VERIFIED:** no `document.evaluate` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.evaluate(expression, ...)` call is not covered by the id checks. No claim covers `querySelector`, which was not this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.evaluate` and the `XPathResult` it returns. An expression can select nodes, attributes, and string values from the document. That can reach the textarea element. It does not by itself read the live textarea value. The value is a property, not a child text node after the user types. XPath can still walk the page and read attributes. This preview does not need a second query language. An XPath evaluator is not permission to scrape the page.

`document.evaluate` stays outside Slice 1. A future proposal must separately name the expressions and what they may return. Do not treat `getElementById` as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M414-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.evaluate`.
- Add an inert fixture that evaluates an XPath expression and does not use `querySelector`.
- Keep a positive control that the existing `getElementById` calls remain allowed.
- State that lexical checks do not cover `querySelector` unless that unit is added, and do not cover indirect paths.

M414-01 does not authorize checker or test edits, XPath, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.evaluate` and `XPathResult` absence.
- **INFERRED:** no XPath-specific direct guard. `querySelector` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, XPath, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M414-01 remains owner-gated.

**Unit 414 result:** a distinct `document.evaluate` boundary is documented. Do not implement M414-01 without owner approval.
